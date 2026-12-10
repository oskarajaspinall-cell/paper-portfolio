"""Backtest of the SMB/Schwab swing-trading setups (.claude/references/swing-trading-kb.md) on every name in
portfolio/decisions.csv. Run 2026-12-08: none beat the existing tactical drift/pullback setups; not adopted.
Re-run at the January review. Price-only, no model calls; never touches state.json, the ledger or the screen.

Daily-bar versions of the five setups (plus a proxy of setups.py's pullback). Signal at day t close -> entry at the
t+1 open (Day 2 "dip": a limit at day 1's close). Costs 0.25% round trip, max hold 20 sessions, a plan must offer
2:1 (the repo's min_reward_risk) and a stop of at least 0.5 ATR. Exit variants: fixed (the setup's target), 3R, and
scale (1/3 at the target, rest at breakeven then trailed under the 3-session low). Results in R (1R ~ 1% of the
portfolio at the tactical sizing).
shortcut: today's names only (survivorship), Yahoo daily bars (no VWAP/intraday), Day-2 signals include
non-earnings jumps (no point-in-time earnings dates).

Usage: python scripts/swing_test.py   -> reports/swing-test/<date>.md and <date>-trades.csv
"""
import csv, sys, warnings
warnings.filterwarnings("ignore")
import datetime as dt
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import numpy as np, pandas as pd, yfinance as yf
from prices import yahoo_symbol

COST, HOLD, MIN_RR = 0.0025, 20, 2.0

def load():
    tick = sorted({r["ticker"] for r in csv.DictReader(open(ROOT / "portfolio" / "decisions.csv"))})
    sym = {t: yahoo_symbol(t) for t in tick}
    sym = {t: s for t, s in sym.items() if s}
    df = yf.download(list(set(sym.values())) + ["SPY"], period="6y", auto_adjust=True, group_by="ticker", progress=False, threads=True)
    return sym, df

def ind(d):
    d = d.dropna(subset=["Open", "High", "Low", "Close"]).copy()
    c, h, l = d.Close, d.High, d.Low
    tr = pd.concat([h - l, (h - c.shift()).abs(), (l - c.shift()).abs()], axis=1).max(axis=1)
    d["atr"] = tr.rolling(14).mean()
    for n in (5, 20, 50, 200):
        d[f"s{n}"] = c.rolling(n).mean()
    d["v50"] = d.Volume.shift(1).rolling(50).mean()
    d["rvol"] = d.Volume / d.v50
    dl = c.diff()
    up, dn = dl.clip(lower=0).rolling(14).mean(), (-dl.clip(upper=0)).rolling(14).mean()
    d["rsi"] = 100 - 100 / (1 + up / dn)
    return d

