"""Check research notes and evaluations against their templates. No model calls.

Usage:
    python scripts/check_docs.py note research/AAPL/2026-10-06.md
    python scripts/check_docs.py eval research/AAPL/2026-10-06-evaluation.md [--state portfolio/state.json]

Number provenance (design by Claude 2026-10-16): every number in an evaluation's prose (Bear/Bull cases,
thesis, rationale, scenario bases) must appear in the fact sheet, the research note, the macro overlay, the CLAUDE.md config
block or the evaluation's own Decision block (rounding, sign, x100 and thousand-scale allowed; small counts, years and
dates exempt). An unsourced number fails the evaluation. In a note, a number not in the fact sheet must be
in section 4 (the analyst's own levels) or be a [company-reported] figure cited inline to sec.gov or the
company's own domain (company-reported exception, owner-approved 2026-10-16).

Word counts exclude URLs, markdown link targets, confidence tags and the Sources section.
Exit 0 = pass (prints word counts), exit 1 = fail (prints every problem).
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from urllib.parse import urlparse

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import ROOT, allowed_domains, core_trigger_problem, load_config  # noqa: E402

TAGS = ("[Certain]", "[Likely]", "[Guessing]")
BANNED_PHRASES = ("price target", "analyst target", "consensus target", "target price", "no consensus",
                  "needs more research", "need more research", "further research")

CORE = {"total": 700, "sections": [
    ("1. Business", 80), ("2. Quality", 150), ("3. Valuation", 150), ("4. What would prove this wrong", None),
    ("5. Capital allocation and cash conversion", 100), ("6. Unusual items", None)]}
TACTICAL = {"total": 400, "sections": [
    ("1. Catalyst and why now", 120), ("2. What the price already assumes", 100), ("3. Price setup", 80),
    ("4. Proposed exit plan", None), ("5. Quality red flags", 50)]}

NEW_DECISIONS = {"BUY", "AVOID"}
HELD_DECISIONS = {"ADD", "HOLD", "TRIM", "SELL"}


_NUM = re.compile(r"(?<![\w.])[-−+]?[$£€]?(\d{1,3}(?:,\d{3})+|\d+)(?:\.(\d+))?")
_UNIT_AFTER = re.compile(r"\s*(?:-|\s)?(?:y|yr|yrs|years?|quarters?|months?|weeks?|days?|sessions?)\b")


def _numbers(text: str) -> list[tuple[float, int, int]]:
    """(value, decimal places, end position) for each number in the text."""
    return [(float(m.group(1).replace(",", "") + ("." + m.group(2) if m.group(2) else "")), len(m.group(2) or ""),
             m.end()) for m in _NUM.finditer(text)]


def _strip_refs(text: str) -> str:
    t = re.sub(r"https?://\S+", "", text)
    t = re.sub(r"\b\d{4}-\d{2}-\d{2}\b", "", t)
    t = re.sub(r"\b[A-Z]{2,7}:[\w.]+", "", t)                    # tickers such as HKG:9999
    t = re.sub(r"\b(?:FY|H|Q)\d{1,4}(?:[-/]\d{1,4})?\b", "", t)  # periods such as FY2023-24, Q2-26
    return re.sub(r"\[(?:[A-Z]{2,3}\d*|Certain|Likely|Guessing)\]", "", t)


def unsourced_numbers(text: str, sources: list[str]) -> list[str]:
    """Numbers in `text` that appear in none of `sources` (see the module docstring for what is allowed)."""
    pool = {v for s in sources for v, _, _ in _numbers(_strip_refs(s))}
    t, out = _strip_refs(text), []
    for v, dp, end in _numbers(t):
        if (dp == 0 and (v <= 12 or 1990 <= v <= 2040 or _UNIT_AFTER.match(t, end))) or (dp >= 2 and v < 1):
            continue  # small counts, years, durations, probabilities
        tol = 0.5 * 10 ** -dp + 1e-9
        if any(abs(p - v) < tol or abs(p * 100 - v) < tol or abs(p / 1000 - v) < tol or abs(p * 1000 - v) < tol
               for p in pool):
            continue
        out.append(f"{t[max(0, end - 40):end].strip()!r}")
    return out


COMPANY_TAG = "[company-reported]"
_NOT_PRIMARY = {"reuters.com", "stockanalysis.com"}  # news; and the fact sheet's own source


def primary_hosts() -> set[str]:
    """Where a company-reported figure may come from: sec.gov, the company's own IR/website domains, RNS."""
    return allowed_hosts() - _NOT_PRIMARY


def _sentences(text: str) -> list[str]:
    return [x for x in re.split(r"(?<=[.!?])\s+(?=[A-Z(\[*])|\n+", text) if x.strip()]


