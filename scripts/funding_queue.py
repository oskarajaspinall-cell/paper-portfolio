"""Funding queue (design by Claude 2026-10-18, owner-approved): a conviction-4+ CORE BUY rejected only because
it would take cash below the regime reserve (or the cash floor) waits here instead of being lost. No AI.

- Added automatically by `portfolio.place_orders` / `fill_pending` when such a rejection happens; it keeps the
  full trade request, the close it was decided at and the evaluation's base fair value.
- `review` (weekdays, bin/fill-pending; and at the start of the weekly swap step): drops an idea that is now
  held or ordered, older than `[funding_queue].max_days`, or whose close rose more than `max_rise_pct` above the
  decision price (the research is then too stale to act on); then resubmits the waiting ideas best base-fair-value
  upside first. An idea that now fits is queued for the next open with every rule checked again; one that still
  breaches only the cash reserve keeps waiting; any other rejection drops it.
- `brief` writes the weekly swap brief (the best waiting idea vs the weakest CORE holdings) for the
  swap-reviewer agent; a swap is an ordinary BUY with `replaces`, validated by portfolio.py like any other.
The reserve is never relaxed: a queued idea only buys with room above it, or by replacing a holding.
Events are logged in portfolio/funding_queue.csv.

    python scripts/funding_queue.py list
    python scripts/funding_queue.py review [--asof YYYY-MM-DD] [--dry-run]
    python scripts/funding_queue.py sweep [--asof YYYY-MM-DD] [--dry-run]   (cash above the floor into underweight holdings)
    python scripts/funding_queue.py add <requests.json> [--asof YYYY-MM-DD]   (backfill a rejected BUY)
    python scripts/funding_queue.py brief --out runs/<date>/funding-queue.md [--asof YYYY-MM-DD]
"""
from __future__ import annotations

import argparse
import copy
import datetime as dt
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import ROOT, DataError, Ticker, load_config  # noqa: E402

PORT = ROOT / "portfolio"
EVENT_COLS = ["date", "ticker", "event", "detail"]
QUEUEABLE = {"CASH_RESERVE", "CASH_MIN"}  # breaches that more cash fixes; sector / holdings caps need a sale


def settings(cfg: dict) -> dict:
    fq = cfg.get("funding_queue") or {}
    return {"max_days": int(fq.get("max_days", 30)), "max_rise_pct": float(fq.get("max_rise_pct", 10)),
            "swap_candidates": int(fq.get("swap_candidates", 3)),
            "starter_min_fraction": float(fq.get("starter_min_fraction", 0.5)),
            "min_step_pct": float(fq.get("min_step_pct", 1.0)),
            "auto_swap_min_gap_pp": float(fq.get("auto_swap_min_gap_pp", 15)),
            "fair_value_weight": float(fq.get("fair_value_weight", 0.5)),
            "min_hold_days": int(fq.get("min_hold_days", 30)),
            "min_trade_cap_pct": float(fq.get("min_trade_cap_pct", 2.5)),
            "sweep_min_pct": float(fq.get("sweep_min_pct", 0.3))}


def queueable(rej: dict, req: dict | None, cfg: dict) -> bool:
    """A conviction-4+ CORE BUY stopped only by cash. 2026-12-13: also one that named a replacement whose sale didn't
    free enough (CF and FHI were lost that way); the queue's automatic swap then picks the funding."""
    if (req is None or rej.get("action") != "BUY" or rej.get("type") != "CORE" or not rej.get("breaches")
            or not set(rej["breaches"]) <= QUEUEABLE
            or int(req.get("conviction") or 0) < int(cfg["core"].get("min_buy_conviction", 4))):
        return False
    return rej.get("rule") in QUEUEABLE if req.get("replaces") else rej.get("rule") == "REPLACEMENT_REQUIRED"


def swap_edge(new: str, held: str, today: str, new_close: float, held_close: float, cfg: dict) -> tuple[bool, str]:
    """2026-12-13 (SHA:600211 for SHA:603939): an idea may replace a holding still at the buy bar only by beating it
    by auto_swap_min_gap_pp on BOTH fair-value and expected-value upside, whoever names the swap."""
    gap = settings(cfg)["auto_swap_min_gap_pp"]
    parts = {}
    for t, c in ((new, new_close), (held, held_close)):
        fv = ((latest_valuation(t, today)[0] or {}).get("fair_value") or {}).get("base")
        parts[t] = upside_parts(t, today, fv, c)
    (nf, ne), (hf, he) = parts[new], parts[held]
    if None in (nf, ne, hf, he):
        return False, "fair-value or expected-value upside missing, so the 15pp swap test can't be passed"
    if nf - hf < gap or ne - he < gap:
        return False, (f"upside edge under {gap:g}pp: fair value {nf:+.0f}% vs {hf:+.0f}%, "
                       f"expected value {ne:+.0f}% vs {he:+.0f}%")
    return True, ""


def latest_valuation(ticker: str, on_or_before: str) -> tuple[dict, str] | tuple[None, None]:
    """The newest research/<slug>/<date>-valuation.json on/before the date (fair values in the quote currency)."""
    d = ROOT / "research" / Ticker(ticker).slug
    files = sorted(p for p in d.glob("20??-??-??-valuation.json") if p.name[:10] <= on_or_before)
    if not files:
        return None, None
    return json.loads(files[-1].read_text()), str(files[-1].relative_to(ROOT))


def log_events(rows: list[dict], port_dir: Path = PORT) -> None:
    from portfolio import append_csv
    append_csv(port_dir / "funding_queue.csv", EVENT_COLS, rows)