def signals(d, spy):
    """Yield (i_signal, setup, side, stop, target) using only data up to i."""
    c, o, h, l = d.Close.values, d.Open.values, d.High.values, d.Low.values
    a, rv, rsi = d.atr.values, d.rvol.values, d.rsi.values
    s5, s20, s50, s200 = d.s5.values, d.s20.values, d.s50.values, d.s200.values
    spyc = spy.reindex(d.index).ffill().values
    for i in range(260, len(d) - 1):
        if np.isnan(a[i]) or np.isnan(s200[i]) or np.isnan(rv[i]):
            continue
        # 1 range bounce: 60-session range, today's low tags support and closes up
        H, L = h[i-63:i-3].max(), l[i-63:i-3].min()
        if 0.10 <= H / L - 1 <= 0.35 and l[i] <= L + a[i] and c[i] > L and c[i] > o[i] and c[i] > c[i-1] and l[i-3:i].min() >= L - 0.5*a[i]:
            yield i, "1 range bounce", 1, L - 0.5*a[i], H
        # 1b repo pullback-in-uptrend (proxy of setups.py)
        if (c[i] / c[i-252] > 1 and s50[i] >= 1.05*s200[i] and c[i]/c[i-120] - spyc[i]/spyc[i-120] >= 0
                and -5 <= (c[i]/s50[i]-1)*100 <= 2 and 30 <= rsi[i] <= 55 and l[i-4:i+1].min() > l[i-20:i-4].min()):
            st_ = c[i] - 2.5*a[i]
            if h[i-63:i+1].max() - c[i] >= 2.5*(c[i]-st_):
                yield i, "1b repo pullback", 1, st_, c[i] + 2*(c[i]-st_)
        # 2 channel breakout, measured move
        H, L = h[i-60:i].max(), l[i-60:i].min()
        if H / L - 1 <= 0.20 and c[i] > H and c[i-1] <= H and rv[i] >= 1.5:
            yield i, "2 channel breakout", 1, H - a[i], c[i] + (H - L)
        # 3 high-RVOL consolidation breakout above rising SMAs
        H15, L15 = h[i-15:i].max(), l[i-15:i].min()
        if (H15 - L15 <= 2.5*a[i-15] and d.Volume.values[i-15:i].mean() < d.v50.values[i-15]
                and s5[i] > s20[i] > s50[i] > s200[i] and s50[i] > s50[i-10]
                and c[i] > H15 and c[i-1] <= H15 and rv[i] >= 1.5):
            yield i, "3 RVOL consolidation bo", 1, l[i], c[i] + 2*a[i]
        # 4 backside short: extended blow-off within 15 sessions, lower high, breaks prior low
        j0 = i - 15
        pk = j0 + int(np.argmax(h[j0:i]))
        if (pk > j0 and rv[pk] >= 3 and h[pk] >= 1.4*s50[pk] and c[i] <= 0.85*h[pk]
                and h[i-3:i+1].max() < h[pk] and c[i] < l[i-1] and c[i] > s50[i]):
            yield i, "4 backside short", -1, h[i-3:i+1].max(), s50[i]
        # 5 day-2 power play: day 1 = today (+5%, 2x vol, closes top quarter); entry is a day-2 limit at day-1 close
        if c[i]/c[i-1] - 1 >= 0.05 and rv[i] >= 2 and (c[i]-l[i]) >= 0.75*(h[i]-l[i]):
            yield i, "5 day-2 continuation (dip)", 1, l[i], None
            yield i, "5b day-2 continuation (open)", 1, l[i], None  # = the repo drift entry

def simulate(d, i, side, stop, target, setup):
    o, h, l, c = d.Open.values, d.High.values, d.Low.values, d.Close.values
    e_i = i + 1
    if setup.startswith("5"):
        lim = float("inf") if "open" in setup else c[i]
        if l[e_i] > lim:
            return None  # day 2 never dipped to the limit
        entry = min(o[e_i], lim)
        target = entry + 2*(entry - stop)
    else:
        entry = o[e_i]
    risk = (entry - stop) * side
    if risk < 0.5 * d.atr.values[i]:
        return "tiny"  # stop under half an ATR: noise/slippage would dominate
    if abs(target - entry) / risk < MIN_RR:
        return "rr"  # gap made the plan invalid / plan under the repo's 2:1
    out = {}
    for var in ("fixed", "3R", "scale"):
        tgt = entry + 3*risk*side if var == "3R" else target
        stp, frac, pnl, done, k = stop, 1.0, 0.0, False, e_i
        for k in range(e_i, min(e_i + HOLD, len(d))):
            hi, lo = (h[k], l[k]) if side > 0 else (-l[k], -h[k])
            op = o[k]*side
            s_, t_ = stp*side, tgt*side
            if k > e_i and op <= s_:
                pnl += frac*(op - entry*side); done = True; break
            if lo <= s_:
                pnl += frac*(s_ - entry*side); done = True; break
            if hi >= t_ and frac == 1.0:
                if var == "scale":
                    pnl += (1/3)*(t_ - entry*side); frac = 2/3
                    stp = max(stp*side, entry*side)*side  # breakeven on the rest once target 1 is hit
                else:
                    pnl += frac*(max(op, t_) if k > e_i else t_) - frac*entry*side; done = True; break
            if var == "scale" and frac < 1.0 and k - 2 >= e_i:
                trail = (min(l[k-2:k+1]) if side > 0 else -max(h[k-2:k+1]))
                stp = max(stp*side, trail)*side
        if not done:
            pnl += frac*(c[k]*side - entry*side)
        out[var] = pnl / risk - COST*entry/risk
        out[var + "_pct"] = pnl / entry - COST
    out["days"] = k - e_i + 1
    f = min(e_i + HOLD - 1, len(d) - 1)
    out["fwd"] = side * (c[f] / entry - 1)  # signal direction alone, no stop/target
    out["rr_plan"] = abs(target - entry) / risk
    out["risk_atr"] = risk / d.atr.values[i]
    out["mfe"] = side * ((h[e_i:f+1].max() if side > 0 else l[e_i:f+1].min()) / entry - 1) / (risk / entry)
    out["exit_i"] = k
    return out