def note_number_problems(md: str, sheet: str, primary: set[str] | None = None) -> list[str]:
    """Company-reported exception (owner-approved 2026-10-16): a number not in the fact sheet must sit in the
    '4.' section (the analyst's own trigger levels / exit plan), or in a sentence tagged [company-reported]
    that cites a primary source (sec.gov, the company's own domain) inline."""
    primary = primary_hosts() if primary is None else primary
    errs = []
    for head, body in sections(md):
        if head.startswith("4.") or head.lower() == "sources":
            continue
        for sent in _sentences(body):
            bad = unsourced_numbers(re.sub(r"[<>≤≥]\s*[$£€]?\d[\d,.]*", "", sent), [sheet])  # thresholds are levels
            if not bad:
                continue
            hosts = {(urlparse(u).hostname or "").lower() for u in re.findall(r"https?://[^\s)\]>|]+", sent)}
            cited = any(h == d or h.endswith("." + d) for h in hosts for d in primary)
            if COMPANY_TAG in sent and cited:
                continue
            why = ("tag it [company-reported]" if cited else
                   "cite its primary source (sec.gov or the company's own site) inline and tag it [company-reported]")
            errs += [f"number not in the fact sheet in '{head}': ...{b} -- {why}, or drop it" for b in bad]
    return errs


def eval_number_problems(md: str, sources: list[str]) -> list[str]:
    """Unsourced numbers in an evaluation's prose. The Decision block's own numbers count as sources."""
    d, _ = decision_block(md)
    m = re.search(r"```json(.*)```", md, re.S)
    prose = [re.sub(r"^# .*$", "", md[:m.start()] if m else md, flags=re.M)]
    own: list[str] = []  # the block's numeric fields and its other text (trigger thresholds, entry basis)

    def walk(x, key=None):
        if isinstance(x, dict):
            for k, v in x.items():
                walk(v, k)
        elif isinstance(x, list):
            for v in x:
                walk(v, key)
        elif isinstance(x, str):
            (prose if key in ("thesis", "rationale", "basis") else own).append(x)
        elif isinstance(x, (int, float)) and not isinstance(x, bool):
            own.append(repr(x))
    walk(d or {})
    return [f"number not in the fact sheet, note or macro overlay (never introduce new numbers): ...{x}"
            for x in unsourced_numbers("\n".join(prose), sources + [" ".join(own)])]


def _sources_for(path: Path, include_note: bool) -> list[str]:
    """The newest fact sheet on/before the document's date, plus (for evaluations) that day's note and overlay."""
    date = path.name[:10]
    sheets = sorted(path.parent.glob("factsheet-*.md"))
    sheets = [f for f in sheets if f.name[10:20] <= date] or sheets
    out = [sheets[-1].read_text()] if sheets else []
    if include_note:
        out += [x.read_text() for x in (path.parent / f"{date}.md", path.parent / f"{date}-macro.md") if x.exists()]
    return out


def words(text: str) -> int:
    t = re.sub(r"\[([^\]]*)\]\((https?://[^)]+)\)", r"\1", text)
    t = re.sub(r"https?://\S+", "", t)
    for tag in TAGS:
        t = t.replace(tag, "")
    t = re.sub(r"[|*_`#>-]+", " ", t)
    return len(re.findall(r"[A-Za-z0-9£$€%][^\s]*", t))


def sections(md: str) -> list[tuple[str, str]]:
    parts = re.split(r"^## +(.+?)\s*$", md, flags=re.M)
    return [(parts[i].strip(), parts[i + 1]) for i in range(1, len(parts), 2)]


def allowed_hosts() -> set[str]:
    return allowed_domains()


def mixed_tags(md: str) -> list[str]:
    """Tags like [Certain/Likely] or [likely] are not allowed: one exact tag per claim."""
    return [m for m in re.findall(r"\[[^\]]*\b(?:certain|likely|guessing)\b[^\]]*\]", md, re.I) if m not in TAGS]


def bad_urls(md: str, extra: set[str] | None = None) -> list[str]:
    """URLs not on the allowlist. `extra` = exact URLs listed in the stock's fact sheet (its news headlines),
    which may be cited even though their sites are not fetched."""
    doms = allowed_hosts()
    out = []
    for u in re.findall(r"https?://[^\s)\]>|]+", md):
        if extra and u.rstrip(".,;") in extra:
            continue
        h = (urlparse(u).hostname or "").lower()
        if not any(h == d or h.endswith("." + d) for d in doms):
            out.append(u)
    return out