def enqueue(state: dict, rejections: list[dict], requests: list[dict], quote, cfg: dict, today: str,
            port_dir: Path = PORT) -> bool:
    """Add queueable rejections to state["funding_queue"] (in place). `quote(ticker)` gives the close used.
    Re-adding the same decision (same research note) keeps its original date and price. True if changed."""
    st, q, events = settings(cfg), state.setdefault("funding_queue", []), []
    by_ticker = {r.get("ticker"): r for r in requests}
    for rej in rejections:
        req = by_ticker.get(rej.get("ticker"))
        if not queueable(rej, req, cfg):
            continue
        t = req["ticker"]
        old = next((e for e in q if e["ticker"] == t), None)
        if old and old["request"].get("research_note") == req.get("research_note"):
            continue  # the same decision is already waiting
        try:
            qt = quote(t)
        except DataError:
            continue
        val, vpath = latest_valuation(t, today)
        fv = ((val or {}).get("fair_value") or {}).get("base")
        entry = {"ticker": t, "added": today,
                 "expires": (dt.date.fromisoformat(today) + dt.timedelta(days=st["max_days"])).isoformat(),
                 "decision_price": qt["close"], "currency": qt["currency"], "price_date": qt.get("date"),
                 "fair_value_base": fv, "valuation": vpath,
                 # the queue chooses the funding itself (auto_swaps), so a named replacement is not kept
                 "request": {k: copy.deepcopy(v) for k, v in req.items()
                             if k not in ("replaces", "replacement_reason") and not k.startswith("_")}}
        if old:
            q.remove(old)
        q.append(entry)
        events.append({"date": today, "ticker": t, "event": "ADDED",
                       "detail": f"conviction {req.get('conviction')}; {rej['detail']}"[:300]})
    if events:
        log_events(events, port_dir)
    return bool(events)


def drop_ordered(state: dict, tickers: set[str], today: str, port_dir: Path = PORT) -> bool:
    """A queued idea that got an order by any route (research loop, swap, resubmission) leaves the queue."""
    q = state.get("funding_queue") or []
    gone = [e for e in q if e["ticker"] in tickers and e.get("stage") != "topup"]
    if not gone:
        return False
    state["funding_queue"] = [e for e in q if e not in gone]
    log_events([{"date": today, "ticker": e["ticker"], "event": "ORDERED", "detail": "order placed"} for e in gone],
               port_dir)
    return True


def expected_value(ticker: str, on_or_before: str | None = None) -> tuple[float | None, str | None]:
    """Owner-approved 2026-11-08: the analyst's own probability-weighted 12-month value from the latest evaluation's
    Decision block (bear/base/bull `target_price_12m` x `probability`, quote currency). It weighs the research,
    where the mechanical base fair value can be fragile (e.g. a DCF on net income when float distorts cash flow).
    (None, None) when no evaluation has scenarios."""
    from check_docs import decision_block
    d = ROOT / "research" / Ticker(ticker).slug
    for p in sorted((p for p in d.glob("20??-??-??-evaluation.md")
                     if on_or_before is None or p.name[:10] <= on_or_before), reverse=True):
        blk, _ = decision_block(p.read_text())
        sc = (blk or {}).get("scenarios") or {}
        pts = [(float(v["probability"]), float(v["target_price_12m"])) for v in sc.values()
               if isinstance(v, dict) and v.get("probability") is not None and v.get("target_price_12m")]
        w = sum(pr for pr, _ in pts)
        if pts and w > 0:
            return sum(pr * t for pr, t in pts) / w, str(p.relative_to(ROOT))
    return None, None


FV_WEIGHT = 0.5  # default for [funding_queue].fair_value_weight


def value_and_basis(ticker: str, today: str | None, fair_value_base: float | None,
                    fv_weight: float | None = None) -> tuple[float | None, str]:
    """Owner rule 2026-11-08: the mechanical base fair value counts as much as the analyst's expected 12-month
    value: value = w x base fair value + (1 - w) x expected value (w = `[funding_queue].fair_value_weight`, 0.5).
    Either alone when the other is missing."""
    w = FV_WEIGHT if fv_weight is None else fv_weight
    ev, _ = expected_value(ticker, today)
    if fair_value_base and not fv_reliable(ticker, today):  # 2026-11-09 sanity flag: an unreliable model is ignored
        fair_value_base = None
    if ev and fair_value_base:
        return w * fair_value_base + (1 - w) * ev, f"blend ({w:.0%} base fair value, {1 - w:.0%} expected 12-month value)"
    if ev:
        return ev, "expected 12-month value"
    return (fair_value_base, "base fair value") if fair_value_base else (None, "n/a")


def fv_reliable(ticker: str, today: str | None) -> bool:
    import valuation
    val, _ = latest_valuation(ticker, today or dt.date.today().isoformat())
    return valuation.is_reliable(val) if val else True


def disagreement(ticker: str, today: str | None, fair_value_base: float | None, close: float | None) -> float | None:
    """Gap in pp between the base-fair-value upside and the expected-value upside (flagged when large)."""
    ev, _ = expected_value(ticker, today)
    if not (ev and fair_value_base and close):
        return None
    return (fair_value_base / close - 1) * 100 - (ev / close - 1) * 100


def _upside(e: dict) -> float | None:
    """Upside to the expected 12-month value (else the base fair value) at the latest close."""
    v, _ = value_and_basis(e["ticker"], None, e.get("fair_value_base"))
    c = e.get("last_close") or e.get("decision_price")
    return (v / c - 1) * 100 if v and c else None


def upside_parts(ticker: str, today: str | None, fair_value_base: float | None, close: float | None
                 ) -> tuple[float | None, float | None]:
    """(fair-value upside %, expected-12-month-value upside %) at `close`; None for a missing or unreliable input.
    The swap hurdle needs both separately (V2.3). They share fundamental inputs, so requiring both filters out
    valuation-scaling noise; it does not validate two independent theses. That makes swaps intentionally rare."""
    if not close:
        return None, None
    fv = fair_value_base if fair_value_base and fv_reliable(ticker, today) else None
    ev, _ = expected_value(ticker, today)
    return ((fv / close - 1) * 100 if fv else None), ((ev / close - 1) * 100 if ev else None)


