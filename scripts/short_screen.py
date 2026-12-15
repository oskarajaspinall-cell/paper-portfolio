"""Shadow short candidates (owner 2026-11-18; SHADOW ONLY: nothing here trades). No model calls.

    python scripts/short_screen.py [--asof D]     -> reports/short-screen/<date>.json and .md

A candidate is the latest CORE AVOID at conviction <= [short].max_conviction, at most max_age_days old, whose
fact sheet shows earnings at a cyclical peak (ROIC or operating margin far above its own 5-year median, with a
positive margin) and that passes the guards (short interest, size, takeover, results due, held / on the buy watch).
Each gets a confidence score 0-7 (`confidence`); it QUALIFIES when the score is at least min_confidence and the
trend has turned (close below a falling [short].trend_sma_days average; 50 until 2026-12-15). Fair value is not used: a DCF on peak earnings makes a
peaking cyclical look fairly priced (replay 2026-11-18: with it, none of SNDK, WDC, VLO, NVDA passed).

Universe pass (owner 2026-12-07: 0 qualified in 19 days from our own rejects): once a week (`ensure_universe`, run by
the nightly shadow_shorts.py) the whole universe is searched from the statistics pages the weekly screen saved, the
[short].universe_top biggest 12-month risers that pass the cheap guards get their ratios page, and the ones at a
profit peak are kept in reports/short-screen/universe-<date>.json. The nightly screen adds them as candidates
(source "universe", no prior research, no conviction point) under the same rules.
"""
from __future__ import annotations

import argparse
import csv
import datetime as dt
import json
import re
import statistics as st
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import ROOT, DataError, Ticker, load_config  # noqa: E402

OUT = ROOT / "reports" / "short-screen"
UNIVERSE = ROOT / "universe" / "universe.csv"
TAKEOVER = re.compile(r"takeover|cash bid|tender offer|merger agreement|definitive agreement|to be acquired|buyout",
                      re.I)
MONTHS = {m: i + 1 for i, m in enumerate(["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov",
                                          "Dec"])}


def _num(s: str) -> float | None:
    m = re.search(r"(-?[\d,]+\.?\d*)", s.replace("+", ""))
    return float(m.group(1).replace(",", "")) if m else None


def fact_sheet_signals(md: str) -> dict:
    """The fields the screen needs from a fact sheet's markdown (first annual table only)."""
    d: dict = {}
    for line in md.splitlines():
        if line.startswith("Sector:"):
            m = re.search(r"Industry: ([^\[·]+)", line)
            d["industry"] = m.group(1).strip() if m else ""
        c = [x.strip() for x in line.strip().strip("|").split("|")]
        if len(c) < 2:
            continue
        k = c[0]
        if k.startswith("Short interest (% float)"):
            d["short_interest"] = _num(c[1])
        elif k.startswith("vs 200-day MA"):
            d["vs_200d"] = _num(c[1])
        elif k.startswith("12-month (52-week) change"):
            d["change_12m"] = _num(c[1])
        elif k.startswith("Next earnings date"):
            m = re.search(r"([A-Z][a-z]{2}) (\d{1,2}), (\d{4})", c[1])
            d["next_results"] = dt.date(int(m.group(3)), MONTHS[m.group(1)], int(m.group(2))).isoformat() if m else None
        elif len(c) >= 8 and k in ("ROIC", "Operating margin") and k not in d:
            hist = [v for v in (_num(x) for x in c[1:6]) if v is not None]
            ttm = _num(c[6])
            d[k] = {"ttm": ttm, "peak_pp": None if ttm is None or not hist else ttm - st.median(hist)}
    return d


def confidence(sig: dict, conviction: int, cfg: dict) -> int:
    """0-7: how strong the peak-cycle short case is (owner 2026-11-18: only the shorts we are most confident in)."""
    s = cfg["short"]
    rp = (sig.get("ROIC") or {}).get("peak_pp")
    mp = (sig.get("Operating margin") or {}).get("peak_pp")
    pts = 0
    if rp is not None:
        pts += 2 if rp >= s["roic_peak_pp_strong"] else 1 if rp >= s["roic_peak_pp"] else 0
    if mp is not None:
        pts += 2 if mp >= s["margin_peak_pp_strong"] else 1 if mp >= s["margin_peak_pp"] else 0
    pts += conviction == 1
    pts += (sig.get("vs_200d") or -999) >= s["stretched_200d_pct"]
    pts += (sig.get("change_12m") or -999) >= s["parabolic_12m_pct"]
    return int(pts)