def check_note(md: str, sheet_urls: set[str] | None = None) -> tuple[list[str], dict]:
    errs, counts = [], {}
    title = md.splitlines()[0] if md.strip() else ""
    if "Core initiation" in title:
        tpl, kind = CORE, "CORE"
    elif "Tactical initiation" in title:
        tpl, kind = TACTICAL, "TACTICAL"
    else:
        return ["title line must contain 'Core initiation' or 'Tactical initiation'"], {}
    counts["type"] = kind
    secs = [(h, b) for h, b in sections(md) if h.lower() != "sources"]
    want = [h for h, _ in tpl["sections"]]
    got = [h for h, _ in secs]
    if got != want:
        errs.append(f"sections must be exactly {want} in order (got {got})")
    body = dict(secs)
    total = 0
    for h, limit in tpl["sections"]:
        b = body.get(h, "")
        n = words(b)
        total += n
        counts[h.split(".")[0]] = n
        if limit and n > limit:
            errs.append(f"'{h}' has {n} words (limit {limit})")
        if not b.strip():
            errs.append(f"'{h}' is empty")
    counts["total"] = total
    if total > tpl["total"]:
        errs.append(f"total {total} words (limit {tpl['total']})")
    if kind == "CORE":
        items = re.findall(r"^\s*(?:[-*]|\d+\.)\s+\S", body.get("4. What would prove this wrong", ""), re.M)
        if not 2 <= len(items) <= 4:
            errs.append(f"'4. What would prove this wrong' needs 2-4 list items (got {len(items)})")
    else:
        plan = body.get("4. Proposed exit plan", "").lower()
        for k in ("target", "stop", "time limit"):
            if k not in plan:
                errs.append(f"'4. Proposed exit plan' must state the {k}")
    if not any(t in md for t in TAGS):
        errs.append("no [Certain]/[Likely]/[Guessing] tags found")
    errs += [f"mixed/invalid confidence tag {m}: use exactly one of {', '.join(TAGS)}" for m in mixed_tags(md)]
    low = md.lower()
    errs += [f"banned phrase '{p}'" for p in BANNED_PHRASES if p in low]
    if not re.search(r"^## +Sources\s*$", md, re.M) or not re.search(r"https://stockanalysis\.com/", md):
        errs.append("needs a '## Sources' section citing the fact sheet's stockanalysis.com URLs")
    errs += [f"URL not on allowlist: {u}" for u in bad_urls(md, sheet_urls)]
    return errs, counts


def decision_block(md: str) -> tuple[dict | None, str | None]:
    m = re.search(r"```json\s*(\{.*?\})\s*```\s*$", md.strip(), re.S)
    if not m:
        return None, "evaluation must END with the Decision ```json block"
    try:
        return json.loads(m.group(1)), None
    except json.JSONDecodeError as e:
        return None, f"Decision block is not valid JSON: {e}"


def scenario_problems(sc) -> list[str]:
    """bull/base/bear with probabilities summing to 1, ordered positive targets and a cited basis."""
    if not isinstance(sc, dict):
        return ["decision block needs 'scenarios' (bull/base/bear with probability, target_price_12m, basis)"]
    errs = []
    for k in ("bull", "base", "bear"):
        v = sc.get(k)
        if not isinstance(v, dict):
            errs.append(f"scenarios.{k} missing")
            continue
        p, t = v.get("probability"), v.get("target_price_12m")
        if not isinstance(p, (int, float)) or not 0 < p < 1:
            errs.append(f"scenarios.{k}.probability must be a number between 0 and 1")
        if not isinstance(t, (int, float)) or t <= 0:
            errs.append(f"scenarios.{k}.target_price_12m must be a positive number")
        if not str(v.get("basis", "")).strip():
            errs.append(f"scenarios.{k}.basis (the research finding it rests on) is missing")
    if errs:
        return errs
    total = sum(sc[k]["probability"] for k in ("bull", "base", "bear"))
    if abs(total - 1) > 1e-6:
        errs.append(f"scenario probabilities sum to {total:g}, not 1")
    if not sc["bear"]["target_price_12m"] <= sc["base"]["target_price_12m"] <= sc["bull"]["target_price_12m"]:
        errs.append("scenario targets must be ordered bear <= base <= bull")
    return errs


SCORECARD_FROM = "2026-11-09"
# The owner's actual rules an evaluation may cite as "owner rule" (2026-11-09: an evaluator invented "the owner rule
# buys quality on a stable or improving trend"). A sentence citing an owner rule must match one of these.
OWNER_RULES = {
    "only_high_conviction": r"conviction|avoid|no position|no buy|good but not compelling|good, not compelling",
    "tactical_2_to_1": r"2:1|reward|target|stop",
    "fair_value_not_verdict": r"fair value",
    "no_price_stops_core": r"price stop|price level|moving average",
    "cash_reserve": r"cash|reserve",
    "caps": r"\bcap\b|caps|sector|country|holdings",
    "sizing": r"size|sizing|conviction size",
    "funding_queue_swaps": r"funding queue|swap|replace",
    "entry_price": r"entry price",
}


def owner_rule_problems(md: str) -> list[str]:
    errs = []
    for m in re.finditer(r"[^.\n]*owner rules?[^.\n]*", md, re.I):
        sent = m.group(0)
        if not any(re.search(pat, sent, re.I) for pat in OWNER_RULES.values()):
            errs.append(f"cites an owner rule that doesn't exist: \"{sent.strip()[:140]}\" (actual rules: "
                        + ", ".join(OWNER_RULES) + "; judge everything else on the evidence)")
    return errs


CONSISTENCY_DAYS = 30
EVIDENCE_TYPES = ("new_results", "guidance", "price_move", "trigger_fired", "new_information", "method_change")


def rescored_across_buy_line(prev: Path, recorded: int) -> bool:
    """...or a scorecard rule changed since (2026-11-17, `strength_at_value_points`): the earlier evaluation, scored
    again on its own saved inputs under today's rules, lands on the other side of the buy line (4). Python decides
    this, so a prompt can't claim a method change that didn't happen."""
    import scorecard
    try:
        res, _ = scorecard.evaluate_file(prev)
    except Exception:  # noqa: BLE001  unreadable inputs: no method change shown
        return False
    return res is not None and (res["conviction"] >= 4) != (recorded >= 4)