def swap_eligible(cand: dict, idea: dict, cfg: dict, today: str) -> tuple[bool, str]:
    """V2.3 swap guards for the weekly swap-reviewer (owner request 2026-11-16). The holding to be sold must be
    (1) at least `min_hold_days` old (fresh entries are not churned), (2) thesis intact (still at the buy bar: a
    broken thesis belongs to the downgrade / fundamental-stop path, not an ad-hoc swap), and (3) beaten by the idea
    by `auto_swap_min_gap_pp` on BOTH fair-value upside and expected-12-month-value upside."""
    st = settings(cfg)
    ed = cand.get("entry_date")
    if ed and (dt.date.fromisoformat(today) - dt.date.fromisoformat(ed)).days < st["min_hold_days"]:
        return False, f"held under {st['min_hold_days']} days"
    if int(cand.get("conviction") or 0) < int(cfg["core"]["min_buy_conviction"]):
        return False, "thesis not intact (below the buy bar: downgrade path)"
    ifv, iev = upside_parts(idea["ticker"], today, idea.get("fair_value_base"), idea.get("last_close") or idea.get("decision_price"))
    if None in (ifv, iev, cand.get("fv_upside_pct"), cand.get("ev_upside_pct")):
        return False, "fair-value or expected-value upside missing"
    gap = st["auto_swap_min_gap_pp"]
    if ifv - cand["fv_upside_pct"] < gap or iev - cand["ev_upside_pct"] < gap:
        return False, f"upside edge under {gap:g}pp on fair value or expected value"
    return True, ""


def _rank(q: list[dict]) -> list[dict]:
    """Top-ups of positions already started come first (finish what we started), then the best upside."""
    return sorted(q, key=lambda e: (e.get("stage") != "topup", _upside(e) is None, -(_upside(e) or 0)))


def room(state_path: Path, mkt, cfg: dict, watch: dict, today: str) -> dict:
    """Cash above the reserve once the pending orders fill, as % of the portfolio (0.1% margin: the Engine keeps its
    own 0.5% cost margin and re-checks the floor at the fill, 2026-12-12)."""
    from portfolio import Engine, load_state, mark, totals
    state = load_state(state_path, cfg)
    mark(state, mkt)
    work = copy.deepcopy(state)
    eng = Engine(work, mkt, cfg, watch, today)
    eng.process([copy.deepcopy(o["request"]) for o in state.get("pending", [])])
    tt = totals(work)
    return {"pct": tt["cash"] / tt["total"] * 100 - eng.reserve["pct"] - 0.1, "engine": eng, "state": work}


TELEMETRY_COLS = ["date", "cash_pct", "available_cash_pct", "open_core_topup_reserve_pct", "available_tactical_cap_pct",
                  "starters_waiting", "starters_blocked_by_cap", "regime_stress"]


def log_telemetry(state_path: Path, mkt, cfg: dict, watch: dict, today: str, port_dir: Path = PORT) -> dict | None:
    """V2.3: one row a day in portfolio/cash_telemetry.csv (residual mode only) so the effect of core top-up reserves on
    the tactical sleeve is visible: how often a waiting starter zeroes out tactical capacity, how many are blocked by
    a cap rather than by cash, and the (read-only) macro stress score next to it."""
    import cash_policy
    if not cash_policy.residual_mode(cfg):
        return None
    from portfolio import append_csv
    r = room(state_path, mkt, cfg, watch, today)
    work, eng = r["state"], r["engine"]
    from portfolio import totals
    tt = totals(work)
    pv = tt["total"]
    floor = float(cfg["portfolio"]["min_cash_pct"]) / 100
    avail = cash_policy.available_cash(tt["cash"], pv, floor) * 100
    reserve, per = eng.core_topup_detail(work)
    tac = cash_policy.tactical_cap(tt["tactical"] / pv, max(0.0, avail - reserve) / 100,
                                   float(cfg["tactical"]["max_sleeve_pct"]) / 100) * 100
    try:
        import regime
        stress = (regime.latest(today) or {}).get("stress")
    except Exception:
        stress = None
    row = {"date": today, "cash_pct": round(tt["cash"] / pv * 100, 2), "available_cash_pct": round(avail, 2),
           "open_core_topup_reserve_pct": round(reserve, 2), "available_tactical_cap_pct": round(tac, 2),
           "starters_waiting": len(per), "starters_blocked_by_cap": sum(1 for x in per.values() if x <= 1e-9),
           "regime_stress": "" if stress is None else stress}
    append_csv(port_dir / "cash_telemetry.csv", TELEMETRY_COLS, [row])
    return row


def _request(e: dict, today: str) -> dict:
    req = copy.deepcopy(e["request"])
    stage = e.get("stage", "full")
    if stage == "topup":
        req["action"] = "ADD"
        req.pop("replaces", None)
        req.pop("replacement_reason", None)
    req["funding_stage"] = stage
    req["reason"] = (f"{req.get('reason', '')} [funding queue: decided {e['added']} at {e['decision_price']:g}; "
                     + (("top-up to size" if e.get("kind") == "underweight" else "top-up of the starter position")
                        if stage == "topup" else "resubmitted")
                     + f" {today} with room above the cash reserve]").strip()
    return req


def topup_settings(cfg: dict) -> dict:
    c = cfg.get("core", {})
    return {"band": float(c.get("topup_band_pp", 2)), "max_eval_days": int(c.get("topup_max_eval_days", 35)),
            "max_fall": float(c.get("topup_max_fall_pct", 10)), "bar": int(c.get("min_buy_conviction", 4))}


def _latest_eval_date(ticker: str, today: str) -> str | None:
    d = ROOT / "research" / Ticker(ticker).slug
    evs = sorted(p.name[:10] for p in d.glob("20??-??-??-evaluation.md") if p.name[:10] <= today)
    return evs[-1] if evs else None


