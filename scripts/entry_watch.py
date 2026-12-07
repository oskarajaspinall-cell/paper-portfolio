"""Entry prices: the level at which we'd consider entering a conviction-3+ name (owner rule 2026-10-09).
No model calls.

    python scripts/entry_watch.py check [--asof D]    daily: latest close vs entry price -> hits
    python scripts/entry_watch.py backfill            seed names with no evaluator entry price (mechanical)
    python scripts/entry_watch.py intraday [--force]  weekdays ~10:30 New York: live prices vs entry prices (US stocks)
    python scripts/entry_watch.py list [--near]       print the watchlist with % to entry (--near: close-to-entry only)

`portfolio/entry_watch.csv`, one row per stock, written when a decision is logged (decision_log.py record):
the evaluator's `entry_price` (the price at which the same evidence would justify conviction 4) or, when it
gave none, the mechanical anchor = base fair value x (1 - [entry].margin_of_safety_pct). A null entry price
with a reason means price isn't the obstacle (falling quality, an unresolved legal/regulatory event): no row.
A close at/below the entry price is a HIT: listed in reports/entry-watch/<date>.md, a Mac notification, and
`state["entry_hits"]`, so the next weekly run (and the research loop) re-researches it FIRST, bypassing the
90-day rule. The price fell for a reason, so nothing is bought on price alone: the re-initiation decides.

INTRADAY (owner request 2026-10-09): `bin/entry-intraday` (launchd, weekdays) runs `intraday` about an hour after
the US open: live Yahoo prices (the owner-approved portfolio price source) for US-listed watch rows; a price
at/below the entry price is a hit (Mac notification, `state["entry_hits"]` with `intraday: true`) and is
re-researched at once by scripts/entry_research.py (at most [entry].intraday_max_research a day). Other markets
are closed by then; the daily close check covers them.

CLOSE TO ENTRY (owner request 2026-10-09): a stock whose close is within [entry].near_pct of its entry price (or
at/below it) is on the close-to-entry watchlist. `near_since` records when it entered the band (cleared when it
leaves); entering it triggers one Mac notification, and the daily report and dashboard list every such stock with
the evaluator's reason it isn't a buy yet. Information only: nothing is researched or bought because of it.
"""
from __future__ import annotations

import argparse
import csv
import datetime as dt
import json
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import ROOT, DataError, Ticker, load_config  # noqa: E402

WATCH = ROOT / "portfolio" / "entry_watch.csv"
COLS = ["ticker", "entry_price", "currency", "set_date", "expires", "conviction", "decision", "source", "basis",
        "evaluation", "last_close", "last_close_date", "pct_to_entry", "hit_date", "near_since", "split_checked",
        "points_short", "skipped_hit_date",  # owner 2026-11-17: see [entry].skip_hit_points_short
        "support", "atr_above_support", "support_state"]  # owner 2026-12-07: see support_states()
TOUCHES = ROOT / "portfolio" / "support_touches.csv"
TOUCH_COLS = ["date", "ticker", "state", "close", "currency", "support", "atr_above_support", "entry_price", "pct_to_entry"]


def researched_since(hit: dict) -> bool:
    """A hit whose stock already has an evaluation dated on/after the hit (2026-10-25; shared 2026-11-18 by the
    research loop, the weekly run and the dashboard, so a hit the loop handled is not researched again)."""
    evs = sorted(q.name[:10] for q in (ROOT / "research" / Ticker(hit["ticker"]).slug).glob("20??-??-??-evaluation.md"))
    return bool(evs) and evs[-1] >= (hit.get("hit_date") or "9999")


def read(path: Path = WATCH) -> list[dict]:
    if not path.exists():
        return []
    with path.open() as fh:
        return list(csv.DictReader(fh))


