"""Weekly screen: rank the universe and pick this week's new initiations. No model calls.

For every screenable stock in universe/universe.csv (minus holdings and names researched in the
last `exclude_researched_days`), read its stockanalysis.com statistics page and score three pillars
by percentile rank within the screened set (config [screen]):
    quality, valuation, momentum (12-month change and price vs the 200-day average, from the page itself)
Core score = [screen].core_weights (quality 45% / value 45% / momentum-trend 10% since 2026-12-07;
40/30/30 from 2026-11-15 filled the picks with names priced far above fair value). Stage 2: the top `deep_dive_top` core candidates also get
their ratios page (5-year history) read, adding a history pillar (valuation vs own 5y range,
ROIC/ROCE trend, worst-year ROIC); value becomes mean(valuation, history) in the same weights, scaled down by
peak_profit_x / ratio when today's ROIC (ROE) is more than [screen].peak_profit_x times its 5-year median.
Tactical (owner rule 2026-10-08, scripts/setups.py): two setups. Stage 1 from the statistics page:
post-earnings-drift candidates (results just reported, above the 50-day average) and pullback candidates
(uptrend intact, back near the 50-day average, RSI cooled, no earnings for a month). Stage 2 reads the
daily history of the top `tactical_check_top` of each to confirm the earnings reaction and size a
volatility stop (ATR). Picks alternate between the two setups.

Liquidity gate (design by Claude 2026-10-16): before ranking, a stock needs average daily dollar volume
(20-day average volume x price, in USD) >= `min_addv_usd` and a free float >= `min_float_pct` of shares
outstanding; names that fail are excluded (listed in the report), so the percentiles rank tradable names only.
A missing volume fails; a missing float figure is not counted against the stock, and the float test is
only a backstop for thinner names (ADDV below `float_check_below_addv_usd`): a closely held giant that
trades heavily (Saudi Aramco, Berkshire's share-class quirk) is tradable.

A page that fails to load or parse is EXCLUDED and listed in the report (never guessed). Pages are
cached per day, so an interrupted run resumes where it stopped.

Usage:
    python scripts/screen.py [--asof YYYY-MM-DD] [--limit N] [--index SP500|FTSE100|ALLWORLD]
Writes reports/screen/<date>.md (ranked tables with source URLs) and reports/screen/<date>.json (picks).
With --index (an ad-hoc screen of one index, percentiles within that index) the files are
<date>-<index>.md/.json, so the weekly run's pick list is never replaced.
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import statistics as st
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import ROOT, DataError, Ticker, load_config, page_url, read_watchlist  # noqa: E402
from fetch_data import Fetcher, page_nodes, parse_info, parse_statistics  # noqa: E402
import setups  # noqa: E402
from universe import read_universe  # noqa: E402

OUT = ROOT / "reports" / "screen"


def stock_metrics(stats: dict, info: dict) -> dict:
    """Flatten the statistics page into the numbers the screen uses (percent fields in percent)."""
    v = {k: (d or {}).get("value") for k, d in stats.items()}
    price = info["quote"].get("last") or info["quote"].get("prev_close")
    for k, ma in (("price_vs_sma200", "sma200"), ("price_vs_sma50", "sma50")):
        v[k] = (price / v[ma] - 1) * 100 if price and v.get(ma) else None
    ed = (stats.get("earningsdate") or {}).get("text")
    try:
        v["earnings_date"] = dt.datetime.strptime(ed, "%b %d, %Y").date().isoformat() if ed else None
    except ValueError:
        v["earnings_date"] = None
    v["price"] = price
    return v


def liquidity(v: dict, mcap_usd: float | None) -> dict:
    """ADDV in USD = turnover (20-day average volume / shares outstanding) x USD market cap from the
    universe file, so no FX or quote-unit (pence) conversion is needed; float % of shares outstanding."""
    av, so, fl = v.get("averageVolume"), v.get("sharesout"), v.get("float")
    addv = av / so * mcap_usd if av and so and mcap_usd else None
    return {"addv_usd": addv, "float_pct": fl / so * 100 if fl and fl > 0 and so else None}  # 0 = a data gap


def liquidity_fail(liq: dict, sc: dict) -> str | None:
    if liq["addv_usd"] is None:
        return "ADDV unavailable (volume, shares or USD market cap missing)"
    if liq["addv_usd"] < sc["min_addv_usd"]:
        return f"ADDV ${liq['addv_usd'] / 1e6:.1f}M < ${sc['min_addv_usd'] / 1e6:g}M"
    if (liq["float_pct"] is not None and liq["float_pct"] < sc["min_float_pct"]
            and liq["addv_usd"] < sc.get("float_check_below_addv_usd", float("inf"))):
        return f"free float {liq['float_pct']:.0f}% < {sc['min_float_pct']:g}%"
    return None


def percentile_ranks(values: dict[str, float | None], higher_better: bool) -> dict[str, float]:
    """Percentile (0-100) of each non-missing value; ties share the average rank."""
    xs = sorted((x, t) for t, x in values.items() if x is not None)
    n = len(xs)
    out: dict[str, float] = {}
    i = 0
    while i < n:
        j = i
        while j + 1 < n and xs[j + 1][0] == xs[i][0]:
            j += 1
        pct = ((i + j) / 2) / (n - 1) * 100 if n > 1 else 50.0
        for k in range(i, j + 1):
            out[xs[k][1]] = pct if higher_better else 100 - pct
        i = j + 1
    return out


def pillar_scores(metrics: dict[str, dict], spec: list[str], min_metrics: int) -> dict[str, float | None]:
    ranks = []
    for m in spec:
        key, hb = (m[1:], False) if m.startswith("-") else (m, True)
        vals = {t: d.get(key) for t, d in metrics.items()}
        if not hb:  # a negative multiple/leverage is not "cheap"/"low"; treat as missing
            vals = {t: (x if x is not None and x > 0 else None) for t, x in vals.items()}
        ranks.append(percentile_ranks(vals, hb))
    out = {}
    for t in metrics:
        got = [r[t] for r in ranks if t in r]
        out[t] = st.mean(got) if len(got) >= min_metrics else None
    return out


def core_mix(cfg: dict, quality, valuation, momentum) -> float | None:
    """Core composite (owner request 2026-11-15, "good businesses that are working"): [screen].core_weights
    (45% quality / 45% value / 10% momentum-trend) over percentile ranks. Quality and value are required, as
    before; a missing momentum figure drops out and the other weights renormalise."""
    if quality is None or valuation is None:
        return None
    w = cfg["screen"]["core_weights"]
    got = [(quality, w["quality"]), (valuation, w["valuation"])] + ([(momentum, w["momentum"])] if momentum is not None else [])
    return sum(x * k for x, k in got) / sum(k for _, k in got)


def score(metrics: dict[str, dict], cfg: dict, asof: str) -> list[dict]:
    sc = cfg["screen"]
    q = pillar_scores(metrics, sc["quality"], sc["min_metrics_per_pillar"])
    v = pillar_scores(metrics, sc["valuation"], sc["min_metrics_per_pillar"])
    m = pillar_scores(metrics, sc["momentum"], sc["min_metrics_per_pillar"])
    trend = pillar_scores(metrics, ["ch1y", "price_vs_sma200"], 2)  # pullbacks: rank by the strength of the uptrend
    tc = cfg["tactical"]
    rows = []
    for t, d in metrics.items():
        rows.append({"ticker": t, "quality": q[t], "valuation": v[t], "momentum": m[t],
                     "core": core_mix(cfg, q[t], v[t], m[t]),
                     "pullback_cand": trend[t] if trend[t] is not None and setups.pullback_candidate(d, tc, asof) else None,
                     "drift_cand": d.get("price_vs_sma50") if setups.drift_candidate(d, tc, asof) else None,
                     "tactical": None, "setup": None, "setup_detail": None, "setup_skipped": None,
                     "sma50": d.get("sma50"), "sma200": d.get("sma200"),
                     "earnings_date": d.get("earnings_date")})
    return rows


def tactical_check(rows: list[dict], fetcher, cfg: dict, asof: str) -> list[dict]:
    """Stage 2 for tactical: daily history for the top `tactical_check_top` candidates of each setup.
    Drift needs a confirmed earnings reaction; both need an ATR stop. Sets `tactical` (drift: the reaction
    size in %; pullback: the uptrend score), `setup` and `setup_detail`. Returns failed pages."""
    tc, n = cfg["tactical"], cfg["screen"].get("tactical_check_top", 0)
    drift = sorted((r for r in rows if r["drift_cand"] is not None), key=lambda r: -r["drift_cand"])[:n]
    pull = sorted((r for r in rows if r["pullback_cand"] is not None), key=lambda r: -r["pullback_cand"])[:n]
    failed, hist, spy = [], {}, None
    if pull:
        try:  # benchmark for the pullback relative-strength check
            spy = [x for x in fetcher.section("SPY", "history")["data"]["rows"] if x["date"] < asof]
        except DataError as e:
            failed.append({"ticker": "SPY", "url": e.url, "field": e.field})
    for r in {id(x): x for x in drift + pull}.values():
        try:
            data = fetcher.section(r["ticker"], "history")["data"]
            hist[r["ticker"]] = [x for x in data["rows"] if x["date"] < asof]
        except DataError as e:
            failed.append({"ticker": r["ticker"], "url": e.url, "field": e.field})
    for r in drift:
        h = hist.get(r["ticker"])
        sig = setups.drift_signal(h, tc) if h else None
        p = setups.plan("drift", h, tc, sig) if sig else None
        why = setups.structure_problem("drift", h, p, tc) if p else None
        if why:
            r["setup_skipped"] = f"drift: {why}"
        elif p:
            r.update(tactical=sig["jump_pct"], setup="drift", setup_detail=setups.describe("drift", p, sig))
    for r in pull:
        h = hist.get(r["ticker"])
        p = setups.plan("pullback", h, tc) if h and r["setup"] is None else None
        why = setups.structure_problem("pullback", h, p, tc, {"sma50": r.get("sma50"), "sma200": r.get("sma200")},
                                       spy) if p else None
        if why:
            r["setup_skipped"] = f"pullback: {why}"
        elif p:
            r.update(tactical=r["pullback_cand"], setup="pullback", setup_detail=setups.describe("pullback", p))
    return failed


def history_metrics(ratios: dict) -> dict:
    """Second-stage figures from the ratios page (5 fiscal years + TTM), all 'higher is better':
    cheap_* = 100 - position of today's multiple in its own 5y range (100 = at its 5y low);
    roic_trend / roce_trend = change in percentage points from the oldest to the newest fiscal year;
    roic_min = the worst fiscal-year ROIC (%), i.e. consistency."""
    from fact_sheet import range_position, trend
    per = ratios["periods"]

    def series(key):
        vals = ratios["rows"].get(key) or [None] * len(per)
        cur = vals[per.index("TTM")] if "TTM" in per else None
        fy = [v for p, v in zip(per, vals) if p != "TTM"][::-1]  # oldest -> newest
        return cur, fy

    out = {}
    for key in ("pe", "evebitda", "pfcf", "pb"):
        cur, fy = series(key)
        rp = range_position(cur, fy)
        out[f"cheap_{key}"] = None if rp is None else 100 - rp["pos_pct"]
    for key in ("roic", "roce", "roe"):
        _, fy = series(key)
        d, _ = trend([None if v is None else v * 100 for v in fy])
        out[f"{key}_trend"] = d
    _, roic_fy = series("roic")
    vals = [v * 100 for v in roic_fy if v is not None]
    out["roic_min"] = min(vals) if len(vals) >= 3 else None
    _, roe_fy = series("roe")  # banks/insurers have no ROIC/EBITDA/FCF: ROE and P/B carry their history
    vals = [v * 100 for v in roe_fy if v is not None]
    out["roe_min"] = min(vals) if len(vals) >= 3 else None
    # peak profits (2026-10-25): today's ROIC (ROE when there is no ROIC) vs its own 5-fiscal-year median. Cheap
    # multiples on peak profits ranked cyclicals first; every one researched from the top 25 was rejected for it.
    for key in ("roic", "roe"):
        cur, fy = series(key)
        hist = sorted(v for v in fy if v is not None)
        if cur is not None and len(hist) >= 3:
            med = st.median(hist)
            fy_ = [v for v in fy if v is not None]  # oldest -> newest
            # a steady climb (every year up, dips <= 5%, always positive, today no more than 15% below the last
            # year) is a business improving (NetEase, GoDaddy, WKL), not a cyclical peak: not penalised
            steady = (all(v > 0 for v in fy_) and all(b >= 0.95 * a for a, b in zip(fy_, fy_[1:]))
                      and cur >= 0.85 * fy_[-1])
            out["peak_ratio"] = round(cur / med, 2) if med > 0 and not steady else None
            out["peak_basis"] = key
            break
    return out


def deep_dive(rows: list[dict], fetcher, cfg: dict) -> list[dict]:
    """Stage 2: read the ratios page for the top `deep_dive_top` core candidates and add a
    5-year 'history' pillar; core_deep = mean(quality, valuation, history). Returns failed pages."""
    sc = cfg["screen"]
    n = sc.get("deep_dive_top", 0)
    top = sorted((r for r in rows if r["core"] is not None), key=lambda r: -r["core"])[:n]
    hist, failed = {}, []
    for r in top:
        try:
            sec = fetcher.section(r["ticker"], "ratios")
            hist[r["ticker"]] = history_metrics(sec["data"])
        except DataError as e:
            failed.append({"ticker": r["ticker"], "url": e.url, "field": e.field})
    h = pillar_scores(hist, sc["history"], sc["min_metrics_per_pillar"]) if hist else {}
    checked = {r["ticker"] for r in top}
    for r in rows:
        r["history"] = h.get(r["ticker"])
        if r["history"] is not None:
            r["core_deep"] = core_mix(cfg, r["quality"], st.mean([r["valuation"], r["history"]]), r["momentum"])
            pk, lim = (hist.get(r["ticker"]) or {}).get("peak_ratio"), sc.get("peak_profit_x")
            if pk and lim and pk > lim:  # profits far above their own norm: scale down, keep it visible
                r["peak_ratio"] = pk
                r["core_deep"] = r["core_deep"] * lim / pk
        elif r["ticker"] in checked:  # in the top N but no usable history: keep its stage-1 score, no penalty
            r["core_deep"] = r["core"]
        else:
            r["core_deep"] = None
    return failed


def core_rank_key(r: dict):
    """Deep-dived names rank first (by core_deep); the rest follow by the stage-1 core score."""
    return (r.get("core_deep") is not None, r.get("core_deep") if r.get("core_deep") is not None else r["core"])


def recently_researched(days: int, asof: str, kind: str | None = None) -> set[str]:
    """Folder slugs of names with a REAL decision in the decision log within `days` (dry runs record
    no decisions, so their research never blocks a name). `kind` (CORE/TACTICAL) counts only decisions of
    that type: a recent core verdict must not hide a new tactical setup (e.g. a post-earnings jump)."""
    import csv
    log = ROOT / "portfolio" / "decisions.csv"
    if not log.exists():
        return set()
    cutoff = (dt.date.fromisoformat(asof) - dt.timedelta(days=days)).isoformat()
    with log.open() as fh:
        return {Ticker(r["ticker"]).slug for r in csv.DictReader(fh)
                if r.get("date", "") >= cutoff and (kind is None or r.get("type") == kind)}


def pick(rows: list[dict], cfg: dict) -> list[dict]:
    sc, cap = cfg["screen"], cfg["agents"]["max_new_initiations_per_week"]
    picks: list[dict] = []
    ranked = sorted((r for r in rows if r["core"] is not None), key=core_rank_key, reverse=True)
    for r in ranked:
        if len(picks) >= min(sc["core_picks"], cap):
            break
        sc_ = r.get("core_deep") if r.get("core_deep") is not None else r["core"]
        picks.append({"ticker": r["ticker"], "type": "CORE", "score": round(sc_, 1)})
    # tactical: alternate the two setups, best first within each
    queues = {k: sorted((r for r in rows if r.get("setup") == k and r.get("tactical") is not None),
                        key=lambda r: -r["tactical"]) for k in ("drift", "pullback")}
    n_tac = 0
    while n_tac < sc["tactical_picks"] and len(picks) < cap and any(queues.values()):
        for k in ("drift", "pullback"):
            while queues[k] and queues[k][0]["ticker"] in {p["ticker"] for p in picks}:
                queues[k].pop(0)
            if queues[k] and n_tac < sc["tactical_picks"] and len(picks) < cap:
                r = queues[k].pop(0)
                picks.append({"ticker": r["ticker"], "type": "TACTICAL", "score": round(r["tactical"], 1),
                              "setup": k, "setup_detail": r["setup_detail"]})
                n_tac += 1
    return picks


def reserve(rows: list[dict], picks: list[dict], cfg: dict) -> list[dict]:
    """Owner 2026-12-13: the next-ranked core names after the picks. The weekly run takes from here, in rank order,
    when the pre-screen rules picks out (can't reach conviction 4), so 40 names that CAN reach 4 get researched."""
    taken = {p["ticker"] for p in picks}
    ranked = sorted((r for r in rows if r["core"] is not None and r["ticker"] not in taken), key=core_rank_key, reverse=True)
    return [{"ticker": r["ticker"], "type": "CORE",
             "score": round(r["core_deep"] if r.get("core_deep") is not None else r["core"], 1)}
            for r in ranked[:int(cfg["screen"].get("reserve_picks", 0))]]


def fresh_this_week(ticker: str, asof: str, split: int) -> bool:
    """Two sets (owner 2026-12-07, [screen].split_weeks): a stable hash puts each stock in one of `split` sets and
    the ISO week picks which set is re-fetched; the rest reuse their newest saved page. split 1 = all fresh."""
    import zlib
    return split <= 1 or zlib.crc32(ticker.encode()) % split == dt.date.fromisoformat(asof).isocalendar()[1] % split


def run(fetcher, cfg: dict, asof: str, limit: int | None = None, state: dict | None = None,
        index: str | None = None) -> dict:
    held = set((state or {}).get("holdings", {}))
    days = cfg["screen"]["exclude_researched_days"]
    recent_core, recent_tac = recently_researched(days, asof, "CORE"), recently_researched(days, asof, "TACTICAL")
    rows_u = read_universe()
    if index is None:  # watchlist names the universe doesn't contain are screened too (owner rule 2026-10-08)
        known = {r["ticker"] for r in rows_u}
        rows_u += [{"ticker": t, "name": "", "indexes": "WATCHLIST", "screen": "yes"}
                   for t in read_watchlist() if t not in known]
    uni = [r for r in rows_u if r["screen"] == "yes" and r["ticker"] not in held
           and not (Ticker(r["ticker"]).slug in recent_core and Ticker(r["ticker"]).slug in recent_tac)
           and (index is None or index in r["indexes"].split(";"))]
    if limit:
        uni = uni[:limit]
    metrics, failed, names, illiquid = {}, [], {}, []
    sc = cfg["screen"]
    split, max_age = int(sc.get("split_weeks", 1)), int(sc.get("reuse_max_age_days", 0))
    reused = 0
    for r in uni:
        url = page_url(r["ticker"], "statistics/")
        try:
            if fresh_this_week(r["ticker"], asof, split):
                html = fetcher.html(url)
            else:  # the other set: last week's saved page (a live fetch when there is none recent enough)
                html, saved = fetcher.html_recent(url, max_age)
                reused += saved != fetcher.today
            nodes = page_nodes(html, url)
            m = stock_metrics(parse_statistics(nodes, url), parse_info(nodes, url))
        except DataError as e:
            failed.append({"ticker": r["ticker"], "url": e.url, "field": e.field})
            continue
        mcap = float(r["market_cap_usd"]) if r.get("market_cap_usd") else None
        m.update(liquidity(m, mcap))
        why = liquidity_fail(m, cfg["screen"])
        if why:
            illiquid.append({"ticker": r["ticker"], "reason": why, "url": url})
            continue
        metrics[r["ticker"]] = m
        names[r["ticker"]] = r["name"]
    rows = score(metrics, cfg, asof)
    for r in rows:  # a recent decision blocks only the same kind of research
        slug = Ticker(r["ticker"]).slug
        if slug in recent_core:
            r["core"] = None
        if slug in recent_tac:
            r["pullback_cand"] = r["drift_cand"] = None
    deep_failed = deep_dive(rows, fetcher, cfg)
    tac_failed = tactical_check(rows, fetcher, cfg, asof)
    return {"asof": asof, "screened": len(metrics), "failed": failed + deep_failed + tac_failed, "excluded_held": sorted(held),
            "excluded_recent": sorted(recent_core | recent_tac), "illiquid": illiquid, "rows": rows, "names": names, "picks": (pk := pick(rows, cfg)), "reserve": reserve(rows, pk, cfg),
            "deep_dived": sum(1 for r in rows if r.get("history") is not None), "reused": reused}


def report_md(res: dict, top: int = 25) -> str:
    def f(x):
        return "n/a" if x is None else f"{x:.0f}"

    lines = [f"# Screen — {res['asof']}",
             f"Screened {res['screened']} stocks; {len(res['failed'])} pages failed (excluded, listed below). "
             "Scores are percentiles (0-100) within the screened set; inputs from each stock's "
             "stockanalysis.com statistics page. The top core candidates "
             f"({res.get('deep_dived', 0)} stocks) also had their ratios page read: History = valuation vs its own "
             "5-year range plus return-on-capital trend and consistency; their core score = Quality 45% + "
             "Value (Valuation and History) 45% + Momentum 10%.",
             (f"Two sets: {res['reused']} statistics pages reused from the last two weeks (the other set this week); "
              "the rest fetched today. " if res.get("reused") else "") +
             f"Liquidity gate: {len(res.get('illiquid', []))} stocks excluded before ranking (ADDV below the minimum "
             "or free float too low; listed below).", "",
             "## This week's picks for initiation"]
    for p in res["picks"]:
        lines.append(f"- {p['ticker']} ({res['names'].get(p['ticker'], '')}): {p['type']}"
                     + (f" ({p['setup']})" if p.get("setup") else "") + f", score {p['score']} — "
                     f"{page_url(p['ticker'], 'statistics/')}")
    for kind in ("core",):
        cands = [r for r in res["rows"] if r[kind] is not None]
        ranked = sorted(cands, key=core_rank_key, reverse=True)[:top]
        lines += ["", f"## Top {kind} scores", "| # | Ticker | Name | Score | Quality | Valuation | History | Momentum | Earnings | Source |",
                  "|---|---|---|---|---|---|---|---|---|---|"]
        for i, r in enumerate(ranked, 1):
            score_ = r.get("core_deep") if r.get("core_deep") is not None else r[kind]
            lines.append(f"| {i} | {r['ticker']} | {res['names'].get(r['ticker'], '')} | {f(score_)} | {f(r['quality'])} | "
                         f"{f(r['valuation'])} | {f(r.get('history'))} | {f(r['momentum'])} | {r['earnings_date'] or 'n/a'} | "
                         f"{page_url(r['ticker'], 'statistics/')} |")
    for k, title in (("drift", "Post-earnings drift"), ("pullback", "Pullback in uptrend")):
        tac = sorted((r for r in res["rows"] if r.get("setup") == k), key=lambda r: -r["tactical"])[:top]
        lines += ["", f"## Tactical setups: {title}", "| # | Ticker | Name | Setup and risk plan | Next earnings |", "|---|---|---|---|---|"]
        lines += [f"| {i} | {r['ticker']} | {res['names'].get(r['ticker'], '')} | {r['setup_detail']} | {r['earnings_date'] or 'n/a'} |"
                  for i, r in enumerate(tac, 1)] or ["| | none qualified this week | | | |"]
        skipped = [r for r in res["rows"] if (r.get("setup_skipped") or "").startswith(k + ":")]
        if skipped:
            lines += ["", f"Skipped on structure ({len(skipped)}): "
                      + "; ".join(f"{r['ticker']} — {r['setup_skipped'].split(': ', 1)[1]}" for r in skipped[:top])]
    if res.get("illiquid"):
        lines += ["", "## Excluded by the liquidity gate"] + [f"- {x['ticker']}: {x['reason']} — {x['url']}"
                                                              for x in res["illiquid"]]
    if res["failed"]:
        lines += ["", "## Failed pages (excluded)"] + [f"- {x['ticker']}: {x['url']} ({x['field']})" for x in res["failed"]]
    return "\n".join(lines) + "\n"


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--asof", default=dt.date.today().isoformat())
    ap.add_argument("--limit", type=int)
    ap.add_argument("--index", choices=["SP500", "FTSE100", "ALLWORLD"], help="screen one index only (ad-hoc)")
    a = ap.parse_args(argv)
    cfg = load_config()
    if not (ROOT / "universe" / "universe.csv").exists():
        print("ERROR: universe/universe.csv not found. Build it first: bin/py scripts/universe.py build", file=sys.stderr)
        return 2
    state = json.loads((ROOT / "portfolio" / "state.json").read_text())
    res = run(Fetcher(cfg), cfg, a.asof, a.limit, state, a.index)
    OUT.mkdir(parents=True, exist_ok=True)
    stem = a.asof + (f"-{a.index.lower()}" if a.index else "")
    (OUT / f"{stem}.md").write_text(report_md(res))
    (OUT / f"{stem}.json").write_text(json.dumps({k: res.get(k, []) for k in ("asof", "screened", "failed", "illiquid", "picks", "reserve")}, indent=1))
    print(json.dumps({"screened": res["screened"], "failed": len(res["failed"]), "illiquid": len(res["illiquid"]), "picks": res["picks"],
                      "report": str((OUT / f"{stem}.md").relative_to(ROOT))}))
    return 0


if __name__ == "__main__":
    sys.exit(main())
