"""Portfolio risk: volatility-scaled core sizing and risk contributions. No model calls.

Design by Claude 2026-10-16 (config [core].vol_*):
- Core sizing: target = conviction size x clamp(ref_vol / vol, vol_scale_clamp), capped at max_entry_pct and (for a
  buy-bar conviction) floored at min_size_pct (V2, 2026-11-15; winners may drift to trim_above_pct before a trim).
  vol = annualised volatility of the stock's last `vol_lookback_sessions` daily closes (its own currency);
  ref_vol = the median vol of the current core holdings (`ref_vol_pct` while fewer than 5 have a vol).
  A high-volatility name gets a smaller position than a defensive one at the same conviction; conviction
  still decides whether to buy and is still the main input to the size. Tactical sizing is unchanged.
- Risk report (inform-only, never trades): each holding's weight, volatility, marginal contribution to
  risk MCR_i = (S w)_i / sigma_p and share of portfolio variance RC_i = w_i x MCR_i / sigma_p, from a
  covariance of WEEKLY returns (weekly, so markets in different time zones line up).
- Correlation check (owner-approved 2026-11-07, inform-only): pairs whose weekly returns over the last
  `[core].corr_weeks` correlate above `[core].corr_flag` are listed in the report, attached as a warning to a
  new core BUY, and shown in the funding-queue swap brief. Never blocks or sells anything.

Usage:
    python scripts/risk.py report [--asof YYYY-MM-DD]   -> reports/risk/<date>.md/.json
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import math
import statistics as st
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import ROOT, DataError, load_config  # noqa: E402

OUT = ROOT / "reports" / "risk"
MIN_RETURNS = 60          # fewer daily returns than this -> no vol (size unscaled)
MIN_REF_HOLDINGS = 5      # fewer core holdings with a vol -> ref_vol_pct from config


def daily_vol(closes: list[float], lookback: int) -> float | None:
    """Annualised volatility (%) of daily log returns over the last `lookback` sessions."""
    c = [x for x in closes if x and x > 0][-(lookback + 1):]
    r = [math.log(b / a) for a, b in zip(c, c[1:])]
    return st.stdev(r) * math.sqrt(252) * 100 if len(r) >= MIN_RETURNS else None


def weekly_returns(rows: list[dict]) -> dict[str, float]:
    """ISO week -> simple return from the previous week's last close."""
    last: dict[str, float] = {}
    for r in sorted(rows, key=lambda r: r["date"]):
        y, w, _ = dt.date.fromisoformat(r["date"]).isocalendar()
        if r.get("close"):
            last[f"{y}-W{w:02d}"] = r["close"]
    ks = sorted(last)
    return {k: last[k] / last[p] - 1 for p, k in zip(ks, ks[1:])}


def covariance(series: dict[str, dict[str, float]]) -> tuple[list[str], list[list[float]]]:
    """Annualised covariance of weekly returns over the weeks every series has."""
    names = list(series)
    weeks = sorted(set.intersection(*(set(s) for s in series.values()))) if series else []
    if len(weeks) < 8:
        raise ValueError(f"only {len(weeks)} common weeks of returns")
    x = {n: [series[n][w] for w in weeks] for n in names}
    m = {n: st.mean(v) for n, v in x.items()}
    k = len(weeks) - 1
    return names, [[sum((a - m[i]) * (b - m[j]) for a, b in zip(x[i], x[j])) / k * 52 for j in names] for i in names]


def contributions(w: list[float], cov: list[list[float]]) -> dict:
    """MCR_i = (S w)_i / sigma_p; RC_i = w_i MCR_i / sigma_p (shares of variance, sum to 1)."""
    sw = [sum(cov[i][j] * w[j] for j in range(len(w))) for i in range(len(w))]
    var = sum(wi * x for wi, x in zip(w, sw))
    sp = math.sqrt(var) if var > 0 else 0.0
    return {"sigma_p": sp, "mcr": [x / sp if sp else 0.0 for x in sw],
            "rc": [wi * x / var if var else 0.0 for wi, x in zip(w, sw)]}