def no_new_evidence_veto_problems(path: Path, d: dict) -> list[str]:
    """A `no_new_evidence` veto (2026-12-11) is valid only when this stock had a below-bar verdict (conviction < 4)
    in the last CONSISTENCY_DAYS days."""
    import datetime as _dt
    v = (d.get("scorecard") or {}).get("veto")
    if not (isinstance(v, dict) and v.get("code") == "no_new_evidence"):
        return []
    date = path.name[:10]
    lo = (_dt.date.fromisoformat(date) - _dt.timedelta(days=CONSISTENCY_DAYS)).isoformat()
    for p in sorted(path.parent.glob("20??-??-??-evaluation.md"), reverse=True):
        if lo <= p.name[:10] < date:
            pd_, _ = decision_block(p.read_text())
            if pd_ and int(pd_.get("conviction") or 0) < 4:
                return []
    return [f"veto no_new_evidence: no verdict below conviction 4 on this stock in the {CONSISTENCY_DAYS} days before {date}"]


def consistency_problems(path: Path, d: dict) -> list[str]:
    """A verdict that differs from one on this stock in the last 30 days must name new evidence (2026-11-09: OKE
    went AVOID 3 -> BUY 4 on the same fact sheet). Python verifies a price move (>10%) or a newer reporting period
    in the fact sheet; guidance / trigger / new information need a cited URL."""
    import datetime as _dt
    date = path.name[:10]
    lo = (_dt.date.fromisoformat(date) - _dt.timedelta(days=CONSISTENCY_DAYS)).isoformat()
    prev = sorted(p for p in path.parent.glob("20??-??-??-evaluation.md") if lo <= p.name[:10] < date)
    if not prev:
        return []
    pd_, _ = decision_block(prev[-1].read_text())
    if not pd_:
        return []
    # what must not flip on the same evidence: the decision, or conviction across the buy line (4). A conviction
    # move on the same side (e.g. 3 -> 2 because the Python scorecard now sets it) is a method change, not a flip.
    c0, c1 = int(pd_.get("conviction") or 0), int(d.get("conviction") or 0)
    same = {"BUY": "HOLD"}.get(pd_.get("decision"), pd_.get("decision"))  # a BUY that is now held is re-rated as HOLD
    if d.get("decision") in (pd_.get("decision"), same) and (c0 >= 4) == (c1 >= 4):  # (ACGL, RICHTER 2026-11-23)
        return []
    so = d.get("second_opinion")
    if isinstance(so, dict) and isinstance(so.get("conviction"), int) and so["conviction"] < 4 and c1 < 4:
        return []  # lowered by the independent second opinion: the conservative direction needs no new evidence
    was = f"{pd_.get('decision')} {pd_.get('conviction')} on {prev[-1].name[:10]}"
    ne = d.get("new_evidence")
    if not isinstance(ne, dict) or ne.get("type") not in EVIDENCE_TYPES or not str(ne.get("text", "")).strip():
        return [f"verdict differs from {was}: add \"new_evidence\": {{\"type\": one of {EVIDENCE_TYPES}, \"text\": ...}} "
                "naming what changed since then; if nothing changed, keep your judgement fields as they are and set "
                "scorecard.veto = {\"code\": \"no_new_evidence\", \"reason\": ...} (never change moat, key risk or "
                "scenarios to reach a verdict)"
                + ("; a scorecard rule changed since then (that evaluation scores on the other side of the buy line "
                   "today), so \"method_change\" is accepted" if rescored_across_buy_line(prev[-1], c0) else "")]
    t = ne["type"]
    if t == "method_change":  # the earlier verdict predates the Python scorecard (2026-11-09)...
        if prev[-1].name[:10] >= SCORECARD_FROM and not rescored_across_buy_line(prev[-1], c0):
            return [f"new_evidence method_change: {was} was already set by the scorecard, and today's rules score "
                    "that evaluation the same side of the buy line"]
        return []
    if t == "price_move":
        p0, p1 = pd_.get("price_at_decision"), d.get("price_at_decision")
        if not (p0 and p1 and abs(p1 / p0 - 1) > 0.10):
            return [f"new_evidence price_move: the price moved {((p1 or 0) / (p0 or 1) - 1) * 100:+.1f}% since {was} "
                    "(needs more than 10%)"]
    elif t == "new_results":
        def period(dd):
            sheets = sorted(path.parent.glob(f"factsheet-{dd}*.md")) or sorted(
                p for p in path.parent.glob("factsheet-*.md") if p.name[10:20] <= dd)
            m = re.findall(r"\(20\d\d-\d\d-\d\d\)", sheets[-1].read_text()) if sheets else []
            return max(m) if m else None
        if period(date) is None or period(date) == period(prev[-1].name[:10]):
            return [f"new_evidence new_results: the fact sheet shows no newer reporting period than at {was}"]
    elif not re.search(r"https?://", ne["text"]):
        return [f"new_evidence {t}: cite the dated source URL"]
    return []  # evaluations dated before this were written before the scorecard existed


UNRELIABLE_FV_FROM = "2026-12-13"  # FHI 2026-12-12: the bull target was the blended fair value already flagged unreliable