def peak_cycle(sig: dict, cfg: dict) -> bool:
    s = cfg["short"]
    rp = (sig.get("ROIC") or {}).get("peak_pp")
    om = sig.get("Operating margin") or {}
    if (om.get("ttm") or 0) <= 0:
        return False  # shrinking losses are not a peak (ASTS, ONDS, CRWV showed +147-467pp)
    return (rp is not None and rp >= s["roic_peak_pp"]) or (om.get("peak_pp") or -999) >= s["margin_peak_pp"]


def trend_turned(closes: list[float], n: int = 50) -> bool:
    """Close below its n-day average and that average lower than 5 sessions ago (don't short strength)."""
    if len(closes) < n + 5:
        return False
    sma = sum(closes[-n:]) / n
    return closes[-1] < sma < sum(closes[-n - 5:-5]) / n


def fade_pct(closes: list[float]) -> float | None:
    """How far the close sits below its 52-week closing high, in %."""
    return 100 * (1 - closes[-1] / max(closes[-252:])) if closes else None


def adr_map() -> dict[str, str]:
    """Foreign ticker -> its US-listed share with listed options (universe/adr_map.csv)."""
    p = ROOT / "universe" / "adr_map.csv"
    if not p.exists():
        return {}
    with p.open() as fh:
        return {r["ticker"]: r["adr"] for r in csv.DictReader(fh)}


def guards(sig: dict, eval_md: str, market_cap_usd_bn: float | None, asof: str, held: bool, watched: bool,
           cfg: dict, ticker: str = "", adr: str | None = None) -> list[str]:
    s, out = cfg["short"], []
    ex = Ticker(ticker).exchange if ticker else None
    if ex in s.get("restricted_markets", []) and not adr:
        out.append(f"shorting restricted in {ex} and no US-listed share")
    if (sig.get("short_interest") or 0) > s["max_short_interest_pct"]:
        out.append(f"crowded: short interest {sig['short_interest']:g}%")
    if market_cap_usd_bn is not None and market_cap_usd_bn < s["min_market_cap_usd_bn"]:
        out.append(f"small: ${market_cap_usd_bn:.1f}bn")
    if (sig.get("fade_pct") or 0) > s["max_fade_pct"]:
        out.append(f"already faded: {sig['fade_pct']:.0f}% below its 52-week high")
    if TAKEOVER.search(eval_md):
        out.append("takeover / bid mentioned in the research")
    nr = sig.get("next_results")
    if nr and asof <= nr <= (dt.date.fromisoformat(asof) + dt.timedelta(days=s["results_blackout_days"] + 2)).isoformat():
        out.append(f"results due {nr}")
    if held:
        out.append("held")
    if watched:
        out.append("on the buy watchlist")
    return out


def ratio_signals(ratios: dict) -> dict:
    """ROIC and operating margin as {ttm, peak_pp} in %, the fact sheet's definition (TTM minus the median of the
    fiscal years), from the ratios page. Operating margin = (EV/revenue) / (EV/EBIT) = EBIT / revenue."""
    per, rows = ratios["periods"], ratios["rows"]
    blank = [None] * len(per)

    def one(vals):
        ttm = next((v for p, v in zip(per, vals) if p == "TTM"), None)
        hist = [v for p, v in zip(per, vals) if p != "TTM" and v is not None]
        return {"ttm": ttm, "peak_pp": None if ttm is None or not hist else ttm - st.median(hist)}
    roic = [None if v is None else v * 100 for v in rows.get("roic") or blank]
    om = [r / e * 100 if r is not None and e else None
          for r, e in zip(rows.get("evrevenue") or blank, rows.get("evebit") or blank)]
    return {"ROIC": one(roic), "Operating margin": one(om)}