MIN_CORR_WEEKS = 20      # fewer common weeks than this -> no correlation


def correlation(a: dict[str, float], b: dict[str, float], weeks: int = 52) -> float | None:
    """Pearson correlation of two weekly-return series over their last `weeks` common weeks."""
    ks = sorted(set(a) & set(b))[-weeks:]
    if len(ks) < MIN_CORR_WEEKS:
        return None
    x, y = [a[k] for k in ks], [b[k] for k in ks]
    mx, my = st.mean(x), st.mean(y)
    sxy = sum((i - mx) * (j - my) for i, j in zip(x, y))
    sxx, syy = sum((i - mx) ** 2 for i in x), sum((j - my) ** 2 for j in y)
    return sxy / math.sqrt(sxx * syy) if sxx > 0 and syy > 0 else None


MIN_BETA_WEEKS = 20     # fewer usable weeks than this -> no beta / capture
MIN_BETA_COVER = 0.9    # a week counts when holdings with 90%+ of the invested money have a return (rescaled to them)


def market_sensitivity(series: dict[str, dict[str, float]], weights: dict[str, float],
                       spy: dict[str, float]) -> dict | None:
    """Beta and up/down capture vs SPY of TODAY's holdings at today's weights (cash = 0 return), from weekly
    returns over SPY's weeks where holdings with MIN_BETA_COVER of the invested money have a return (owner request 2026-12-16: will we lag a rally?).
    Up-capture = mean portfolio return in SPY's up weeks / SPY's mean up-week return; down-capture likewise.
    shortcut: local-currency returns like the rest of this report (USD-converted differed by ~0.02 beta on
    2026-12-16), convert with FX history if the non-USD share grows well past ~40%."""
    invested, p, weeks = sum(weights.values()), [], []
    for k in sorted(spy):
        have = {t: w for t, w in weights.items() if k in series.get(t, {})}
        if invested and sum(have.values()) >= MIN_BETA_COVER * invested:  # one short history mustn't halve the sample
            weeks.append(k)
            p.append(sum(w * series[t][k] for t, w in have.items()) / sum(have.values()) * invested)
    if len(weeks) < MIN_BETA_WEEKS:
        return None
    m = [spy[k] for k in weeks]
    mp, mm = st.mean(p), st.mean(m)
    var_m = sum((x - mm) ** 2 for x in m)
    up = [(a, b) for a, b in zip(p, m) if b > 0]
    dn = [(a, b) for a, b in zip(p, m) if b < 0]
    cap = lambda xs: st.mean(a for a, _ in xs) / st.mean(b for _, b in xs) if xs else None  # noqa: E731
    return {"weeks": len(weeks), "from": weeks[0], "to": weeks[-1],
            "beta": sum((a - mp) * (b - mm) for a, b in zip(p, m)) / var_m if var_m else None,
            "up_capture": cap(up), "down_capture": cap(dn), "up_weeks": len(up), "down_weeks": len(dn)}


MIN_CLUSTER_OBS = 40     # fewer common daily returns than this -> no cluster link


def daily_returns(rows: list[dict], days: int) -> dict[str, float]:
    """Date -> simple return, over the last `days` sessions."""
    c = [(r["date"], r["close"]) for r in sorted(rows, key=lambda r: r["date"]) if r.get("close")][-(days + 1):]
    return {d1: p1 / p0 - 1 for (_, p0), (d1, p1) in zip(c, c[1:]) if p0}