def unreliable_fv_target_problems(path: Path, d: dict) -> list[str]:
    """When the fact sheet's blended fair value is flagged unreliable, the scorecard ignores it; a scenario target set
    equal to it (within 1%) would bring it back through the expected value, so it fails."""
    import valuation
    date = path.name[:10]
    sheets = [f for f in sorted(path.parent.glob("factsheet-*.json")) if f.name[10:20] <= date]
    if date < UNRELIABLE_FV_FROM or not sheets:
        return []
    fv = json.loads(sheets[-1].read_text()).get("fair_value") or {}
    if valuation.is_reliable(fv):
        return []
    marks = {k: v for k, v in (fv.get("fair_value") or {}).items() if isinstance(v, (int, float)) and v > 0}
    errs = []
    for k, sc in (d.get("scenarios") or {}).items():
        t = (sc or {}).get("target_price_12m")
        for mk, mv in marks.items():
            if isinstance(t, (int, float)) and abs(t / mv - 1) <= 0.01:
                errs.append(f"scenarios.{k}.target_price_12m {t:g} is the fact sheet's {mk} fair value {mv:.2f}, which "
                            "is flagged unreliable: set the target from a method or multiple you can defend on its own")
    return errs


TRIGGERS_NOT_YET_TRUE_FROM = "2026-11-15"  # HKG:0291's "net debt/EBITDA above 0.0x" was already true when written


def already_true_triggers(triggers, stats: dict) -> list[str]:
    """A mechanical core trigger the stock already meets on today's statistics page is a bad threshold: the weekly
    scan would flag it at once and spend a full re-research. Missing figures can't be judged and pass."""
    from weekly_scan import trigger_hits
    mech = [x for x in triggers or [] if isinstance(x, dict) and isinstance((x.get("check") or {}).get("field"), str)]
    return [f"trigger already true: {h['field']} {h['value']} {h['threshold']} ({h['text'][:50]})"
            for h in trigger_hits(mech, stats)[0]]


def check_short(md: str, cfg: dict) -> tuple[list[str], dict]:
    """A short evaluation (SHADOW ONLY, owner 2026-11-18): sections, a complete block, conviction = Python's."""
    import scorecard
    errs = [f"missing section '{h}'" for h in ("## Bear thesis", "## Bull case against the short", "## Decision")
            if h not in md]
    d, err = decision_block(md)
    if err or not d:
        return errs + [err or "no Decision block"], {}
    if d.get("decision") not in ("SHORT", "NO"):
        errs.append("decision must be SHORT or NO")
    res, perr = scorecard.short_score(d.get("parts") or {})
    errs += perr
    if res and d.get("conviction") != res["conviction"]:
        errs.append(f"conviction {d.get('conviction')} but the parts total {res['total']:g} gives {res['conviction']}")
    if d.get("decision") == "SHORT" and res and res["conviction"] < cfg["short"]["min_short_conviction"]:
        errs.append(f"SHORT needs conviction {cfg['short']['min_short_conviction']}+ (got {res['conviction']})")
    cat = d.get("catalyst") or {}
    if not cat.get("text") or not re.fullmatch(r"\d{4}-\d{2}-\d{2}", str(cat.get("date") or "")):
        errs.append("catalyst needs text and a YYYY-MM-DD date")
    fals = d.get("falsifiers") or []
    if len(fals) < 3 or any(not f.get("text") for f in fals):
        errs.append("at least 3 falsifiers, each with text")
    for f in fals:
        chk = f.get("check")
        if chk and (chk.get("source") != "statistics" or chk.get("op") not in ("<", ">") or
                    not isinstance(chk.get("value"), (int, float)) or not chk.get("field")):
            errs.append(f"falsifier check must be {{source: statistics, field, op: < or >, value}}: {f.get('text', '')[:40]}")
    for k in ("ticker", "thesis", "bull_case"):
        if not d.get(k):
            errs.append(f"missing {k}")
    return errs, {"short": f"{res['total']:g}->{res['conviction']}" if res else "?"}