def main():
    sym, df = load()
    spy = df["SPY"].Close.dropna()
    trades, rej = [], {}
    for t, s in sym.items():
        if s not in df.columns.get_level_values(0):
            continue
        d = df[s].dropna(subset=["Close"])
        if len(d) < 300:
            continue
        d = ind(d)
        busy = {}
        for i, setup, side, stop, target in signals(d, spy):
            if i <= busy.get(setup, -1):
                continue  # one trade per name per setup at a time
            r = simulate(d, i, side, stop, target, setup)
            if r is None:
                continue
            if r in ("rr", "tiny"):
                rej[(setup, r)] = rej.get((setup, r), 0) + 1; continue
            e, x = d.index[i+1], d.index[r["exit_i"]]
            sp = spy.reindex([e, x], method="ffill")
            r.update(ticker=t, setup=setup, date=str(e.date()), spy=float(sp.iloc[1]/sp.iloc[0]-1))
            trades.append(r); busy[setup] = r["exit_i"]
    T = pd.DataFrame(trades)
    out = ROOT / "reports" / "swing-test"
    out.mkdir(parents=True, exist_ok=True)
    today = dt.date.today().isoformat()
    T.drop(columns=["exit_i"]).to_csv(out / f"{today}-trades.csv", index=False)
    print(report(T, rej, out / f"{today}.md"))


def report(T, rej, path):
    mid = T.date.sort_values().iloc[len(T)//2]
    rows = []
    for s, g in T.groupby("setup"):
        side = -1 if "short" in s else 1
        rows.append([s, len(g), f"{(g.fixed > 0).mean():.0%}", f"{g.fixed.mean():+.2f}", f"{g['3R'].mean():+.2f}",
                     f"{g.scale.mean():+.2f}", f"{g[g.date < mid].fixed.mean():+.2f} / {g[g.date >= mid].fixed.mean():+.2f}",
                     f"{(g.fixed_pct - side*g.spy).mean()*100:+.1f}%", f"{(g.fixed <= -0.95).mean():.0%}",
                     f"{g.rr_plan.median():.1f}", f"{g.risk_atr.median():.2f}", f"{(g.mfe >= 1).mean():.0%}",
                     f"{(g.fwd - side*g.spy).mean()*100:+.1f}pp"])
    hdr = ["setup", "n", "win", "fixed R", "3R", "scale+trail", "1st / 2nd half", "vs SPY/trade", "stopped",
           "plan R:R", "stop ATR", "reached +1R", "20d move vs SPY"]
    md = [f"# Swing-setup backtest {dt.date.today()}", "",
          f"{T.ticker.nunique()} researched names, {len(T)} trades, {T.date.min()} to {T.date.max()}, halves split at {mid}.",
          "Mean R per trade after 0.25% costs. Rejected plans (setup, reason: count): " + str(rej), "",
          "| " + " | ".join(hdr) + " |", "|" + "---|" * len(hdr)]
    md += ["| " + " | ".join(map(str, r)) + " |" for r in rows]
    md += ["", "Adopt a setup (January review) only if it beats SPY per trade in BOTH halves and beats drift."]
    path.write_text("\n".join(md) + "\n")
    return "\n".join(md)


if __name__ == "__main__":
    main()