def pearson(a: dict[str, float], b: dict[str, float], min_obs: int = MIN_CLUSTER_OBS) -> float | None:
    """Pearson correlation over the dates both series have."""
    ks = sorted(set(a) & set(b))
    if len(ks) < min_obs:
        return None
    x, y = [a[k] for k in ks], [b[k] for k in ks]
    mx, my = st.mean(x), st.mean(y)
    sxy = sum((i - mx) * (j - my) for i, j in zip(x, y))
    sxx, syy = sum((i - mx) ** 2 for i in x), sum((j - my) ** 2 for j in y)
    return sxy / math.sqrt(sxx * syy) if sxx > 0 and syy > 0 else None


def cluster_settings(cfg: dict) -> tuple[float | None, float, int]:
    """(cap %, correlation threshold, days). Cap None = the check is off (owner request 2026-11-15, V2)."""
    p = cfg.get("portfolio", {})
    cap = p.get("cluster_cap_pct")
    return (float(cap) if cap else None), float(p.get("cluster_corr", 0.85)), int(p.get("cluster_days", 90))


def corr_settings(cfg: dict) -> tuple[float, int]:
    c = cfg.get("core", {})
    return float(c.get("corr_flag", 0.7)), int(c.get("corr_weeks", 52))


def correlated_pairs(series: dict[str, dict[str, float]], cfg: dict) -> list[dict]:
    """Every pair above corr_flag, highest first."""
    flag, weeks = corr_settings(cfg)
    names, out = sorted(series), []
    for i, a in enumerate(names):
        for b in names[i + 1:]:
            r = correlation(series[a], series[b], weeks)
            if r is not None and r > flag:
                out.append({"a": a, "b": b, "rho": round(r, 2)})
    return sorted(out, key=lambda p: -p["rho"])


class Correlator:
    """Weekly-return series cached per run; used by the BUY warning and the swap brief."""

    def __init__(self, mkt, cfg: dict):
        self.mkt, self.cfg, self._s = mkt, cfg, {}

    def series(self, ticker: str) -> dict[str, float]:
        if ticker not in self._s:
            try:
                self._s[ticker] = weekly_returns(self.mkt.history(ticker)["rows"])
            except (DataError, KeyError, AttributeError):
                self._s[ticker] = {}
        return self._s[ticker]

    def daily(self, ticker: str, days: int) -> dict[str, float]:
        k = (ticker, "d", days)
        if k not in self._s:
            try:
                self._s[k] = daily_returns(self.mkt.history(ticker)["rows"], days)
            except (DataError, KeyError, AttributeError):
                self._s[k] = {}
        return self._s[k]

    def cluster(self, ticker: str, state: dict) -> list[tuple[str, float]]:
        """Holdings whose daily returns over `cluster_days` correlate with `ticker` at or above `cluster_corr`
        (the names that move with it: the exposure a new buy adds to). Direct links only, no chaining, so A~B and
        B~C never pull an uncorrelated A into C's cluster. Dates are matched exactly, so pairs trading in different
        time zones read slightly low. A missing history means no link (the check can't block on data it lacks)."""
        _, thr, days = cluster_settings(self.cfg)
        s, out = self.daily(ticker, days), []
        for t in state["holdings"]:
            if t != ticker:
                r = pearson(s, self.daily(t, days))
                if r is not None and r >= thr:
                    out.append((t, round(r, 2)))
        return sorted(out, key=lambda x: -x[1])

    def with_holdings(self, ticker: str, state: dict) -> list[tuple[str, float]]:
        """(holding, rho) for every other holding, highest first."""
        _, weeks = corr_settings(self.cfg)
        s, out = self.series(ticker), []
        for t in state["holdings"]:
            if t != ticker:
                r = correlation(s, self.series(t), weeks)
                if r is not None:
                    out.append((t, round(r, 2)))
        return sorted(out, key=lambda x: -x[1])

    def warning(self, ticker: str, state: dict) -> str | None:
        flag, weeks = corr_settings(self.cfg)
        hi = [f"{t} {r:.2f}" for t, r in self.with_holdings(ticker, state) if r > flag]
        return (f"{ticker} moves closely with {', '.join(hi)} (weekly-return correlation over {weeks} weeks above "
                f"{flag}); it adds less diversification than its sector suggests") if hi else None