def underweight_topups(state: dict, mkt, cfg: dict, today: str, band: float | None = None) -> list[dict]:
    """Owner request 2026-11-08: a CORE holding still at conviction 4+ that drifted more than `topup_band_pp` below
    its size (target_pct, else the plain conviction size it was bought at) is brought back to it as a
    funding-queue top-up -- only while its latest evaluation is under `topup_max_eval_days` old and the price is
    no more than `topup_max_fall_pct` below that evaluation's close (a bigger fall needs a re-check first: the
    dip radar / weekly scan route it to research). Cash above the reserve only; winners are never trimmed to size."""
    from portfolio import totals
    ts, tt = topup_settings(cfg), totals(state)
    if not tt["total"]:
        return []
    queued = {e["ticker"] for e in state.get("funding_queue") or []}
    ordered = {o["request"]["ticker"] for o in state.get("pending", [])}
    out = []
    for t, h in state["holdings"].items():
        conv = h.get("conviction")
        if h["type"] != "CORE" or not conv or conv < ts["bar"] or t in queued or t in ordered:
            continue
        w = h["market_value_usd"] / tt["total"] * 100
        # the size it was bought at: target_pct (vol-scaled entries since 2026-10-16), else the plain conviction size
        size = float(h.get("target_pct") or cfg["core"]["conviction_size_pct"][str(conv)])
        if size - w <= (ts["band"] if band is None else band):
            continue
        ev = _latest_eval_date(t, today) or h.get("entry_date")
        if not ev or (dt.date.fromisoformat(today) - dt.date.fromisoformat(ev)).days > ts["max_eval_days"]:
            continue
        try:
            rows = [r for r in mkt.history(t)["rows"] if r["date"] <= ev and r.get("close")]
            qt = mkt.quote(t)
        except (DataError, KeyError, AttributeError):
            continue
        if not rows:
            continue
        ev_close = rows[-1]["close"]
        if qt["close"] < ev_close * (1 - ts["max_fall"] / 100):
            continue
        val, vpath = latest_valuation(t, today)
        out.append({"ticker": t, "stage": "topup", "kind": "underweight", "added": ev, "target_pct": round(size, 2),
                    "expires": (dt.date.fromisoformat(ev) + dt.timedelta(days=ts["max_eval_days"])).isoformat(),
                    "decision_price": ev_close, "currency": qt["currency"], "price_date": rows[-1]["date"],
                    "fair_value_base": ((val or {}).get("fair_value") or {}).get("base"), "valuation": vpath,
                    "request": {"ticker": t, "action": "ADD", "position_type": "CORE", "conviction": int(conv),
                                "reason": f"top-up to size: {w:.1f}% vs its {size:.1f}% size, conviction {conv} "
                                          f"(evaluation {ev})"}})
    return out


def sweep(state_path: Path, mkt, cfg: dict, watch: dict, today: str, now: dt.datetime | None = None,
          port_dir: Path = PORT) -> dict:
    """Owner request 2026-12-12 (use all the cash): cash above the floor goes, as next-open ADDs, into conviction-4+
    CORE holdings below their size, largest gap first, never past the size, every rule re-checked by place_orders.
    Waits while orders are pending or a new idea is queued (that cash is the idea's). Steps of at least
    sweep_min_pct; no minimum-trade rule beyond that (costs are proportional, no fixed commission)."""
    from portfolio import load_state, place_orders, totals
    st, state = settings(cfg), load_state(state_path, cfg)
    out = {"swept": [], "skipped": None}
    if state.get("pending"):
        out["skipped"] = "orders pending"
        return out
    if any(e.get("stage") != "topup" for e in state.get("funding_queue") or []):
        out["skipped"] = "a new idea is waiting in the funding queue"
        return out
    r = room(state_path, mkt, cfg, watch, today)
    # queued top-ups count too: the sweep is what fills them between weekly runs
    cands = underweight_topups({**r["state"], "funding_queue": []}, mkt, cfg, today, band=0)
    pv = totals(r["state"])["total"]
    gap = {e["ticker"]: e["target_pct"] - r["state"]["holdings"][e["ticker"]]["market_value_usd"] / pv * 100 for e in cands}
    for e in sorted(cands, key=lambda e: -gap[e["ticker"]]):
        r = room(state_path, mkt, cfg, watch, today)
        step = min(gap[e["ticker"]], r["pct"])
        if step < st["sweep_min_pct"]:
            continue
        h = r["state"]["holdings"][e["ticker"]]
        req = dict(e["request"], cap_pct=round(h["market_value_usd"] / pv * 100 + step, 2))
        req["reason"] = req["reason"].replace("top-up to size", "cash sweep")
        res = place_orders([req], state_path, mkt, cfg, watch, today, port_dir=port_dir, now=now)
        if res["placed"]:
            out["swept"].append({"ticker": e["ticker"], "step_pct": round(step, 2), "to_pct": req["cap_pct"],
                                 "target_pct": e["target_pct"], "usd": round(step / 100 * pv)})
            log_events([{"date": today, "ticker": e["ticker"], "event": "SWEEP",
                         "detail": f"+{step:.2f}% to {req['cap_pct']:.2f}% of {e['target_pct']:.2f}%"}], port_dir)
    return out