def write(rows: list[dict], path: Path = WATCH) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(".tmp")
    with tmp.open("w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=COLS)
        w.writeheader()
        for r in sorted(rows, key=lambda r: r["ticker"]):
            w.writerow({k: r.get(k, "") for k in COLS})
    tmp.replace(path)


def anchor(valuation: dict, cfg: dict) -> float | None:
    """Mechanical entry price: base fair value less the margin of safety (quoted currency)."""
    base = (valuation.get("fair_value") or {}).get("base")
    if not base or base <= 0:
        return None
    return round(base * (1 - cfg["entry"]["margin_of_safety_pct"] / 100), 4)


def scorecard_entry(d: dict, evaluation_path: Path, cfg: dict):
    """The highest price (1% steps, down to 20% of the decision price) at which today's scorecard gives the buy
    conviction with the same evidence (owner 2026-11-18: the entry price was 85% of fair value, unrelated to what
    decides a buy; CBSH's sat above the price it was just turned down at). None = no price gets there;
    "" = cannot be scored (TACTICAL, no fact-sheet sidecar): the older rules apply."""
    try:
        import scorecard as S
        price = d.get("price_at_decision")
        trends, val = S.inputs_for(evaluation_path)
        if trends is None or d.get("position_type") != "CORE" or not isinstance(price, (int, float)) or price <= 0:
            return ""
        if trends.get("fair_value"):
            val = trends["fair_value"]
        bar, off = int(cfg["core"].get("min_buy_conviction", 4)), S.calibration_offset()
        for k in range(99, 19, -1):
            if S.score(dict(d, price_at_decision=price * k / 100), trends, val, cfg, off)["conviction"] >= bar:
                return round(price * k / 100, 4)
        return None
    except Exception:  # noqa: BLE001  informational: never blocks recording a decision
        return ""


def row_from_decision(d: dict, evaluation: str, asof: str, cfg: dict, valuation: dict | None,
                      currency: str = "", sc="") -> dict | None:
    """The watch row for one logged decision, or None (no row: below conviction 3, a BUY/ADD/SELL, the
    evaluator said price isn't the obstacle, or the scorecard reaches a buy at no price). `sc` = scorecard_entry()."""
    ec = cfg["entry"]
    if int(d.get("conviction") or 0) < ec["min_conviction"] or d.get("decision") in ("BUY", "ADD", "SELL"):
        return None
    if "entry_price" in d and d["entry_price"] is None:
        return None  # owner rule: price isn't the obstacle, so a lower price wouldn't change the decision
    if sc is None:
        return None  # no price makes it a buy on the scorecard: nothing to watch for
    price, source, basis = d.get("entry_price"), "evaluator", d.get("entry_basis") or ""
    if isinstance(sc, (int, float)):
        price, source, basis = sc, "scorecard", "highest price at which the scorecard gives conviction 4 on the same evidence"
    elif not isinstance(price, (int, float)):
        price = anchor(valuation or {}, cfg)
        source, basis = "mechanical", f"base fair value x (1 - {ec['margin_of_safety_pct']:g}% margin of safety)"
    if not price or (isinstance(d.get("price_at_decision"), (int, float)) and price >= d["price_at_decision"]):
        return None
    return {"ticker": d["ticker"], "entry_price": round(float(price), 4), "currency": currency,
            "set_date": asof, "expires": (dt.date.fromisoformat(asof) + dt.timedelta(days=ec["expiry_days"])).isoformat(),
            "conviction": d.get("conviction"), "decision": d.get("decision"), "source": source, "basis": basis,
            "evaluation": evaluation}


def upsert(rows: list[dict], new: dict | None, ticker: str) -> list[dict]:
    """Replace the stock's row (a fresh decision supersedes the old entry price; None removes it)."""
    out = [r for r in rows if r["ticker"] != ticker]
    return out + ([new] if new else [])


def record_decision(d: dict, evaluation_path: Path, asof: str, cfg: dict, currency: str = "") -> dict | None:
    """Called by decision_log.record for every logged decision."""
    vp = evaluation_path.with_name(evaluation_path.name.replace("-evaluation.md", "-valuation.json"))
    val = json.loads(vp.read_text()) if vp.name.endswith("-valuation.json") and vp.exists() else None
    rel = str(evaluation_path.relative_to(ROOT)) if evaluation_path.is_absolute() else str(evaluation_path)
    new = row_from_decision(d, rel, asof, cfg, val, currency or (val or {}).get("quote_currency", ""),
                            scorecard_entry(d, evaluation_path if evaluation_path.is_absolute() else ROOT / evaluation_path, cfg))
    rows = read()
    old = next((r for r in rows if r["ticker"] == d["ticker"] and r.get("hit_date")), None)
    if old:  # a hit was re-researched: keep what it led to (2026-11-16: 12 hits gave 1 BUY, and nothing recorded it)
        log = WATCH.with_name("entry_conversions.csv")
        fresh = not log.exists()
        with log.open("a", newline="") as fh:
            w = csv.writer(fh)
            if fresh:
                w.writerow(["date", "ticker", "hit_date", "entry_price", "points_short", "decision", "conviction"])
            w.writerow([asof, d["ticker"], old["hit_date"], old["entry_price"], old.get("points_short", ""),
                        d.get("decision"), d.get("conviction")])
    if new:
        new["points_short"] = points_short(d, evaluation_path, cfg)
    write(upsert(rows, new, d["ticker"]))
    return new


def points_short(d: dict, evaluation_path: Path, cfg: dict) -> float | str:
    """How many scorecard points this evaluation stays short of conviction 4 even at a price 80% lower (0 = some price
    gets it there; "" = cannot be scored). Only the value-blend upside is re-priced, so it can overstate by about a point:
    [entry].skip_hit_points_short allows for that."""
    try:
        import scorecard as S
        price = d.get("price_at_decision")
        trends, val = S.inputs_for(evaluation_path)
        if trends is None or d.get("position_type") != "CORE" or not isinstance(price, (int, float)) or price <= 0:
            return ""
        if trends.get("fair_value"):
            val = trends["fair_value"]
        r = S.score(dict(d, price_at_decision=0.2 * price), trends, val, cfg, S.calibration_offset())
        short = max(0.0, S.settings(cfg)["thresholds"][4] - r["total"])
        return short if short or r["conviction_score"] >= 4 else 1.0  # enough points but a mandate gate holds it at 3
    except Exception:  # noqa: BLE001  informational: never blocks recording a decision
        return ""


def blocked(r: dict, skip_short: float | None) -> bool:
    """A hit on this row triggers no re-research: the scorecard is too far from 4 at any price."""
    return bool(skip_short) and r.get("points_short") not in ("", None) and float(r["points_short"]) >= skip_short


def is_near(r: dict, near_pct: float) -> bool:
    """Close to entry: the latest close is within near_pct of the entry price, or at/below it."""
    try:
        return float(r.get("pct_to_entry")) >= -near_pct
    except (TypeError, ValueError):
        return False


def near(rows: list[dict], near_pct: float) -> list[dict]:
    """The close-to-entry watchlist, closest first."""
    return sorted((r for r in rows if is_near(r, near_pct)), key=lambda r: -float(r["pct_to_entry"]))


def why_not_yet(r: dict, n: int = 220) -> str:
    """The evaluator's rationale for the conviction-3 decision (what keeps it from being a buy), shortened."""
    try:
        from decision_log import decision_from_eval
        t = " ".join((decision_from_eval((ROOT / r["evaluation"]).read_text()).get("rationale") or "").split())
    except Exception:  # noqa: BLE001 - missing/old evaluation: show nothing rather than fail the daily job
        return ""
    return t if len(t) <= n else t[:n - 1].rsplit(" ", 1)[0] + "…"


def adjust_splits(rows: list[dict], history, asof: str) -> list[str]:
    """Split-adjust entry prices (owner request 2026-10-16): a split dated after the row was set (or last checked)
    and before asof divides the entry price, so a 2-for-1 split is never a false entry hit. `history(ticker)` =
    Market.history (Yahoo rows carry `split`). Returns one note per adjustment."""
    notes = []
    for r in rows:
        try:
            h = history(r["ticker"])
        except DataError:
            continue  # check() skips it too; the next run catches up
        since = r.get("split_checked") or r.get("set_date") or ""
        for x in h.get("all_rows", h["rows"]):
            if x.get("split") and since < x["date"] < asof:
                old = float(r["entry_price"])
                r["entry_price"] = round(old / x["split"], 4)
                r["split_checked"] = x["date"]
                notes.append(f"{r['ticker']}: {x['split']:g}-for-1 split on {x['date']}, entry price "
                             f"{old:g} -> {r['entry_price']:g}")
    return notes


def check(rows: list[dict], quote, asof: str, near_pct: float = 10,
          skip_short: float | None = None) -> tuple[list[dict], list[dict], list[dict]]:
    """Update each live row with its latest close; return (rows, hits, entered), where `entered` are stocks that
    moved into the close-to-entry band this check. Expired rows are dropped."""
    live, hits, entered = [], [], []
    for r in rows:
        if r.get("expires") and r["expires"] < asof:
            continue
        try:
            q = quote(r["ticker"])
        except DataError:
            live.append(r)
            continue
        e = float(r["entry_price"])
        r.update(last_close=round(float(q["close"]), 4), last_close_date=q["date"],
                 pct_to_entry=round((e / q["close"] - 1) * 100, 2))
        if q["close"] <= e and blocked(r, skip_short):
            r["skipped_hit_date"] = r.get("skipped_hit_date") or q["date"]  # recorded, not researched
        elif q["close"] <= e:
            r["hit_date"] = r.get("hit_date") or q["date"]
            hits.append(r)
        if is_near(r, near_pct):
            if not r.get("near_since"):
                r["near_since"] = q["date"]
                entered.append(r)
        else:
            r["near_since"] = ""
        live.append(r)
    return live, hits, entered


def support_states(rows: list[dict], history, timing_cfg: dict, near_pct: float) -> list[dict]:
    """Support level for close-to-entry stocks (owner request 2026-12-07). INFORMATION ONLY until the January review:
    nothing is researched, notified or bought because of it. State, from entry_timing.assess on the daily history:
    `broken` = breaking down (below the 50-day and the last swing low on heavier down-day volume: a falling knife;
    assess() then reports the next level down as support, so this state must win), `holding` = within 1 ATR above
    support, else `above`. Rows outside the band are cleared. Returns the holding/broken rows to log."""
    import entry_timing
    touches = []
    for r in rows:
        r.update(support="", atr_above_support="", support_state="")
        if not is_near(r, near_pct):
            continue
        try:
            t = entry_timing.assess(history(r["ticker"])["rows"], timing_cfg)
        except Exception:  # noqa: BLE001 - no history: leave blank, never block the daily check
            continue
        a = t.get("atr_above_support")
        state = ("broken" if t["verdict"] == "breaking_down" else "holding" if a is not None and a <= 1 else "above")
        r.update(support="" if t.get("support") is None else round(t["support"], 4),
                 atr_above_support="" if a is None else round(a, 2), support_state=state)
        if state != "above":
            touches.append({"date": t.get("date") or r.get("last_close_date", ""), "ticker": r["ticker"], "state": state,
                            **{k: r.get(k, "") for k in ("currency", "support", "atr_above_support", "entry_price", "pct_to_entry")},
                            "close": r.get("last_close", "")})
    return touches


def log_touches(touches: list[dict], path: Path = TOUCHES) -> None:
    """Append to portfolio/support_touches.csv, one row per stock per day (a re-run the same day adds nothing)."""
    seen = {(r["date"], r["ticker"]) for r in read(path)}
    new = [t for t in touches if (t["date"], t["ticker"]) not in seen]
    if not new:
        return
    head = not path.exists()
    with path.open("a", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=TOUCH_COLS)
        if head:
            w.writeheader()
        w.writerows({k: t.get(k, "") for k in TOUCH_COLS} for t in new)


def support_label(r: dict) -> str:
    """'84.10 holding (0.6 ATR)', 'broken: still falling', '120.00 (2.3 ATR above)' or ''."""
    st_ = r.get("support_state")
    if st_ == "broken":
        return "broken: still falling"
    if not st_ or r.get("support") in (None, ""):
        return ""
    lvl, a = f"{float(r['support']):,.2f}", r.get("atr_above_support")
    return f"{lvl} holding ({float(a):.1f} ATR)" if st_ == "holding" else f"{lvl} ({float(a):.1f} ATR above)" if a not in (None, "") else lvl


def in_check_window(now_ny: dt.datetime, cfg: dict) -> bool:
    """Weekday, within [entry].intraday_window_et of New York time (launchd fires at two UK times a day so one
    lands ~10:30 ET across the weeks when UK and US clocks change on different dates)."""
    lo, hi = cfg["entry"].get("intraday_window_et", ["10:15", "11:15"])
    return now_ny.weekday() < 5 and lo <= now_ny.strftime("%H:%M") <= hi


def intraday_hits(rows: list[dict], price_fn, today: str, skip_short: float | None = None) -> tuple[list[dict], list[str]]:
    """US-listed rows whose live price today is at/below the entry price. Returns (hits, skipped notes).
    A stale price (no trade today: a holiday or a halt) is never a hit."""
    hits, notes = [], []
    for r in rows:
        if Ticker(r["ticker"]).exchange or r.get("expires", "9999") < today or blocked(r, skip_short):
            continue
        try:
            q = price_fn(r["ticker"])
        except DataError as e:
            notes.append(f"{r['ticker']}: no live price ({str(e)[:80]})")
            continue
        if q["date"] != today:
            notes.append(f"{r['ticker']}: no trade today (last {q['date']})")
            continue
        if q["price"] <= float(r["entry_price"]):
            hits.append({"ticker": r["ticker"], "hit_date": today, "close": round(q["price"], 4),
                         "entry_price": float(r["entry_price"]), "intraday": True, "time": q["time"][11:16] + " ET",
                         "source_url": q["url"]})
    return hits, notes


def merge_hits(existing: list[dict], new: list[dict]) -> list[dict]:
    """Existing hits first; a new hit for a stock already waiting adds its intraday details to that entry (2026-11-16: UHS
    was already waiting from the daily check, so its intraday hit was dropped and the intraday research skipped it)."""
    by = {h["ticker"]: h for h in existing}
    for h in new:
        if h["ticker"] not in by:
            existing = existing + [h]
        elif h.get("intraday"):
            by[h["ticker"]].update(h)
    return existing


def pending_hits(rows: list[dict], held: set[str]) -> list[dict]:
    """Every watched stock that hit its entry price and has not been re-researched yet (a re-research replaces the
    row and clears hit_date), whether or not the price has since bounced back above it (2026-11-16: a dip that
    recovered before the weekly run used to drop off the list unresearched)."""
    return [{"ticker": r["ticker"], "hit_date": r["hit_date"], "close": r["last_close"], "entry_price": float(r["entry_price"])}
            for r in rows if r.get("hit_date") and r["ticker"] not in held]


def notify(title: str, msg: str) -> None:
    subprocess.run(["osascript", "-e", f'display notification "{msg.replace(chr(34), "")}" with title "{title}"'],
                   capture_output=True)


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("cmd", choices=["check", "backfill", "list", "intraday", "rescore"])
    ap.add_argument("--force", action="store_true", help="intraday: run outside the New York time window")
    ap.add_argument("--asof", default=dt.date.today().isoformat())
    ap.add_argument("--near", action="store_true", help="list: close-to-entry stocks only")
    a = ap.parse_args(argv)
    cfg = load_config()
    if a.cmd == "backfill":
        from decision_log import decision_from_eval
        with (ROOT / "portfolio" / "decisions.csv").open() as fh:
            latest = {}
            for r in csv.DictReader(fh):
                latest[r["ticker"]] = r  # last decision per stock
        rows, added = read(), 0
        have = {r["ticker"] for r in rows}
        for t, r in latest.items():
            if t in have or not r.get("evaluation"):
                continue
            ev = ROOT / r["evaluation"]
            if not ev.exists():
                continue
            d = decision_from_eval(ev.read_text())
            d["decision"], d["ticker"] = r["decision"], t  # the logged decision (relabels applied)
            vp = ev.with_name(ev.name.replace("-evaluation.md", "-valuation.json"))
            if not vp.exists() and int(d.get("conviction") or 0) >= cfg["entry"]["min_conviction"]:
                subprocess.run([str(ROOT / "bin" / "py"), "scripts/valuation.py", t, "--asof", ev.name[:10]],
                               cwd=ROOT, capture_output=True)
            val = json.loads(vp.read_text()) if vp.exists() else None
            new = row_from_decision(d, r["evaluation"], r["date"], cfg, val, (val or {}).get("quote_currency", ""),
                                    scorecard_entry(d, ev, cfg))
            if new:
                rows, added = upsert(rows, new, t), added + 1
        write(rows)
        print(json.dumps({"added": added, "watching": len(rows)}))
        return 0
    if a.cmd == "rescore":  # one-off (2026-11-18): every row's entry price re-set from the scorecard
        from decision_log import decision_from_eval
        out, kept, moved, dropped = [], 0, [], []
        for r in read():
            ev = ROOT / (r.get("evaluation") or "")
            if not r.get("evaluation") or not ev.exists():
                out.append(r)
                continue
            d = dict(decision_from_eval(ev.read_text()), ticker=r["ticker"], decision=r["decision"])
            sc = scorecard_entry(d, ev, cfg)
            if sc == "":  # unscorable (pre-scorecard research): keep the row exactly, incl. the 16 Nov margin rescale
                out.append(r)
                continue
            vp = ev.with_name(ev.name.replace("-evaluation.md", "-valuation.json"))
            new = row_from_decision(d, r["evaluation"], r["set_date"], cfg, json.loads(vp.read_text()) if vp.exists() else None,
                                    r.get("currency", ""), sc)
            if not new:
                dropped.append(r["ticker"])
                continue
            new["points_short"] = points_short(d, ev, cfg)
            new.update({k: r[k] for k in ("last_close", "last_close_date", "split_checked") if r.get(k)})
            if abs(float(new["entry_price"]) - float(r["entry_price"])) > 1e-9:
                moved.append((r["ticker"], float(r["entry_price"]), new["entry_price"]))
            else:  # unchanged: keep its hit / near / skipped history
                new = r
            kept += 1
            out.append(new)
        write(out)
        print(json.dumps({"kept": kept, "moved": len(moved), "dropped": dropped, "sample": moved[:15]}))
        return 0
    rows = read()
    if a.cmd == "intraday":
        from zoneinfo import ZoneInfo
        now_ny = dt.datetime.now(ZoneInfo("America/New_York"))
        if not a.force and not in_check_window(now_ny, cfg):
            print(json.dumps({"skipped": f"outside the check window ({now_ny:%a %H:%M} New York)"}))
            return 0
        from prices import live_price
        today = now_ny.date().isoformat()
        hits, notes = intraday_hits(rows, live_price, today, cfg["entry"].get("skip_hit_points_short"))
        stp = ROOT / "portfolio" / "state.json"
        state = json.loads(stp.read_text())
        held = set(state.get("holdings", {}))
        hits = [h for h in hits if h["ticker"] not in held]
        if hits:
            state["entry_hits"] = merge_hits(state.get("entry_hits") or [], hits)
            tmp = stp.with_suffix(".tmp")
            tmp.write_text(json.dumps(state, indent=1, sort_keys=True))
            tmp.replace(stp)
            for r in rows:
                if r["ticker"] in {h["ticker"] for h in hits}:
                    r["hit_date"] = r.get("hit_date") or today
            write(rows)
            out = ROOT / "reports" / "entry-watch"
            out.mkdir(parents=True, exist_ok=True)
            L = [f"# Intraday entry check — {today} {now_ny:%H:%M} New York", "",
                 f"{len(hits)} US stock(s) traded at or below their entry price; each is re-researched now "
                 "(never bought on price alone).", "", "| Stock | Live price | Entry price | Time | Source |", "|---|---|---|---|---|"]
            L += [f"| {h['ticker']} | {h['close']:,.2f} | {h['entry_price']:,.2f} | {h['time']} | {h['source_url']} |" for h in hits]
            (out / f"{today}-intraday.md").write_text("\n".join(L + [""] + [f"- {n}" for n in notes]) + "\n")
            notify("Paper portfolio: entry price hit (intraday)",
                   ", ".join(h["ticker"] for h in hits) + " -> re-researching now")
        print(json.dumps({"checked_at": f"{now_ny:%H:%M} New York", "hits": [h["ticker"] for h in hits], "notes": notes}))
        return 0
    near_pct = float(cfg["entry"].get("near_pct", 10))
    if a.cmd == "check":
        from fetch_data import Fetcher
        from portfolio import Market, price_provider
        mkt = Market(Fetcher(cfg, refresh=True), a.asof, cfg, price_provider(cfg))
        split_notes = adjust_splits(rows, mkt.history, a.asof)
        rows, hits, entered = check(rows, mkt.quote, a.asof, near_pct, cfg["entry"].get("skip_hit_points_short"))
        log_touches(support_states(rows, mkt.history, cfg["entry_timing"], near_pct))
        write(rows)
        stp = ROOT / "portfolio" / "state.json"
        state = json.loads(stp.read_text())
        pending = {r["ticker"] for r in rows if r.get("hit_date")}  # a re-research replaces the row (clears it)
        state["entry_hits"] = merge_hits(
            pending_hits(rows, set(state.get("holdings", {}))),
            [h for h in state.get("entry_hits") or [] if h.get("intraday") and h["ticker"] in pending])
        tmp = stp.with_suffix(".tmp")
        tmp.write_text(json.dumps(state, indent=1, sort_keys=True))
        tmp.replace(stp)
        out = ROOT / "reports" / "entry-watch"
        out.mkdir(parents=True, exist_ok=True)
        close = near(rows, near_pct)
        fmt = lambda x: "" if x in (None, "") else f"{float(x):,.2f}"  # noqa: E731
        rest = [r for r in sorted(rows, key=lambda r: -float(r.get("pct_to_entry") or -999)) if r not in close][:15]
        L = [f"# Entry watch — {a.asof}", "",
             f"{len(rows)} stocks watched; {len(hits)} at or below their entry price"
             + (": " + ", ".join(h["ticker"] for h in hits) + " (re-researched first next run)" if hits else "")
             + f"; {len(close)} within {near_pct:g}% of it.", "",
             f"## Close to entry (within {near_pct:g}%)", "",
             "Information only: a stock is re-researched when it closes at or below its entry price, never bought on price.",
             "", "| Stock | Last close | Entry price | To entry | In range since | Support | Why not a buy yet |", "|---|---|---|---|---|---|---|"]
        L += [f"| {r['ticker']}{' **HIT**' if r.get('hit_date') else ' (hit skipped: too far from 4)' if r.get('skipped_hit_date') else ''} | {fmt(r.get('last_close'))} {r.get('currency', '')} | "
              f"{fmt(r['entry_price'])} | {float(r['pct_to_entry']):+.1f}% | {r.get('near_since', '')} | {support_label(r)} | "
              f"{why_not_yet(r).replace('|', '/')} |" for r in close] or ["| none | | | | | | |"]
        L += ["", "## Next closest", "", "| Stock | Last close | Entry price | To entry | Source | Set |", "|---|---|---|---|---|---|"]
        L += [f"| {r['ticker']} | {fmt(r.get('last_close'))} {r.get('currency', '')} | {fmt(r['entry_price'])} | "
              f"{r.get('pct_to_entry', '')}% | {r['source']} | {r['set_date']} |" for r in rest]
        (out / f"{a.asof}.md").write_text("\n".join(L) + "\n")
        if hits:
            notify("Paper portfolio: entry price hit", ", ".join(h["ticker"] for h in hits) + " -> re-research next run")
        new_near = [r for r in entered if r not in hits]
        if new_near:
            notify("Paper portfolio: close to entry price",
                   ", ".join(f"{r['ticker']} ({float(r['pct_to_entry']):+.1f}%)" for r in new_near)
                   + f" now within {near_pct:g}% of the entry price")
        print(json.dumps({"watching": len(rows), "hits": [h["ticker"] for h in hits],
                          "close_to_entry": [r["ticker"] for r in close], "entered": [r["ticker"] for r in new_near],
                          **({"splits": split_notes} if split_notes else {})}))
        return 0
    for r in (near(rows, near_pct) if a.near else sorted(rows, key=lambda r: -float(r.get("pct_to_entry") or -999))):
        print(f"{r['ticker']:12} entry {r['entry_price']:>10} {r.get('currency', ''):4} close {r.get('last_close', '?'):>10} "
              f"to entry {r.get('pct_to_entry', '?')}%  ({r['source']})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