class Sizer:
    """Volatility scaling for core targets; vols are cached per run."""

    def __init__(self, mkt, cfg: dict):
        self.mkt, self.cfg, self._vol = mkt, cfg, {}

    def vol(self, ticker: str) -> float | None:
        if ticker not in self._vol:
            try:
                rows = self.mkt.history(ticker)["rows"]
            except (DataError, KeyError, AttributeError):
                rows = []
            self._vol[ticker] = daily_vol([r["close"] for r in rows], int(self.cfg["core"].get("vol_lookback_sessions", 126)))
        return self._vol[ticker]

    def ref_vol(self, state: dict, exclude: str | None = None) -> float:
        vs = [v for t, h in state["holdings"].items() if h["type"] == "CORE" and t != exclude
              for v in [self.vol(t)] if v]
        return st.median(vs) if len(vs) >= MIN_REF_HOLDINGS else float(self.cfg["core"].get("ref_vol_pct", 30))

    def scale(self, ticker: str, state: dict) -> tuple[float, str]:
        c = self.cfg["core"]
        if not c.get("vol_scaling"):
            return 1.0, "vol scaling off"
        v = self.vol(ticker)
        if not v:
            return 1.0, "no volatility (short history): unscaled"
        ref = self.ref_vol(state, exclude=ticker)
        lo, hi = c.get("vol_scale_clamp", [0.6, 1.4])
        k = min(max(ref / v, lo), hi)
        return k, f"vol {v:.0f}% vs reference {ref:.0f}% -> x{k:.2f}"

    def target(self, conviction: int, ticker: str, state: dict) -> tuple[float, str]:
        c = self.cfg["core"]
        base = float(c["conviction_size_pct"][str(conviction)])
        k, why = self.scale(ticker, state) if base else (1.0, "")
        cap = float(c.get("max_entry_pct", c["trim_above_pct"]))  # entry cap; winners may drift up to trim_above_pct
        size = min(base * k, cap)
        # floor (owner request 2026-11-15, V2): a buy-bar core position is never sized below min_size_pct
        if base and conviction >= int(c.get("min_buy_conviction", 4)):
            size = max(size, min(float(c.get("min_size_pct", 0)), cap))
        return round(size, 2), why


def report(state: dict, mkt, cfg: dict, asof: str) -> dict:
    hs = state["holdings"]
    total = state["cash_usd"] + sum(h["market_value_usd"] for h in hs.values())
    sizer = Sizer(mkt, cfg)
    rows, series, failed = [], {}, []
    for t, h in hs.items():
        try:
            hist = mkt.history(t)["rows"]
        except DataError as e:
            failed.append(f"{t}: {e}")
            continue
        series[t] = weekly_returns(hist)
        base = float(cfg["core"]["conviction_size_pct"].get(str(h.get("conviction")), 0)) if h["type"] == "CORE" else None
        rows.append({"ticker": t, "type": h["type"], "sector": h["sector"], "conviction": h.get("conviction"),
                     "weight_pct": h["market_value_usd"] / total * 100, "vol_pct": sizer.vol(t),
                     "target_pct": h.get("target_pct", base)})
    out = {"asof": asof, "rows": rows, "failed": failed, "sigma_p_pct": None,
           "corr_flag": corr_settings(cfg)[0], "corr_pairs": correlated_pairs(series, cfg)}
    try:
        spy = weekly_returns(mkt.history("SPY")["rows"])
    except DataError as e:
        spy, out["sensitivity_note"] = {}, f"SPY history failed: {e}"
    out["sensitivity"] = market_sensitivity(series, {r["ticker"]: r["weight_pct"] / 100 for r in rows}, spy)
    try:
        names, cov = covariance(series)
    except ValueError as e:
        out["note"] = f"risk contributions unavailable: {e}"
        return out
    w = [next(r["weight_pct"] for r in rows if r["ticker"] == n) / 100 for n in names]
    c = contributions(w, cov)  # cash: zero variance, so it only scales sigma_p down
    out["sigma_p_pct"] = c["sigma_p"] * 100
    for n, m, rc in zip(names, c["mcr"], c["rc"]):
        r = next(r for r in rows if r["ticker"] == n)
        r.update(mcr_pct=m * 100, risk_share_pct=rc * 100)
        invested = sum(w)
        r["flag"] = bool(invested and rc > 2 * (r["weight_pct"] / 100 / invested))
    return out