def review(state_path: Path, mkt, cfg: dict, watch: dict, today: str, now: dt.datetime | None = None,
           dry_run: bool = False, port_dir: Path = PORT, weekly: bool = True) -> dict:
    """Drop stale ideas, then, best first (top-ups before new names): a full-size order when it fits; otherwise
    a starter position when the room above the reserve is at least starter_min_fraction of its target (the rest
    stays queued as a top-up); a top-up in steps of at least min_step_pct whenever room appears.
    Residual-cash mode (V2.3): steps are at least cash_policy.min_trade (a final step that completes the target may be
    smaller), and top-ups of held positions run only with weekly=True (the weekly run); daily runs start new names."""
    from portfolio import atomic_write, load_state, place_orders
    st = settings(cfg)
    state = load_state(state_path, cfg)
    out = {"resubmitted": [], "started": [], "topped_up": [], "dropped": [], "waiting": [], "added_topups": []}
    events = []
    new = underweight_topups(state, mkt, cfg, today)
    if new:
        state.setdefault("funding_queue", []).extend(new)
        out["added_topups"] = [e["ticker"] for e in new]
        events += [{"date": today, "ticker": e["ticker"], "event": "ADDED", "detail": e["request"]["reason"]} for e in new]
    q = state.get("funding_queue") or []
    if not q:
        return out
    held = set(state["holdings"])
    ordered = {o["request"]["ticker"] for o in state.get("pending", [])}
    keep = []
    ts = topup_settings(cfg)

    def drop(e, why):
        out["dropped"].append({"ticker": e["ticker"], "reason": why})
        events.append({"date": today, "ticker": e["ticker"], "event": "DROPPED", "detail": why})

    for e in q:
        t, topup = e["ticker"], e.get("stage") == "topup"
        if not topup and (t in held or t in ordered):
            drop(e, "now held or ordered")
            continue
        if topup and t not in held and t not in ordered:
            drop(e, "the starter position is no longer held: top-up cancelled")
            continue
        if today > e["expires"]:
            drop(e, f"waited {st['max_days']} days" + (" (the position stays at its starter size)" if topup else
                                                        f" without room (decided {e['added']})"))
            continue
        try:
            c = mkt.quote(t)["close"]
        except DataError as x:
            keep.append(e)  # no price today: keep waiting, nothing is resubmitted blind
            e["note"] = f"no price {today}: {str(x)[:120]}"
            continue
        rise = (c / e["decision_price"] - 1) * 100
        if rise > st["max_rise_pct"]:
            drop(e, f"close {c:g} is {rise:+.1f}% above the decision price {e['decision_price']:g} "
                    f"(> {st['max_rise_pct']:g}%): the research is too stale to act on"
                    + ("; the position stays at its starter size" if topup else ""))
            continue
        if e.get("kind") == "underweight":
            h = state["holdings"].get(t) or {}
            if (h.get("conviction") or 0) < ts["bar"]:
                drop(e, f"conviction now {h.get('conviction')}: no top-up below the buy bar")
                continue
            if c < e["decision_price"] * (1 - ts["max_fall"] / 100):
                drop(e, f"close {c:g} is {(c / e['decision_price'] - 1) * 100:+.1f}% since its evaluation: "
                        "re-check before adding")
                continue
        e["last_close"] = c
        e.pop("note", None)
        keep.append(e)
    state["funding_queue"] = _rank(keep)
    if not dry_run:
        atomic_write(state_path, json.dumps(state, indent=1, sort_keys=True))
        log_events(events, port_dir)

    def save_entry(t, update=None):
        """Remove (update None) or update a queue entry in the saved state."""
        if dry_run:
            return
        s2 = load_state(state_path, cfg)
        qq = s2.get("funding_queue", [])
        if update is None:
            s2["funding_queue"] = [x for x in qq if x["ticker"] != t]
        else:
            for x in qq:
                if x["ticker"] == t:
                    x.update(update)
        atomic_write(state_path, json.dumps(s2, indent=1, sort_keys=True))

    def place(req):
        trial = place_orders([req], state_path, mkt, cfg, watch, today, dry_run=True, port_dir=port_dir, now=now)
        if trial["placed"] and not dry_run:
            real = place_orders([req], state_path, mkt, cfg, watch, today, port_dir=port_dir, now=now)
            if not real["placed"]:
                return None, real["rejected"]
        return trial["placed"], trial["rejected"]

    # one starter at a time: none while another starter's order is still waiting for its open (2026-10-19)
    starter_busy = any(x.get("stage") == "topup" and x["ticker"] in ordered for x in state["funding_queue"])
    for e in list(state["funding_queue"]):
        t = e["ticker"]
        if e.get("note"):
            out["waiting"].append({"ticker": t, "reason": e["note"]})
            continue
        if t in ordered:  # the starter order hasn't filled yet
            out["waiting"].append({"ticker": t, "reason": "starter order waiting for its open"})
            continue
        req = _request(e, today)
        if e.get("stage") == "topup":
            r = room(state_path, mkt, cfg, watch, today)
            h = r["state"]["holdings"].get(t)
            if not h:
                out["waiting"].append({"ticker": t, "reason": "starter not filled yet"})
                continue
            import cash_policy
            from portfolio import totals
            residual = cash_policy.residual_mode(cfg)
            if residual and not weekly:  # V2.3 anti-churn: top-ups once a week; the tactical reserve holds the cash
                out["waiting"].append({"ticker": t, "reason": "top-ups run in the weekly run"})
                continue
            pv = totals(r["state"])["total"]
            now_pct = h["market_value_usd"] / pv * 100
            target = e.get("target_pct") or r["engine"].core_size(int(req["conviction"]), t, r["state"])
            if target - now_pct < st["min_step_pct"]:
                save_entry(t)
                events.append({"date": today, "ticker": t, "event": "COMPLETE", "detail": f"at {now_pct:.2f}% of {target:.2f}%"})
                out["topped_up"].append({"ticker": t, "complete": True})
                if not dry_run:
                    log_events([events[-1]], port_dir)
                continue
            step = min(target, now_pct + max(0.0, r["pct"]))
            completes = step >= target - 1e-6
            mt = (cash_policy.min_trade(target / 100, st["min_trade_cap_pct"] / 100) * 100
                  if residual and not completes else st["min_step_pct"])
            if step - now_pct < mt:
                out["waiting"].append({"ticker": t, "reason": f"top-up: {now_pct:.2f}% of {target:.2f}%, "
                                                              f"room {max(0.0, r['pct']):.2f}%"})
                continue
            req["cap_pct"] = round(step, 2)
            placed, rej = place(req)
            if placed:
                done = step >= target - 1e-6
                save_entry(t) if done else None
                ev = {"date": today, "ticker": t, "event": "TOPPED_UP" if done else "TOPUP_STEP",
                      "detail": f"to {step:.2f}% of {target:.2f}%"}
                if not dry_run:
                    log_events([ev], port_dir)
                out["topped_up"].append({"ticker": t, "to_pct": round(step, 2), "target_pct": round(target, 2),
                                         "complete": done})
            else:
                out["waiting"].append({"ticker": t, "reason": "; ".join(x["rule"] for x in rej or [])})
            continue
        placed, rej = place(req)
        if placed:
            p = placed[0]
            out["resubmitted"].append({"ticker": t, "est_shares": p.get("est_shares"), "est_price": p.get("est_price"),
                                       "upside_pct": _upside(e)})
            save_entry(t)
            if not dry_run:
                log_events([{"date": today, "ticker": t, "event": "RESUBMITTED", "detail": "full size, next open"}],
                           port_dir)
            continue
        first = (rej or [{}])[0]
        if first.get("rule") == "REPLACEMENT_REQUIRED" and not queueable(first, e["request"], cfg):
            # a sector / holdings / country cap on top of the cash (e.g. another starter took the sector's room):
            # it stays for the weekly swap review, which can replace a holding (2026-10-19)
            out["waiting"].append({"ticker": t, "reason": "needs a replacement: " + first.get("detail", "")[:180],
                                   "upside_pct": _upside(e)})
            continue
        if not queueable(first, e["request"], cfg):
            save_entry(t)
            drop(e, f"{first.get('rule')}: {first.get('detail', '')}"[:300])
            if not dry_run:
                log_events([events[-1]], port_dir)
            continue
        # no room for the full size: a starter position when the room is at least half the target (2026-10-19)
        r = room(state_path, mkt, cfg, watch, today)
        target = r["engine"].sizer.target(int(req["conviction"]), t, r["state"])[0]
        if not starter_busy and r["pct"] >= st["starter_min_fraction"] * target:
            req["cap_pct"] = round(r["pct"], 2)
            req["funding_stage"] = "starter"
            placed, rej2 = place(req)
            if placed:
                save_entry(t, {"stage": "topup"})
                ev = {"date": today, "ticker": t, "event": "STARTER",
                      "detail": f"{req['cap_pct']:.2f}% now of a {target:.2f}% target; the rest waits as a top-up"}
                if not dry_run:
                    log_events([ev], port_dir)
                out["started"].append({"ticker": t, "starter_pct": req["cap_pct"], "target_pct": round(target, 2),
                                       "est_shares": placed[0].get("est_shares"), "est_price": placed[0].get("est_price")})
                ordered.add(t)
                starter_busy = True
                continue
            first = (rej2 or [first])[0]
        out["waiting"].append({"ticker": t, "reason": first.get("detail", "")[:200], "upside_pct": _upside(e)})
    return out


