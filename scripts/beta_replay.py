"""Beta-mode replay (owner 2026-12-17: "we never find any high beta stocks conviction 4"). One-off, no model calls.

Re-scores every scorecard-era CORE evaluation (from 2026-11-08) with the mechanical fair value rebuilt from the
day's cached stockanalysis.com pages under `beta_mode = "capm"` and `"market"`, keeping the evaluator's judgement
fields and 12-month scenarios as written (they were written against the old fair value: a known limit). Reports the
4+ count by beta to SPY (weekly, 1y, Yahoo; stockanalysis.com's beta where Yahoo has none), and the holdings and
queued ideas whose conviction changes.

Gate (pre-registered 2026-12-17, before the run): switch to "market" only if new names' 4+ share stays within the
calibration band ([calibration].band_lo-band_hi %) and the 4+ rate of beta > 1.1 names rises; if the share passes the
band, test the 4 threshold one point higher in the same run.

Usage: python scripts/beta_replay.py [--since 2026-11-08] -> reports/replay/beta-<today>.md/.json
"""
from __future__ import annotations

import argparse
import contextlib
import copy
import datetime as dt
import io
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import ROOT, DataError, load_config  # noqa: E402

BUCKETS = [(-9, 0.5, "<0.5"), (0.5, 0.8, "0.5-0.8"), (0.8, 1.1, "0.8-1.1"), (1.1, 1.5, "1.1-1.5"), (1.5, 9, ">1.5")]
HELD = ("HOLD", "ADD", "TRIM")


def bucket(b: float | None) -> str:
    return "n/a" if b is None else next(n for lo, hi, n in BUCKETS if lo < b <= hi)


def spy_betas(tickers: list[str]) -> dict[str, float]:
    """1y weekly beta vs SPY from Yahoo (local-currency returns, like reports/risk)."""
    import warnings
    import yfinance as yf
    from prices import yahoo_symbol
    warnings.filterwarnings("ignore")
    sym = {t: s for t in tickers for s in [yahoo_symbol(t)] if s}
    with contextlib.redirect_stderr(io.StringIO()):
        px = yf.download(sorted(set(sym.values())) + ["SPY"], period="1y", interval="1wk", auto_adjust=True,
                         progress=False)["Close"]
    r = px.pct_change(fill_method=None)
    out = {}
    for t, s in sym.items():
        if s in r:
            x = r[[s, "SPY"]].dropna()
            if len(x) >= 30:
                out[t] = float(x[s].cov(x["SPY"]) / x["SPY"].var())
    return out


def rescore(ev: Path, cfg: dict, fetcher_for) -> dict | None:
    import scorecard as S
    import valuation as V
    from check_docs import decision_block
    d, err = decision_block(ev.read_text())
    if err or not d or d.get("position_type") != "CORE" or d.get("decision") == "SELL":
        return None
    trends, val = S.inputs_for(ev)
    if not trends or not val or not val.get("price"):
        return None
    day = ev.name[:10]
    try:
        f = fetcher_for(day)
        sec = {k: f.section(d.get("ticker") or ev.parent.name, k)
               for k in ("overview", "income", "balance", "cashflow", "ratios", "statistics")}
    except (DataError, KeyError, OSError):
        return None
    rf = val.get("risk_free")
    inp = V.inputs_from_sections(sec, val["price"], rf * 100 if rf is not None else 4.0, val.get("fx_fin_to_quote"))
    off = S.calibration_offset()
    out = {"ticker": d.get("ticker") or ev.parent.name, "date": day, "decision": d.get("decision"),
           "file": str(ev.relative_to(ROOT)), "sa_beta": inp.get("beta")}
    for mode in ("capm", "market"):
        c = copy.deepcopy(cfg)
        c["valuation"]["beta_mode"] = mode
        fv = V.fair_value(inp, sec["overview"]["data"].get("industry"), c["valuation"], None)
        mech = {"price": fv.get("price"), "fair_value": fv.get("fair_value"), "methods": fv.get("methods"),
                "reliability": fv.get("reliability") or V.reliability(fv)}
        r = S.score(d, trends, mech, cfg, off)
        out[mode] = {"conviction": r["conviction"], "total": r["total"], "valuation_pts": r["parts"]["valuation"],
                     "upside_pct": r["upside_pct"], "fv_base": (fv.get("fair_value") or {}).get("base"),
                     "gated": r["gated"]}
        if mode == "market":  # the same evaluation with the 4 threshold one point higher
            c2 = copy.deepcopy(cfg)
            c2["scorecard"]["thresholds"]["4"] = c2["scorecard"]["thresholds"]["4"] + 1
            out["market_plus1"] = {"conviction": S.score(d, trends, mech, c2, off)["conviction"]}
    return out