def check_eval(md: str, state: dict, cfg: dict) -> tuple[list[str], dict]:
    errs, counts = [], {}
    heads = [h for h, _ in sections(md)]
    if heads != ["Bear case", "Bull case", "Decision"]:
        errs.append(f"sections must be exactly ['Bear case', 'Bull case', 'Decision'] in order (got {heads})")
    body = dict(sections(md))
    for h in ("Bear case", "Bull case"):
        n = words(body.get(h, ""))
        counts[h] = n
        if n > 150:
            errs.append(f"'{h}' has {n} words (limit 150)")
        if not any(t in body.get(h, "") for t in TAGS):
            errs.append(f"'{h}' has no confidence tags")
    errs += [f"mixed/invalid confidence tag {m}: use exactly one of {', '.join(TAGS)}" for m in mixed_tags(md)]
    low = md.lower()
    errs += [f"banned phrase '{p}'" for p in BANNED_PHRASES if p in low]
    d, err = decision_block(md)
    if err:
        return errs + [err], counts
    held = state.get("holdings", {})
    t = d.get("ticker")
    dec = d.get("decision")
    counts["decision"] = dec
    allowed = HELD_DECISIONS if t in held else NEW_DECISIONS
    if dec not in allowed:
        errs.append(f"decision must be one of {sorted(allowed)} for {'a holding' if t in held else 'a new name'} (got {dec!r})")
    ptype = d.get("position_type")
    if ptype not in ("CORE", "TACTICAL"):
        errs.append("position_type must be CORE or TACTICAL")
    c = d.get("conviction")
    if not isinstance(c, int) or not 1 <= c <= 5:
        errs.append("conviction must be an integer 1-5")
    elif dec in ("BUY", "ADD") and c < cfg["core"].get("min_buy_conviction", 2):
        errs.append(f"BUY/ADD needs conviction >= {cfg['core'].get('min_buy_conviction', 2)} "
                    "(only high-conviction positions): decide AVOID (new name) or HOLD (holding) instead")
    if t in held and ptype and held[t]["type"] != ptype and not d.get("core_initiation"):
        errs.append(f"{t} is held as {held[t]['type']}; the label is fixed")
    for k in ("price_at_decision", "price_date", "research_note", "rationale"):
        if d.get(k) in (None, ""):
            errs.append(f"decision block missing '{k}'")
    if ptype == "CORE" and dec != "SELL":
        trig = d.get("triggers") or []
        if not 2 <= len(trig) <= 4 or not all(isinstance(x, dict) and x.get("text") for x in trig):
            errs.append("CORE decision needs 2-4 invalidation triggers, each {\"text\": ...}")
        for x in trig:
            prob = isinstance(x, dict) and core_trigger_problem(x)
            if prob:
                errs.append(f"CORE triggers must be thesis-only, not price-based ({prob}): {x.get('text', '')[:60]}")
    if ptype == "TACTICAL" and dec != "SELL":
        ep = d.get("exit_plan") or {}
        for k in ("target", "stop", "time_limit"):
            if ep.get(k) in (None, ""):
                errs.append(f"TACTICAL decision needs exit_plan.{k}")
        px = d.get("price_at_decision")
        if dec in ("BUY", "ADD") and isinstance(px, (int, float)) and all(
                isinstance(ep.get(k), (int, float)) for k in ("target", "stop")):
            mrr = cfg["tactical"]["min_reward_risk"]
            if not ep["stop"] < px < ep["target"]:
                errs.append(f"TACTICAL exit_plan needs stop < price_at_decision ({px}) < target")
            elif (ep["target"] - px) / (px - ep["stop"]) < mrr - 1e-9:
                errs.append(f"TACTICAL BUY needs reward:risk >= {mrr} from price_at_decision "
                            f"(now {(ep['target'] - px) / (px - ep['stop']):.2f})")
    errs += scenario_problems(d.get("scenarios"))
    errs += override_problems(d.get("valuation_overrides"))
    errs += entry_problems(d, cfg)
    if dec == "BUY" and len(held) >= cfg["portfolio"]["max_holdings"] and not (d.get("replaces") and d.get("replacement_reason")):
        errs.append("portfolio is at max holdings: BUY must name 'replaces' and 'replacement_reason'")
    if d.get("replaces") and d["replaces"] not in held:
        errs.append(f"replaces {d['replaces']!r} is not a current holding")
    return errs, counts


def entry_problems(d: dict, cfg: dict) -> list[str]:
    """Entry price (owner rule 2026-10-09): every conviction-3+ AVOID/HOLD/TRIM states the price at which it
    would buy (or null, with a reason, when price isn't the obstacle)."""
    ec = cfg.get("entry")
    try:
        conv = int(d.get("conviction") or 0)
    except (TypeError, ValueError):
        return []
    if not ec or conv < ec["min_conviction"] or d.get("decision") in ("BUY", "ADD", "SELL"):
        return []
    if "entry_price" not in d:
        return [f"conviction {conv} {d.get('decision')}: add entry_price (the price that would justify conviction 4) "
                "and entry_basis, or entry_price null with the reason price isn't the obstacle"]
    ep, basis = d["entry_price"], str(d.get("entry_basis") or "")
    errs = []
    if ep is None:
        if len(basis.split()) < 4:
            errs.append("entry_price null needs entry_basis explaining why a lower price wouldn't change the decision")
        return errs
    if not isinstance(ep, (int, float)) or ep <= 0:
        return ["entry_price must be a positive number in the share's quoted currency, or null"]
    px = d.get("price_at_decision")
    if isinstance(px, (int, float)) and ep >= px:
        errs.append(f"entry_price {ep} must be below price_at_decision {px} (otherwise this would be a BUY now)")
    if not re.search(r"\[[A-Z]{2}[^\]]*\]|valuation|https?://", basis):
        errs.append("entry_basis must cite its anchor: a fact-sheet code like [RA], the valuation file, or a URL")
    return errs


OVERRIDE_FIELDS = {"dcf": ("growth", "margin"), "dcf_norm": ("growth", "margin"), "fcfe": ("growth", "margin"),
                   "pe": ("multiple",), "ev_ebitda": ("multiple",), "ev_revenue": ("multiple",), "p_ffo": ("multiple",),
                   "pb_roe": ("roe",), "ddm": ("growth",)}