# ------------------------------------------------------------------ weekly swap brief
def swap_candidates(state: dict, mkt, cfg: dict, today: str) -> list[dict]:
    """CORE holdings, weakest first: lowest conviction, then least upside to the expected 12-month value (else the
    base fair value) at the latest close."""
    from portfolio import totals
    pv = totals(state)["total"]
    rows = []
    for t, h in state["holdings"].items():
        if h["type"] != "CORE":
            continue
        try:
            c = mkt.quote(t)["close"]
        except DataError:
            continue
        val, vpath = latest_valuation(t, today)
        fv = ((val or {}).get("fair_value") or {}).get("base")
        v, basis = value_and_basis(t, today, fv)
        d = ROOT / "research" / Ticker(t).slug
        evs = sorted(p for p in d.glob("20??-??-??-evaluation.md") if p.name[:10] <= today)
        fvu, evu = upside_parts(t, today, fv, c)
        rows.append({"ticker": t, "conviction": h.get("conviction"), "fv_upside_pct": fvu, "ev_upside_pct": evu,
                     "weight_pct": h["market_value_usd"] / pv * 100,
                     "close": c, "currency": h["currency"], "entry_date": h.get("entry_date"),
                     "entry_price": h.get("entry_price"),
                     "return_pct": (c / h["entry_price"] - 1) * 100 if h.get("entry_price") else None,
                     "fair_value_base": fv, "value": v, "value_basis": basis,
                     "upside_pct": (v / c - 1) * 100 if v else None,
                     "evaluation": str(evs[-1].relative_to(ROOT)) if evs else None, "valuation": vpath})
    return sorted(rows, key=lambda r: (int(r["conviction"] or 0), r["upside_pct"] if r["upside_pct"] is not None
                                       else float("inf")))


def swap_allowed(state: dict, mkt, cfg: dict, watch: dict, today: str, idea: dict, holding: str) -> bool:
    """Would the rules accept BUY idea replacing holding (after the pending orders)? 2026-10-25: the first swap
    review picked OTIS for Amadeus, which a Technology cap blocks: only a tech holding's sale frees that room."""
    from portfolio import Engine
    work = copy.deepcopy(state)
    eng = Engine(work, mkt, cfg, watch, today)
    eng.process([copy.deepcopy(o["request"]) for o in state.get("pending", [])])
    req = dict(copy.deepcopy(idea["request"]), replaces=holding, replacement_reason="trial")
    n = len(eng.rejections)
    eng.process([req])
    return len(eng.rejections) == n