def report_md(res: dict) -> str:
    f = lambda x, d=1: "n/a" if x is None else f"{x:.{d}f}"  # noqa: E731
    lines = [f"# Portfolio risk — {res['asof']}", "",
             "Informational (design by Claude 2026-10-16); never trades. Volatility: annualised, daily closes in each "
             "share's own currency. Risk share: % of portfolio variance, from a covariance of weekly returns. "
             "MCR = marginal contribution to risk. Flag = risk share more than 2x its share of invested money.", "",
             f"Portfolio volatility (cash included): {f(res['sigma_p_pct'])}%."
             + (f" {res['note']}." if res.get("note") else ""), "",
             "| Ticker | Type | Sector | Conv. | Weight % | Target % | Vol % | MCR % | Risk share % | Flag |",
             "|---|---|---|---|---|---|---|---|---|---|"]
    for r in sorted(res["rows"], key=lambda r: -(r.get("risk_share_pct") or 0)):
        lines.append(f"| {r['ticker']} | {r['type']} | {r['sector']} | {r['conviction'] or ''} | {f(r['weight_pct'])} | "
                     f"{f(r['target_pct'])} | {f(r['vol_pct'], 0)} | {f(r.get('mcr_pct'))} | {f(r.get('risk_share_pct'))} | "
                     f"{'over budget' if r.get('flag') else ''} |")
    lines += [f"- price history failed: {x}" for x in res["failed"]]
    lines += ["", "## Sensitivity to the S&P 500 (today's holdings and weights, weekly returns vs SPY)", ""]
    m = res.get("sensitivity")
    if m:
        lines += [f"Beta {f(m['beta'], 2)} · up-capture {f(m['up_capture'], 2)} ({m['up_weeks']} SPY up weeks) · "
                  f"down-capture {f(m['down_capture'], 2)} ({m['down_weeks']} down weeks), {m['weeks']} weeks "
                  f"{m['from']} to {m['to']}. Up-capture 0.5 = about half of SPY's gain in an up week; "
                  "local-currency returns.", ""]
    else:
        lines += [f"Unavailable ({res.get('sensitivity_note') or f'fewer than {MIN_BETA_WEEKS} usable weeks'}).", ""]
    pairs = res.get("corr_pairs") or []
    lines += ["", f"## Highly correlated pairs (weekly returns, correlation above {res.get('corr_flag', 0.7)})", ""]
    lines += (["| Holding | Holding | Correlation |", "|---|---|---|"]
              + [f"| {p['a']} | {p['b']} | {p['rho']:.2f} |" for p in pairs]) if pairs else ["None."]
    return "\n".join(lines) + "\n"


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("cmd", choices=["report"])
    ap.add_argument("--asof", default=dt.date.today().isoformat())
    a = ap.parse_args(argv)
    from fetch_data import Fetcher
    from portfolio import Market, price_provider
    cfg = load_config()
    state = json.loads((ROOT / "portfolio" / "state.json").read_text())
    res = report(state, Market(Fetcher(cfg), a.asof, cfg, price_provider(cfg)), cfg, a.asof)
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / f"{a.asof}.json").write_text(json.dumps(res, indent=1))
    (OUT / f"{a.asof}.md").write_text(report_md(res))
    print(f"OK reports/risk/{a.asof}.md sigma_p={res['sigma_p_pct']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