def universe_pass(asof: str, cfg: dict, fetcher, exclude: set[str]) -> list[dict]:
    """Peak-profit names from the whole universe, from saved pages (see the module docstring)."""
    from screen import liquidity, liquidity_fail, stock_metrics
    from fetch_data import PAGES, PARSERS, page_nodes, parse_info, parse_statistics
    from common import page_url
    s, sc = cfg["short"], cfg["screen"]
    age = int(sc.get("reuse_max_age_days") or 15)
    adrs, pre = adr_map(), []
    with UNIVERSE.open() as fh:
        uni = [r for r in csv.DictReader(fh) if r.get("screen") == "yes" and r["ticker"] not in exclude]
    for r in uni:
        t = r["ticker"]
        if Ticker(t).exchange in s.get("restricted_markets", []) and t not in adrs:
            continue
        url = page_url(t, "statistics/")
        html, _ = fetcher.html_recent(url, age, live=False)
        if html is None:
            continue
        try:
            nodes = page_nodes(html, url)
            m = stock_metrics(parse_statistics(nodes, url), parse_info(nodes, url))
        except (DataError, KeyError, TypeError, ValueError):
            continue
        mcap = float(r["market_cap_usd"]) if r.get("market_cap_usd") else None
        m.update(liquidity(m, mcap))
        if (liquidity_fail(m, sc) or (m.get("operatingMargin") or 0) <= 0 or (mcap or 0) / 1e9 < s["min_market_cap_usd_bn"]
                or (m.get("shortFloat") or 0) > s["max_short_interest_pct"] or m.get("ch1y") is None):
            continue
        pre.append((t, m))
    # shortcut: the biggest 12-month risers get the ratios page (peaks usually come with a big run); a peak with a
    # flat price is missed. Widen to a ROIC-level pre-rank if January shows the risers are mostly lasting step-ups.
    pre.sort(key=lambda x: -x[1]["ch1y"])
    out = []
    for t, m in pre[: int(s.get("universe_top", 0))]:
        url = page_url(t, PAGES["ratios"])
        try:
            html, _ = fetcher.html_recent(url, age)
            sig = ratio_signals(PARSERS["ratios"](page_nodes(html, url), url))
        except (DataError, KeyError, TypeError, ValueError, ZeroDivisionError):
            continue
        sig.update(vs_200d=m.get("price_vs_sma200"), change_12m=m.get("ch1y"), short_interest=m.get("shortFloat"),
                   next_results=m.get("earnings_date"), industry="")
        if peak_cycle(sig, cfg):
            out.append({"ticker": t, "sig": sig})
    return out


def latest_universe(asof: str, max_age_days: int = 8) -> tuple[str, list[dict]]:
    """(date, candidates) of the newest universe pass on/before `asof` and at most `max_age_days` old."""
    cut = (dt.date.fromisoformat(asof) - dt.timedelta(days=max_age_days)).isoformat()
    for p in sorted(OUT.glob("universe-*.json"), reverse=True):
        d = p.stem[len("universe-"):]
        if cut <= d <= asof:
            return d, json.loads(p.read_text())["candidates"]
    return "", []


def ensure_universe(asof: str, cfg: dict, fetcher, log=print) -> None:
    """Run the universe pass when the last one is over a week old ([short].universe_top = 0: off)."""
    if not cfg["short"].get("universe_top") or latest_universe(asof, 6)[0]:
        return
    state = json.loads((ROOT / "portfolio" / "state.json").read_text())
    import entry_watch
    exclude = set(state.get("holdings", {})) | {r["ticker"] for r in entry_watch.read()}
    cands = universe_pass(asof, cfg, fetcher, exclude)
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / f"universe-{asof}.json").write_text(json.dumps({"asof": asof, "candidates": cands}, indent=1))
    log(f"short universe pass: {len(cands)} at a profit peak")