def brief(state: dict, mkt, cfg: dict, today: str, watch: dict | None = None) -> tuple[str, dict] | tuple[None, None]:
    """Markdown brief + {"buy", "candidates"} for the weekly swap-reviewer, or (None, None) when nothing waits.
    The best waiting idea that some swap could actually bring in, against the weakest CORE holdings whose sale
    the rules would accept for it (with `watch`; without it, the weakest holdings unchecked)."""
    q = _rank([e for e in state.get("funding_queue") or [] if e.get("stage") != "topup"])
    if not q:
        return None, None
    n = settings(cfg)["swap_candidates"]
    best, cands = None, []
    for idea in q:
        pool = swap_candidates(state, mkt, cfg, today)
        pool = [c for c in pool if swap_eligible(c, idea, cfg, today)[0]]  # V2.3 guards
        if watch is not None:
            pool = [c for c in pool if swap_allowed(state, mkt, cfg, watch, today, idea, c["ticker"])]
        if pool:
            best, cands = idea, pool[:n]
            break
    if best is None:
        return None, None
    q = [best] + [e for e in q if e is not best]
    d = ROOT / "research" / Ticker(best["ticker"]).slug
    evs = sorted(p for p in d.glob("20??-??-??-evaluation.md") if p.name[:10] <= today)
    f = lambda x, n=1: "n/a" if x is None else f"{x:,.{n}f}"  # noqa: E731
    L = [f"# Funding-queue swap brief — {today}", "",
         "The best idea waiting for cash (conviction-4+ CORE BUY rejected only by the cash reserve) against the "
         "weakest CORE holdings. All figures are computed by scripts/funding_queue.py. Upside is to the expected 12-month "
         "value blend: half the base fair value, half the expected 12-month value (probability-weighted scenario targets of "
         "the latest evaluation); either alone when the other is missing.", "",
         "## Waiting idea", "",
         "| Ticker | Conviction | Decided | Decision price | Latest close | Expected 12m value | Base fair value | Upside | Evaluation |",
         "|---|---|---|---|---|---|---|---|---|",
         f"| {best['ticker']} | {best['request'].get('conviction')} | {best['added']} | {f(best['decision_price'], 2)} "
         f"{best['currency']} | {f(best.get('last_close') or best['decision_price'], 2)} | {f(expected_value(best['ticker'])[0], 2)} | {f(best.get('fair_value_base'), 2)} | "
         f"{f(_upside(best))}% | {str(evs[-1].relative_to(ROOT)) if evs else 'n/a'} |", "",
         f"Thesis: {best['request'].get('thesis', '')}", "",
         "## Weakest CORE holdings whose sale the rules would accept for this buy (lowest conviction, then least upside)", "",
         "| Ticker | Conviction | Weight | Entry | Return since entry | Latest close | Expected 12m value | Base fair value | Upside | Latest evaluation |",
         "|---|---|---|---|---|---|---|---|---|---|"]
    for c in cands:
        L.append(f"| {c['ticker']} | {c['conviction']} | {f(c['weight_pct'])}% | {c['entry_date']} at {f(c['entry_price'], 2)} | "
                 f"{f(c['return_pct'])}% | {f(c['close'], 2)} {c['currency']} | {f(c['value'] if c['value_basis'].startswith('expected') else None, 2)} | {f(c['fair_value_base'], 2)} | "
                 f"{f(c['upside_pct'])}% | {c['evaluation'] or 'n/a'} |")
    try:
        from risk import Correlator
        pairs = Correlator(mkt, cfg).with_holdings(best["ticker"], state)
    except Exception:
        pairs = []
    if pairs:
        flag = float(cfg.get("core", {}).get("corr_flag", 0.7))
        L += ["", f"Correlation of {best['ticker']} with current holdings (weekly returns; above {flag} = overlapping "
              "exposure, so selling that holding keeps the portfolio more diversified): "
              + ", ".join(f"{t} {r:.2f}" + (" (high)" if r > flag else "") for t, r in pairs[:5]) + "."]
    flags = []
    for t_, fv_, c_ in [(best["ticker"], best.get("fair_value_base"), best.get("last_close") or best["decision_price"])] + \
            [(c["ticker"], c["fair_value_base"], c["close"]) for c in cands]:
        g = disagreement(t_, today, fv_, c_)
        if g is not None and abs(g) >= 40:
            flags.append(f"{t_} ({g:+.0f}pp: base fair value {'far above' if g > 0 else 'far below'} the expected value)")
    if flags:
        L += ["", "Model and analyst disagree sharply (check which assumption drives the gap before relying on the "
              "blend): " + ", ".join(flags) + "."]
    others = [e["ticker"] for e in q[1:]]
    if others:
        L += ["", f"Also waiting (not in this week's comparison): {', '.join(others)}."]
    return "\n".join(L) + "\n", {"buy": best["ticker"], "candidates": [c["ticker"] for c in cands]}


def auto_swaps(state: dict, mkt, cfg: dict, watch: dict, today: str) -> list[dict]:
    """Owner request 2026-11-08: CORE holdings below the buy bar are swapped at once (no model call) for the best
    waiting conviction-4+ idea whose upside beats each of them by `auto_swap_min_gap_pp` and that the rules accept.
    Owner 2026-12-13: when one sale doesn't fund the idea's full size, the next-weakest qualifying holdings are sold
    too (weakest first, only as many as needed). The buy is capped at the money the sales free plus any room above
    the reserve, so a swap never spends the reserve. Returns the requests: the extra SELLs, then the BUY."""
    from portfolio import Engine, totals
    bar = int(cfg["core"]["min_buy_conviction"])
    gap = settings(cfg)["auto_swap_min_gap_pp"]
    q = _rank([e for e in state.get("funding_queue") or [] if e.get("stage") != "topup"])
    weak = [c for c in swap_candidates(state, mkt, cfg, today) if (c["conviction"] or 0) < bar]
    res_pct = current_reserve_pct(cfg, today)
    pending = [copy.deepcopy(o["request"]) for o in state.get("pending", [])]
    out, sold = [], set()
    for idea in q:
        u = _upside(idea)
        if u is None:
            continue
        work = copy.deepcopy(state)
        eng = Engine(work, mkt, cfg, watch, today)
        eng.process(copy.deepcopy(pending + out))  # after waiting orders and the swaps already chosen
        tt = totals(work)
        if not tt["total"]:
            continue
        spare = max(0.0, tt["cash"] / tt["total"] * 100 - res_pct)
        req = copy.deepcopy(idea["request"])
        target = eng.sizer.target(int(req["conviction"]), idea["ticker"], work)[0]
        picks, freed = [], 0.0
        for c in weak:
            if c["ticker"] in sold or c["ticker"] not in work["holdings"] or u - (c["upside_pct"] or 0) < gap:
                continue
            picks.append(c)
            freed += work["holdings"][c["ticker"]]["market_value_usd"] / tt["total"] * 100
            if freed + spare - 0.1 >= target:
                break
        if not picks:
            continue
        names = ", ".join(f"{c['ticker']} (conviction {c['conviction']}, {c['upside_pct'] or 0:+.0f}% to its "
                          f"{c['value_basis']})" for c in picks)
        why = (f"automatic downgrade swap: {names} below the buy bar {bar}; {idea['ticker']} is conviction "
               f"{req.get('conviction')} with {u:+.0f}% to its "
               f"{value_and_basis(idea['ticker'], None, idea.get('fair_value_base'))[1]}")
        sells = [{"ticker": c["ticker"], "action": "SELL", "position_type": "CORE", "conviction": c["conviction"],
                  "reason": f"funds {idea['ticker']}: {why}"} for c in picks[1:]]
        req.update(replaces=picks[0]["ticker"], replacement_reason=why, cap_pct=round(freed + spare - 0.1, 2),
                   reason=f"{req.get('reason', '')} [funding queue: decided {idea['added']}; {why}]".strip())
        n = len(eng.rejections)
        eng.process(copy.deepcopy(sells + [req]))
        if len(eng.rejections) == n:
            out += sells + [req]
            sold |= {c["ticker"] for c in picks}
    return out


def keep_as_topup(state: dict, tickers: set[str]) -> None:
    """A swapped-in idea stays queued as a top-up of the position the swap started (in place)."""
    for e in state.get("funding_queue") or []:
        if e["ticker"] in tickers:
            e["stage"] = "topup"


def current_reserve_pct(cfg: dict, today: str) -> float:
    from portfolio import current_reserve
    return float(current_reserve(cfg, today)["pct"])