def override_problems(ovs) -> list[str]:
    """Optional evaluator overrides of fair-value assumptions: each must cite why (owner rule)."""
    if ovs in (None, []):
        return []
    if not isinstance(ovs, list):
        return ["valuation_overrides must be a list"]
    errs = []
    for o in ovs:
        if not isinstance(o, dict):
            errs.append("each valuation_override must be an object"); continue
        m, sc, fld = o.get("method"), o.get("scenario"), o.get("field")
        if m not in OVERRIDE_FIELDS:
            errs.append(f"valuation_override method {m!r} must be one of {sorted(OVERRIDE_FIELDS)}")
        elif fld not in OVERRIDE_FIELDS[m]:
            errs.append(f"valuation_override field {fld!r} not valid for {m} (use {OVERRIDE_FIELDS[m]})")
        if sc not in ("bear", "base", "bull"):
            errs.append(f"valuation_override scenario {sc!r} must be bear, base or bull")
        if not isinstance(o.get("value"), (int, float)):
            errs.append("valuation_override value must be a number (rates as fractions, e.g. 0.06)")
        reason = str(o.get("reason") or "")
        if not re.search(r"\[[A-Z]{2}[^\]]*\]|https?://|research/", reason):
            errs.append("valuation_override reason must cite a source (a fact-sheet code like [IS], a URL or a research file)")
    return errs


MACRO_WEIGHTS = ("none", "context", "secondary", "primary")


def home_currency(macro_path: Path) -> str | None:
    """Financials (else price) currency from the latest fact sheet next to a macro file, on or before its date."""
    date = macro_path.name[:10]
    sheets = [f for f in sorted(macro_path.parent.glob("factsheet-*.md")) if f.name[10:20] <= date]
    m = re.search(r"Financials ccy: (\w+)", sheets[-1].read_text()) if sheets else None
    m = m or (re.search(r"Price ccy: (\w+)", sheets[-1].read_text()) if sheets else None)
    return m.group(1) if m else None


def check_macro(md: str, cfg: dict, ccy: str | None = None) -> tuple[list[str], dict]:
    errs = []
    heads = [h for h, _ in sections(md)]
    if heads != ["Assessment", "Overlay"]:
        errs.append(f"sections must be exactly ['Assessment', 'Overlay'] (got {heads})")
    d, err = decision_block(md)
    if err:
        return errs + [err.replace("Decision", "Overlay")], {}
    w = d.get("macro_weight")
    counts = {"macro_weight": w, "words": words(dict(sections(md)).get("Assessment", ""))}
    if w not in MACRO_WEIGHTS:
        return errs + [f"macro_weight must be one of {MACRO_WEIGHTS}"], counts
    if not str(d.get("macro_basis", "")).strip():
        errs.append("macro_basis is required")
    if w in ("secondary", "primary"):
        for k in ("dominant_chain", "market_pricing", "macro_bull", "macro_bear"):
            if not str(d.get(k, "")).strip():
                errs.append(f"{k} is required for macro_weight {w}")
        t = d.get("macro_tilt") or {}
        if t.get("direction") not in ("toward bull", "toward bear", "neutral") or t.get("size") not in ("small", "moderate", "large") \
                or not str(t.get("reason", "")).strip():
            errs.append("macro_tilt needs direction (toward bull|toward bear|neutral), size (small|moderate|large) and reason")
        trig = d.get("refresh_triggers") or []
        if not 2 <= len(trig) <= 4 or not all(isinstance(x, dict) and x.get("text") for x in trig):
            errs.append("2-4 refresh_triggers are required, each {\"text\": ...}")
        for x in trig:
            c = (x or {}).get("check")
            if c and not (c.get("source") == "fred" and c.get("series") and c.get("op") in ("<", ">")
                          and isinstance(c.get("value"), (int, float))):
                errs.append(f"trigger check must be {{source: fred, series, op: < or >, value}}: {x.get('text', '')[:50]}")
        if not d.get("sources"):
            errs.append("sources (URL + date for every figure) are required")
        if counts["words"] > 250:
            errs.append(f"Assessment has {counts['words']} words (limit 250)")
    elif counts["words"] > (140 if d.get("country_risk") else 80):
        errs.append(f"a {w} assessment should be ~2 sentences, plus the country risk when there is one "
                    f"(got {counts['words']} words)")
    cr = d.get("country_risk")
    import valuation as V  # 2026-11-30 (owner): the home market counts when its country risk premium is 1%+
    if cr is None and ccy and V.country_risk(ccy, cfg.get("valuation", {})) >= 0.01:
        errs.append(f"country_risk is required: the company reports in {ccy} (country risk premium 1%+), so its "
                    "home market gets the Step 0 check")
    if cr is not None:  # owner request 2026-11-08
        if not isinstance(cr, dict) or not all(str(cr.get(k, "")).strip() for k in ("country", "exposure", "assessment")):
            errs.append("country_risk needs country, exposure and assessment (plus currency, policy_rate, politics "
                        "where they apply)")
    official = {d_.lower() for d_ in cfg.get("macro", {}).get("official_sources", [])}
    for u in re.findall(r"https?://[^\s)\]>|\"]+", md):
        h = (urlparse(u).hostname or "").lower()
        if not any(h == x or h.endswith("." + x) for x in official | allowed_hosts()):
            errs.append(f"URL not on the allowlist or official macro sources: {u}")
    errs += [f"banned phrase '{p_}'" for p_ in ("price target", "target price", "analyst target") if p_ in md.lower()]
    return errs, counts


