"""Decision log and hit rates. No model calls.

    python scripts/decision_log.py record <evaluation.md> [...] [--asof D]   append decisions
    python scripts/decision_log.py update [--asof D]                        fill matured outcomes
    python scripts/decision_log.py table                                    print the hit-rate table

Every evaluator decision is one row in portfolio/decisions.csv. Outcomes are the stock's USD return
minus SPY's return from the decision price to the close on/before 1, 3, 6 and 12 months later (closes
from stockanalysis.com). The decision price is the research's previous close, EXCEPT a decision made while
the stock's market is open (owner rule 2026-10-09): then the stock AND SPY are recorded at their live prices
at that moment (Yahoo 1-minute bars, the portfolio price source), noted in the row.

    python scripts/decision_log.py reprice --asof D    re-price D's rows decided during market hours (one-off fix) A decision is a HIT when it was right about direction vs SPY:
BUY/ADD/HOLD -> beat SPY; AVOID/SELL/TRIM -> lagged SPY.
"""
from __future__ import annotations

import argparse
import csv
import datetime as dt
import json
import math
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import ROOT, DataError, load_config  # noqa: E402
from fetch_data import Fetcher  # noqa: E402

LOG = ROOT / "portfolio" / "decisions.csv"
HORIZONS = (1, 3, 6, 12)
COLS = (["date", "ticker", "type", "decision", "conviction", "price", "currency", "price_date", "price_usd",
         "spy_close", "evaluation", "note", "fair_value_base"]
        + [f"{k}_{h}m" for h in HORIZONS for k in ("ret", "spy", "excess", "hit")]
        + ["since_date", "since_ret", "since_spy", "since_excess"])
POSITIVE = {"BUY", "ADD", "HOLD"}


def add_months(iso: str, m: int) -> str:
    d = dt.date.fromisoformat(iso)
    y, mo = divmod(d.month - 1 + m, 12)
    for day in (d.day, 30, 29, 28):
        try:
            return dt.date(d.year + y, mo + 1, day).isoformat()
        except ValueError:
            continue
    raise ValueError(iso)


def read(path: Path = LOG) -> list[dict]:
    if not path.exists():
        return []
    with path.open() as fh:
        return list(csv.DictReader(fh))