def parse_swap(text: str, allowed: dict) -> dict | None:
    """The swap-reviewer's final ```json block -> a validated {"buy", "replaces", "replacement_reason"} or None
    (no swap). Raises ValueError on a malformed or out-of-brief answer."""
    if "```json" not in text:
        raise ValueError("no ```json block")
    d = json.loads(text.rsplit("```json", 1)[1].split("```", 1)[0])
    if d.get("swap") is not True:
        if d.get("swap") is not False:
            raise ValueError('"swap" must be true or false')
        return None
    if d.get("buy") != allowed["buy"]:
        raise ValueError(f"buy {d.get('buy')} is not the brief's waiting idea {allowed['buy']}")
    if d.get("replaces") not in allowed["candidates"]:
        raise ValueError(f"replaces {d.get('replaces')} is not one of the brief's candidates")
    if not str(d.get("replacement_reason") or "").strip():
        raise ValueError("replacement_reason missing")
    return {"buy": d["buy"], "replaces": d["replaces"], "replacement_reason": d["replacement_reason"].strip()}


def swap_request(state: dict, swap: dict) -> dict:
    e = next(x for x in state["funding_queue"] if x["ticker"] == swap["buy"])
    req = copy.deepcopy(e["request"])
    req.update(replaces=swap["replaces"], replacement_reason=swap["replacement_reason"])
    req["reason"] = f"{req.get('reason', '')} [funding queue: decided {e['added']}; weekly swap review]".strip()
    return req


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("cmd", choices=["list", "review", "add", "brief", "auto-swap", "sweep"])
    ap.add_argument("requests", nargs="?")
    ap.add_argument("--asof", default=dt.date.today().isoformat())
    ap.add_argument("--out")
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--weekly", action="store_true", help="the weekly run: also step up top-ups of held positions")
    a = ap.parse_args(argv)
    cfg = load_config()
    global FV_WEIGHT
    FV_WEIGHT = settings(cfg)["fair_value_weight"]
    from portfolio import Market, atomic_write, investable, load_state, mark, place_orders, price_provider
    from fetch_data import Fetcher
    sp = PORT / "state.json"
    state = load_state(sp, cfg)
    if a.cmd == "list":
        for e in _rank(state.get("funding_queue") or []):
            u = _upside(e)
            print(f"{e['ticker']}\tconviction {e['request'].get('conviction')}\tdecided {e['added']} at "
                  f"{e['decision_price']:g} {e['currency']}\texpires {e['expires']}\tupside "
                  + ("n/a" if u is None else f"{u:+.0f}%"))
        return 0
    mkt = Market(Fetcher(cfg, refresh=a.cmd == "review"), a.asof, cfg, price_provider(cfg))
    try:
        if a.cmd == "review":
            # --asof bounds the prices (bin/fill-pending passes tomorrow to include today's close); orders and
            # the queue's dates use the real date
            today = min(a.asof, dt.date.today().isoformat())
            out = review(sp, mkt, cfg, investable(), today, now=dt.datetime.now(dt.timezone.utc), dry_run=a.dry_run,
                         weekly=a.weekly)
            if not a.dry_run:
                out["cash_telemetry"] = log_telemetry(sp, mkt, cfg, investable(), today)
            print(json.dumps(out, indent=1))
        elif a.cmd == "sweep":
            today = min(a.asof, dt.date.today().isoformat())
            sp2, pd = sp, PORT
            if a.dry_run:  # sweep a scratch copy, so each step sees the orders before it
                import shutil
                import tempfile
                pd = Path(tempfile.mkdtemp())
                sp2 = pd / "state.json"
                shutil.copy(sp, sp2)
            print(json.dumps(sweep(sp2, mkt, cfg, investable(), today, now=dt.datetime.now(dt.timezone.utc),
                                   port_dir=pd), indent=1))
        elif a.cmd == "add":  # backfill: validate now; queued only if the cash reserve is the sole obstacle
            reqs = json.loads(Path(a.requests).read_text())
            trial = place_orders(reqs, sp, mkt, cfg, investable(), a.asof, dry_run=True)
            mark(state, mkt)
            if enqueue(state, trial["rejected"], reqs, mkt.quote, cfg, a.asof):
                atomic_write(sp, json.dumps(state, indent=1, sort_keys=True))
            print(json.dumps({"placeable_now": [p["ticker"] for p in trial["placed"]],
                              "queue": [e["ticker"] for e in state.get("funding_queue", [])],
                              "rejected": trial["rejected"]}, indent=1, default=str))
        elif a.cmd == "auto-swap":
            today = min(a.asof, dt.date.today().isoformat())
            mark(state, mkt)
            reqs = auto_swaps(state, mkt, cfg, investable(), today)
            if not reqs:
                print(json.dumps({"auto_swaps": []}))
                return 0
            out = Path(a.out or ROOT / "runs" / today / "requests-auto-swap.json")
            out.parent.mkdir(parents=True, exist_ok=True)
            out.write_text(json.dumps(reqs, indent=1))
            import subprocess
            p = subprocess.run([sys.executable, str(ROOT / "scripts" / "portfolio.py"), "submit", str(out), "--asof",
                                today, "--at-market", "--save", str(out.with_name("submit-auto-swap.json"))]
                               + (["--dry-run"] if a.dry_run else []), capture_output=True, text=True)
            print(p.stdout[-3000:], p.stderr[-1500:])
            if not a.dry_run and p.returncode == 0:
                # the swap may be capped below the idea's full size: the rest waits as a top-up, exactly like a
                # starter position (review() completes it at once if it is already within min_step_pct)
                st2 = load_state(sp, cfg)
                keep_as_topup(st2, {r["ticker"] for r in reqs if r["action"] == "BUY"})
                atomic_write(sp, json.dumps(st2, indent=1, sort_keys=True))
            return p.returncode
        elif a.cmd == "brief":
            mark(state, mkt)
            md, allowed = brief(state, mkt, cfg, a.asof, investable())
            if md is None:
                print("nothing waiting")
                return 0
            Path(a.out).parent.mkdir(parents=True, exist_ok=True)
            Path(a.out).write_text(md)
            Path(a.out).with_suffix(".json").write_text(json.dumps(allowed))
            print(f"OK {a.out}")
    except DataError as e:
        print(f"ERROR: {e}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