def check_regime_view(md: str, score_doc: dict, cfg: dict) -> tuple[list[str], dict]:
    """The macro-strategist's view: valid regime, at most `notch_override` from the score, and any move
    backed by >= 2 reasons cited to official sources ([macro].official_sources)."""
    import regime as R
    errs = []
    try:
        v = R.view_from_md(md)
    except (ValueError, json.JSONDecodeError) as e:
        return [f"view: {e}"], {}
    fr = v.get("final_regime")
    if fr not in R.REGIMES:
        return [f"final_regime must be one of {R.REGIMES}"], {}
    i, j = R.REGIMES.index(score_doc["score_regime"]), R.REGIMES.index(fr)
    if abs(i - j) > cfg["cash_strategy"]["notch_override"]:
        errs.append(f"final_regime {fr} is {abs(i - j)} notches from the score's {score_doc['score_regime']} "
                    f"(max {cfg['cash_strategy']['notch_override']})")
    reasons = v.get("reasons") or []
    if not isinstance(reasons, list) or not all(isinstance(r, dict) and r.get("text") for r in reasons):
        errs.append("reasons must be a list of {text, source}")
        reasons = []
    if fr != score_doc["score_regime"]:
        official = {d.lower() for d in cfg.get("macro", {}).get("official_sources", [])}
        cited = [r for r in reasons if any(d in (r.get("source") or "").lower() for d in official)]
        if len(cited) < 2:
            errs.append(f"moving the regime needs >= 2 reasons cited to official sources ({', '.join(sorted(official))})")
    if bool(v.get("keep_score")) != (fr == score_doc["score_regime"]):
        errs.append("keep_score must be true exactly when final_regime equals the score's regime")
    words = len(re.sub(r"```json.*```", "", md, flags=re.S).split())
    if words > 220:
        errs.append(f"view text has {words} words (max ~150 + heading)")
    return errs, {"final_regime": fr, "score_regime": score_doc["score_regime"], "reasons": len(reasons)}


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("kind", choices=["note", "eval", "macro", "regime", "short"])
    ap.add_argument("path")
    ap.add_argument("--state", default=str(ROOT / "portfolio" / "state.json"))
    a = ap.parse_args(argv)
    md = Path(a.path).read_text()
    if a.kind == "note":
        path = Path(a.path)
        sheets = sorted(path.parent.glob("factsheet-*.md"))
        sheet_urls = set(re.findall(r"https?://[^\s)\]>|]+", sheets[-1].read_text())) if sheets else set()
        errs, counts = check_note(md, {u.rstrip(".,;") for u in sheet_urls})
        if sheets:
            errs += note_number_problems(md, _sources_for(path, False)[0])
    elif a.kind == "macro":
        errs, counts = check_macro(md, load_config(), home_currency(Path(a.path)))
    elif a.kind == "short":
        errs, counts = check_short(md, load_config())
    elif a.kind == "regime":  # reports/regime/<date>-view.md, checked against reports/regime/<date>.json
        p = Path(a.path)
        score = json.loads(p.with_name(p.name.replace("-view.md", ".json")).read_text())
        errs, counts = check_regime_view(md, score, load_config())
    else:
        errs, counts = check_eval(md, json.loads(Path(a.state).read_text()), load_config())
        src = _sources_for(Path(a.path), True)
        if src:  # the evaluator also reads the config block (limits, sizes, cash rate)
            cfg_block = re.search(r"<!-- CONFIG:START -->(.*?)<!-- CONFIG:END -->", (ROOT / "CLAUDE.md").read_text(), re.S)
            errs += eval_number_problems(md, src + [cfg_block.group(1) if cfg_block else ""])
        errs += owner_rule_problems(md)
        dblk, _ = decision_block(md)
        if dblk and Path(a.path).name[:10] >= SCORECARD_FROM:
            errs += consistency_problems(Path(a.path), dblk)
            errs += no_new_evidence_veto_problems(Path(a.path), dblk)
            errs += unreliable_fv_target_problems(Path(a.path), dblk)
        if dblk and dblk.get("position_type") == "CORE" and Path(a.path).name[:10] >= TRIGGERS_NOT_YET_TRUE_FROM:
            from fetch_data import DataError, Fetcher
            try:  # the fact sheet already read this page today, so it comes from the cache
                errs += already_true_triggers(dblk.get("triggers"), Fetcher().section(dblk["ticker"], "statistics")["data"])
            except (DataError, KeyError):
                pass
        if Path(a.path).name[:10] >= SCORECARD_FROM:  # 2026-11-09: Python sets a CORE conviction
            import scorecard
            res, sc_errs = scorecard.evaluate_file(Path(a.path))
            errs += sc_errs
            if res:
                counts["scorecard"] = f"{res['total']:g}->{res['conviction']}"
    if errs:
        print(f"FAIL {a.path}\n" + "\n".join(f"- {e}" for e in errs))
        return 1
    print(f"OK {a.path} " + " ".join(f"{k}={v}" for k, v in counts.items()))
    return 0


if __name__ == "__main__":
    sys.exit(main())