def summarise(rows: list[dict], cfg: dict) -> dict:
    new = [r for r in rows if r["decision"] not in HELD]
    cal = cfg.get("calibration", {})
    lo, hi = float(cal.get("band_lo", 2)), float(cal.get("band_hi", 10))
    share = {m: 100 * sum(r[m]["conviction"] >= 4 for r in new) / len(new) if new else 0.0
             for m in ("capm", "market", "market_plus1")}
    by = {}
    for r in new:
        b = by.setdefault(bucket(r.get("beta")), {"n": 0, "capm": 0, "market": 0, "market_plus1": 0})
        b["n"] += 1
        for m in ("capm", "market", "market_plus1"):
            b[m] += r[m]["conviction"] >= 4
    hb = [r for r in new if (r.get("beta") or 0) > 1.1]
    rate = {m: 100 * sum(r[m]["conviction"] >= 4 for r in hb) / len(hb) if hb else 0.0 for m in ("capm", "market")}
    in_band = lo <= share["market"] <= hi
    verdict = ("switch to market" if in_band and rate["market"] > rate["capm"]
               else "switch to market with the 4 threshold +1" if share["market"] > hi and lo <= share["market_plus1"] <= hi
               and rate["market"] > rate["capm"] else "do not switch")
    return {"n_new": len(new), "share_4plus": share, "band": [lo, hi], "by_beta": by, "high_beta_rate": rate,
            "verdict": verdict}


def report_md(res: dict, changed: list[dict]) -> str:
    s = res["summary"]
    f = lambda x: f"{x:.1f}%"  # noqa: E731
    lines = [f"# Beta-mode replay — {res['asof']}", "",
             "Scorecard-era CORE evaluations re-scored with the mechanical fair value rebuilt from the day's cached pages "
             "under `beta_mode` capm (old) and market (new); evaluator judgements and 12-month scenarios unchanged.", "",
             f"New-name evaluations: {s['n_new']}. 4+ share: capm {f(s['share_4plus']['capm'])}, market "
             f"{f(s['share_4plus']['market'])}, market with the 4 threshold +1 {f(s['share_4plus']['market_plus1'])} "
             f"(band {s['band'][0]:g}-{s['band'][1]:g}%). Beta > 1.1 names' 4+ rate: capm {f(s['high_beta_rate']['capm'])}, "
             f"market {f(s['high_beta_rate']['market'])}.", "", f"**Gate verdict: {s['verdict']}.**", "",
             "| Beta to SPY | New names | 4+ capm | 4+ market | 4+ market, threshold +1 |", "|---|---|---|---|---|"]
    for _, _, n in BUCKETS + [(0, 0, "n/a")]:
        b = s["by_beta"].get(n)
        if b:
            lines.append(f"| {n} | {b['n']} | {b['capm']} | {b['market']} | {b['market_plus1']} |")
    lines += ["", "## Convictions that change (latest evaluation per name: holdings, queued ideas, any other)", ""]
    def up(r, m):
        u = r[m]["upside_pct"]
        return "n/a" if u is None else f"{u:+.0f}%"

    def row(r):
        b = "n/a" if r.get("beta") is None else f"{r['beta']:.2f}"
        return (f"| {r['ticker']} | {r['status']} | {b} | {r['date']} | {r['capm']['conviction']} | "
                f"{r['market']['conviction']} | {up(r, 'capm')} → {up(r, 'market')} |")
    lines += (["| Ticker | Status | Beta | Eval | capm | market | Upside capm → market |", "|---|---|---|---|---|---|---|"]
              + [row(r) for r in changed]) if changed else ["None."]
    lines += ["", f"Skipped (no cached pages or inputs for the day): {res['skipped']}."]
    return "\n".join(lines) + "\n"


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--since", default="2026-11-08")
    a = ap.parse_args(argv)
    from fetch_data import CACHE_DIR, Fetcher
    cfg = load_config()
    fetchers: dict = {}

    def fetcher_for(day):
        if not (CACHE_DIR / day).exists():
            raise DataError(str(CACHE_DIR / day), "cache", "no cached pages for the day")
        return fetchers.setdefault(day, Fetcher(cfg, today=day))

    evs = sorted(p for p in ROOT.glob("research/*/20??-??-??-evaluation.md") if p.name[:10] >= a.since)
    rows, skipped = [], 0
    for ev in evs:
        try:
            r = rescore(ev, cfg, fetcher_for)
        except Exception as e:  # noqa: BLE001  one odd file must not stop a one-off replay; counted below
            print(f"skip {ev}: {type(e).__name__}: {e}", file=sys.stderr)
            r = None
        if r is None:
            skipped += 1
            continue
        rows.append(r)
    betas = spy_betas(sorted({r["ticker"] for r in rows}))
    for r in rows:
        r["beta"] = betas.get(r["ticker"], r.get("sa_beta"))
    state = json.loads((ROOT / "portfolio" / "state.json").read_text())
    queued = {e["ticker"] for e in state.get("funding_queue") or []}
    latest = {}
    for r in rows:
        latest[r["ticker"]] = r
    changed = [dict(r, status="holding" if t in state["holdings"] else "queued" if t in queued else "other")
               for t, r in sorted(latest.items()) if r["capm"]["conviction"] != r["market"]["conviction"]]
    changed.sort(key=lambda r: ("holding", "queued", "other").index(r["status"]))
    asof = dt.date.today().isoformat()
    res = {"asof": asof, "since": a.since, "skipped": skipped, "rows": rows, "summary": summarise(rows, cfg)}
    out = ROOT / "reports" / "replay" / f"beta-{asof}"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.with_suffix(".json").write_text(json.dumps(res, indent=1, default=str))
    out.with_suffix(".md").write_text(report_md(res, changed))
    print(json.dumps({"out": str(out.with_suffix(".md").relative_to(ROOT)), **{k: v for k, v in res["summary"].items()
                                                                               if k != "by_beta"}}))
    return 0


if __name__ == "__main__":
    sys.exit(main())