def screen(asof: str, cfg: dict, mkt) -> list[dict]:
    s = cfg["short"]
    cut = (dt.date.fromisoformat(asof) - dt.timedelta(days=s["max_age_days"])).isoformat()
    latest: dict[str, dict] = {}
    with (ROOT / "portfolio" / "decisions.csv").open() as fh:
        for r in csv.DictReader(fh):
            latest[r["ticker"]] = r
    caps = {}
    with (ROOT / "universe" / "universe.csv").open() as fh:
        for r in csv.DictReader(fh):
            try:
                caps[r["ticker"]] = float(r["market_cap_usd"]) / 1e9
            except (TypeError, ValueError):
                pass
    state = json.loads((ROOT / "portfolio" / "state.json").read_text())
    import entry_watch
    watched = {r["ticker"] for r in entry_watch.read()}
    adrs = adr_map()
    out = []

    def add(t, sig, conv, decided, evaluation, eval_md, source):
        try:
            closes = [x["close"] for x in mkt.history(t)["rows"] if x.get("close") and x["date"] <= asof]
            q, err = mkt.quote(t, asof), None
        except DataError as e:
            closes, q, err = [], None, e
        sig = dict(sig, fade_pct=fade_pct(closes))
        g = guards(sig, eval_md, caps.get(t), asof, t in state.get("holdings", {}), t in watched, cfg, t, adrs.get(t))
        if err:
            g.append(f"no prices ({err.field})")
        score = confidence(sig, conv, cfg)
        turned = trend_turned(closes, s["trend_sma_days"])
        out.append({"ticker": t, "decided": decided, "conviction": conv, "evaluation": evaluation, "source": source,
                    "industry": sig.get("industry", ""), "confidence": score, "trend_turned": turned, "guards": g,
                    "roic_peak_pp": (sig.get("ROIC") or {}).get("peak_pp"),
                    "margin_peak_pp": (sig.get("Operating margin") or {}).get("peak_pp"),
                    "vs_200d": sig.get("vs_200d"), "change_12m": sig.get("change_12m"),
                    "short_interest": sig.get("short_interest"), "adr": adrs.get(t), "close": q and q["close"], "close_date": q and q["date"],
                    "currency": q and q["currency"],
                    "qualifies": not g and turned and score >= s["min_confidence"]})

    for t, r in latest.items():
        if r["type"] != "CORE" or r["decision"] != "AVOID" or int(r["conviction"] or 9) > s["max_conviction"] or r["date"] < cut:
            continue
        ev = ROOT / r["evaluation"]
        fs = ev.parent / f"factsheet-{ev.name[:10]}.md"
        if not fs.exists():
            continue
        sig = fact_sheet_signals(fs.read_text())
        if not peak_cycle(sig, cfg):
            continue
        add(t, sig, int(r["conviction"]), r["date"], r["evaluation"], ev.read_text() if ev.exists() else "", "reject")
    udate, ucands = latest_universe(asof)
    for u in ucands:  # a stock our research judged recently goes through the path above (or isn't a short)
        if u["ticker"] in {c["ticker"] for c in out} or latest.get(u["ticker"], {}).get("date", "") >= cut:
            continue
        add(u["ticker"], u["sig"], 0, udate, "", "", "universe")
    out.sort(key=lambda c: (-c["qualifies"], -c["confidence"], c["ticker"]))
    return out


def render_md(asof: str, cands: list[dict], cfg: dict) -> str:
    s = cfg["short"]
    L = [f"# Shadow short screen — {asof}", "",
         f"SHADOW ONLY: nothing here trades. Qualifies = confidence >= {s['min_confidence']}/7, trend turned, no guard.", "",
         "| Ticker | Researched | Conv. | Confidence | ROIC / margin vs 5y | vs 200-day | 12m | Trend turned | Guards | Qualifies |",
         "|---|---|---|---|---|---|---|---|---|---|"]
    f = lambda x, d=0: "–" if x is None else f"{x:+.{d}f}"  # noqa: E731
    for c in cands:
        res = c['decided'] if c.get('source') != "universe" else f"universe {c['decided']}"
        L.append(f"| {c['ticker']} | {res} | {c['conviction'] or '–'} | {c['confidence']} | {f(c['roic_peak_pp'])} / "
                 f"{f(c['margin_peak_pp'])} | {f(c['vs_200d'])}% | {f(c['change_12m'])}% | {'yes' if c['trend_turned'] else 'no'} | "
                 f"{'; '.join(c['guards']) or '–'} | {'**yes**' if c['qualifies'] else 'no'} |")
    if not cands:
        L.append("| – | | | | | | | | | none |")
    return "\n".join(L) + "\n"


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--asof", default=dt.date.today().isoformat())
    a = ap.parse_args(argv)
    cfg = load_config()
    from fetch_data import Fetcher
    from portfolio import Market, price_provider
    mkt = Market(Fetcher(cfg), a.asof, cfg, price_provider(cfg))
    cands = screen(a.asof, cfg, mkt)
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / f"{a.asof}.json").write_text(json.dumps({"asof": a.asof, "candidates": cands}, indent=1))
    (OUT / f"{a.asof}.md").write_text(render_md(a.asof, cands, cfg))
    print(json.dumps({"candidates": len(cands), "qualify": [c["ticker"] for c in cands if c["qualifies"]]}))
    return 0


if __name__ == "__main__":
    sys.exit(main())