def write(rows: list[dict], path: Path = LOG):
    tmp = path.with_suffix(".tmp")
    with tmp.open("w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=COLS)
        w.writeheader()
        for r in rows:
            w.writerow({k: r.get(k, "") for k in COLS})
    tmp.replace(path)


def decision_from_eval(md: str) -> dict:
    m = re.search(r"```json\s*(\{.*?\})\s*```\s*$", md.strip(), re.S)
    if not m:
        raise ValueError("no Decision json block at the end of the evaluation")
    return json.loads(m.group(1))


def record(eval_paths: list[str], mkt, asof: str, rows: list[dict], live=None) -> list[dict]:
    """Append one row per evaluation (idempotent per evaluation path). `live(ticker)` -> a fresh live quote
    while that market is open, else None."""
    seen = {r["evaluation"] for r in rows}
    spy = mkt.cfg["portfolio"]["benchmark"]
    for p in eval_paths:
        rel = str(Path(p).resolve().relative_to(ROOT)) if Path(p).is_absolute() else p
        d = decision_from_eval(Path(p if Path(p).is_absolute() else ROOT / p).read_text())
        if rel in seen:
            old = next(r for r in rows if r["evaluation"] == rel)
            if (old["decision"], str(old["conviction"])) == (d["decision"], str(d["conviction"])) or old.get("ret_1m"):
                continue  # unchanged (or already scored): idempotent
            rows.remove(old)  # the same evaluation file was redone the same day (2026-11-09): the new verdict replaces it
        q = mkt.quote(d["ticker"], d["price_date"])
        s = mkt.quote(spy, d["price_date"])
        price, price_date, live_note = d["price_at_decision"], d["price_date"], ""
        lq = live(d["ticker"]) if live else None
        ls = live(spy) if lq else None
        if lq and ls:
            q, s, price, price_date = lq, ls, lq["close"], lq["date"]
            live_note = live_price_note(lq, ls, d)
        m = int(mkt.cfg["core"].get("min_buy_conviction", 1))
        note = ""
        if d["decision"] in ("BUY", "ADD") and int(d["conviction"]) < m:  # owner rule: never bought
            note = (f"relabelled {d['decision']}->AVOID: conviction {d['conviction']} is below the minimum {m} "
                    "to buy (owner rule); the trade was not made")
            d["decision"] = "AVOID"
        fvp = Path(p if Path(p).is_absolute() else ROOT / p)
        fvp = fvp.with_name(fvp.name.replace("-evaluation.md", "-valuation.json"))
        fv_base = ""
        if fvp.name.endswith("-valuation.json") and fvp.exists():  # inform-only fair value (scripts/valuation.py), kept so its accuracy can be measured later
            base = (json.loads(fvp.read_text()).get("fair_value") or {}).get("base")
            fv_base = "" if base is None else round(base, 4)
        try:  # entry price for conviction-3+ names (owner rule 2026-10-09)
            import entry_watch
            entry_watch.record_decision(dict(d, ticker=d["ticker"]), Path(p if Path(p).is_absolute() else ROOT / p),
                                        asof, mkt.cfg, q["currency"])
        except Exception as e:  # noqa: BLE001  never blocks the decision log
            note = (note + "; " if note else "") + f"entry watch not updated: {str(e)[:80]}"
        if live_note:
            note = (note + "; " if note else "") + live_note
        rows.append({"note": note, "fair_value_base": fv_base, "date": asof, "ticker": d["ticker"], "type": d["position_type"], "decision": d["decision"],
                     "conviction": d["conviction"], "price": price, "currency": q["currency"],
                     "price_date": price_date, "price_usd": round(q["price_usd"], 6),
                     "spy_close": s["close"], "evaluation": rel})
    return rows


def live_price_note(q: dict, s: dict, d: dict) -> str:
    return (f"price: live {q['close']:g} {q['currency']} at {str(q.get('time', ''))[11:16]} exchange time, SPY live "
            f"{s['close']:g} (decided during market hours; the research used the {d['price_date']} close "
            f"{d['price_at_decision']:g})")


def reprice(rows: list[dict], asof: str, mkt, decided_at, bar_at) -> list[str]:
    """One-off fix: rows dated `asof` (not already live) whose decision time `decided_at(row)` fell inside the
    stock's market hours are re-priced from the 1-minute bars `bar_at(ticker, when)` for the stock and SPY."""
    from portfolio import market_open_now
    spy, out = mkt.cfg["portfolio"]["benchmark"], []
    for r in rows:
        if r["date"] != asof or "price: live" in (r.get("note") or "") or r.get("ret_1m") not in ("", None):
            continue
        when = decided_at(r)
        if not when or not market_open_now(r["ticker"], mkt.cfg, when) or not market_open_now(spy, mkt.cfg, when):
            continue
        try:
            b, sb = bar_at(r["ticker"], when), bar_at(spy, when)
        except DataError as e:
            out.append(f"{r['ticker']}: not re-priced ({str(e)[:80]})")
            continue
        q = mkt.price(r["ticker"], round(b["price"], 4), b["date"], b["currency"], b["url"])
        if b["currency"] != r["currency"]:
            out.append(f"{r['ticker']}: not re-priced (currency {b['currency']} vs {r['currency']})")
            continue
        old = {"price_date": r["price_date"], "price_at_decision": float(r["price"])}
        r.update(price=q["close"], price_date=b["date"], price_usd=round(q["price_usd"], 6),
                 spy_close=round(sb["price"], 4))
        r["note"] = ((r["note"] + "; ") if r.get("note") else "") + live_price_note(
            dict(q, time=b["time"]), {"close": round(sb["price"], 4)}, old) + " [re-priced afterwards]"
        out.append(f"{r['ticker']}: {old['price_at_decision']:g} -> {q['close']:g} at {b['time'][11:16]}")
    return out


def update(rows: list[dict], mkt, asof: str) -> list[str]:
    """Fill outcomes whose horizon has passed. Returns notes for horizons that can no longer be priced."""
    notes = []
    spy = mkt.cfg["portfolio"]["benchmark"]
    for r in rows:
        for h in HORIZONS:
            if r.get(f"ret_{h}m") not in ("", None):
                continue
            end = add_months(r["price_date"], h)
            if end >= asof:
                continue
            try:
                q, s = mkt.quote(r["ticker"], end), mkt.quote(spy, end)
            except DataError as e:  # horizon older than the site's 6-month history page
                r[f"ret_{h}m"] = "n/a"
                notes.append(f"{r['ticker']} {r['price_date']} {h}m: [data unavailable] ({e.field})")
                continue
            factor = split_factor(mkt, r["ticker"], r["price_date"], end)
            ret = q["price_usd"] * factor / float(r["price_usd"]) - 1
            sr = s["close"] / float(r["spy_close"]) - 1
            ex = ret - sr
            hit = ex > 0 if r["decision"] in POSITIVE else ex < 0
            r.update({f"ret_{h}m": round(ret * 100, 2), f"spy_{h}m": round(sr * 100, 2),
                      f"excess_{h}m": round(ex * 100, 2), f"hit_{h}m": int(hit)})
    return notes


def since_one(r: dict, mkt, asof: str) -> None:
    """The stock's and SPY's USD return from the row's price to the latest close on/before `asof` (split-adjusted)."""
    q, s = mkt.quote(r["ticker"], asof), mkt.quote(mkt.cfg["portfolio"]["benchmark"], asof)
    ret = q["price_usd"] * split_factor(mkt, r["ticker"], r["price_date"], q["date"]) / float(r["price_usd"]) - 1
    sr = s["close"] / float(r["spy_close"]) - 1
    r.update(since_date=q["date"], since_ret=round(ret * 100, 2), since_spy=round(sr * 100, 2),
             since_excess=round((ret - sr) * 100, 2))


def since(rows: list[dict], mkt, asof: str) -> list[str]:
    """Owner request 2026-11-18: return since the decision vs SPY, refreshed nightly for buys, holds, trims and
    conviction-3 avoids (the near-misses); avoids below 3 are left out."""
    notes = []
    for r in rows:
        if r["decision"] == "AVOID" and str(r.get("conviction")) != "3":
            continue
        try:
            since_one(r, mkt, asof)
        except (DataError, ValueError) as e:
            notes.append(f"{r['ticker']} {r['date']} since: [data unavailable] ({getattr(e, 'field', e)})")
    return notes


def split_factor(mkt, ticker: str, after: str, through: str) -> float:
    """New shares per old share from splits dated after `after` up to `through` (Yahoo history's split
    column), so a split between the decision and the horizon never reads as a fall (2026-10-16)."""
    if not hasattr(mkt, "history"):
        return 1.0
    h = mkt.history(ticker)
    return math.prod(x["split"] for x in h.get("all_rows", h["rows"]) if x.get("split") and after < x["date"] <= through)


def hit_table(rows: list[dict]) -> str:
    groups = [("All decisions", lambda r: True), ("CORE", lambda r: r["type"] == "CORE"),
              ("TACTICAL", lambda r: r["type"] == "TACTICAL")]
    groups += [(f"Conviction {c}", (lambda c: lambda r: str(r["conviction"]) == str(c))(c)) for c in range(1, 6)]
    head = "| Group | Decisions | " + " | ".join(f"{h}m hit rate" for h in HORIZONS) + " |"
    lines = [head, "|---|---|" + "---|" * len(HORIZONS)]
    for name, fn in groups:
        g = [r for r in rows if fn(r)]
        cells = []
        for h in HORIZONS:
            done = [r for r in g if r.get(f"hit_{h}m") not in ("", None)]
            hits = sum(int(r[f"hit_{h}m"]) for r in done)
            cells.append(f"{hits}/{len(done)} ({hits / len(done) * 100:.0f}%)" if done else "–")
        lines.append(f"| {name} | {len(g)} | " + " | ".join(cells) + " |")
    return "\n".join(lines)


def main(argv=None) -> int:
    """One command at a time: each reads the whole CSV and writes it back, so two at once lose a row (HOMB, recorded
    alongside SSB by the 3-way research loop on 2026-12-11). The lock makes the second wait."""
    import fcntl
    with open(LOG.parent / ".decisions.lock", "w") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        return _main(argv)


def _main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("cmd", choices=["record", "update", "table", "reprice"])
    ap.add_argument("evaluations", nargs="*")
    ap.add_argument("--asof", default=dt.date.today().isoformat())
    a = ap.parse_args(argv)
    rows = read()
    if a.cmd == "table":
        print(hit_table(rows))
        return 0
    from portfolio import Market, price_provider
    cfg = load_config()
    mkt = Market(Fetcher(cfg), a.asof, cfg, price_provider(cfg))
    try:
        if a.cmd == "record":
            n0 = len(rows)
            from portfolio import live_fresh, market_open_now
            now = dt.datetime.now(dt.timezone.utc)

            def live(t):  # a fresh live price only while that market is open
                if not market_open_now(t, cfg, now):
                    return None
                lq = mkt.live_quote(t)
                return lq if live_fresh(lq, t, cfg, now) else None
            record(a.evaluations, mkt, a.asof, rows, live=live)
            write(rows)
            print(f"recorded {len(rows) - n0} decision(s); {len(rows)} total")
        elif a.cmd == "reprice":
            from prices import price_at

            def decided_at(r):  # the evaluation file's last write = when the decision was made
                f = ROOT / r["evaluation"]
                return dt.datetime.fromtimestamp(f.stat().st_mtime, dt.timezone.utc) if f.exists() else None
            print(json.dumps(reprice(rows, a.asof, mkt, decided_at, price_at), indent=1))
            write(rows)
        else:
            notes = update(rows, mkt, a.asof) + since(rows, mkt, a.asof)
            write(rows)
            print(json.dumps({"rows": len(rows), "notes": notes}))
    except (DataError, ValueError) as e:
        print(f"ERROR: {e}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
