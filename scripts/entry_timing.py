"""Entry timing for CORE buys (owner request 2026-12-04: "look at more technicals to identify good entry points,
such as support levels, moving averages, volume"). Pure functions over daily history rows (ascending, completed
sessions, with high/low/close/volume). No model calls, no network. It never decides WHETHER to buy (the scorecard
does); it only decides how much to buy NOW versus later:

- `good`: full size now.
- `extended`: the close is far above its nearest support (more than `extended_atr` ATRs), or RSI(14) is above
  `max_rsi`, or the close is more than `max_above_sma50_pct` above its 50-day average. Buy `first_tranche` of the
  size now; the rest waits (see `release`).
- `breaking_down`: the close is below its 50-day average AND below its most recent swing low (support broken)
  AND the last `volume_sessions` sessions traded more volume on down days than up days by `distribution_ratio`x.
  Same split as `extended`.

Support = the highest of the 50-day average, the 200-day average and the recent swing lows that is still below
the close (swing points as the fact sheet's, scripts/setups.py).
"""
from __future__ import annotations

from setups import atr, swing_points


def sma(rows: list[dict], n: int) -> float | None:
    c = [r["close"] for r in rows if r.get("close") is not None]
    return sum(c[-n:]) / n if len(c) >= n else None


def rsi(rows: list[dict], n: int = 14) -> float | None:
    """Wilder's RSI over completed closes."""
    c = [r["close"] for r in rows if r.get("close") is not None]
    if len(c) < n + 1:
        return None
    d = [b - a for a, b in zip(c, c[1:])]
    up = sum(max(x, 0) for x in d[:n]) / n
    dn = sum(max(-x, 0) for x in d[:n]) / n
    for x in d[n:]:
        up = (up * (n - 1) + max(x, 0)) / n
        dn = (dn * (n - 1) + max(-x, 0)) / n
    return 100.0 if dn == 0 else 100 - 100 / (1 + up / dn)


def down_up_volume(rows: list[dict], n: int) -> float | None:
    """Volume on down days / volume on up days over the last n sessions (>1 = more selling than buying)."""
    rs = [r for r in rows if r.get("close") is not None and r.get("volume")]
    if len(rs) < n + 1:
        return None
    up = dn = 0.0
    for a, b in zip(rs[-n - 1:-1], rs[-n:]):
        if b["close"] > a["close"]:
            up += b["volume"]
        elif b["close"] < a["close"]:
            dn += b["volume"]
    if not up:
        return float("inf") if dn else None
    return dn / up


def assess(rows: list[dict], cfg: dict) -> dict:
    """Timing verdict for buying at the last close of `rows`. `cfg` is the [entry_timing] table."""
    rows = [r for r in rows if r.get("close") is not None]
    if len(rows) < 60:
        return {"verdict": "good", "why": "too little price history to judge timing"}
    close = rows[-1]["close"]
    a, s50, s200, r = atr(rows), sma(rows, 50), sma(rows, 200), rsi(rows)
    lows = [p for _, p in swing_points(rows[:-1], keep=None)["lows"][-6:]]
    below = [x for x in [s50, s200, *lows] if x is not None and x < close]
    support = max(below) if below else None
    vol = down_up_volume(rows, int(cfg["volume_sessions"]))
    facts = {"close": close, "date": rows[-1]["date"], "atr": a, "sma50": s50, "sma200": s200, "rsi": r,
             "support": support, "down_up_volume": vol,
             "atr_above_support": None if support is None or not a else (close - support) / a,
             "pct_above_sma50": None if not s50 else (close / s50 - 1) * 100}
    why = []
    if facts["atr_above_support"] is not None and facts["atr_above_support"] > cfg["extended_atr"]:
        why.append(f"{facts['atr_above_support']:.1f} ATR above support {support:.4g}")
    if r is not None and r > cfg["max_rsi"]:
        why.append(f"RSI {r:.0f}")
    if facts["pct_above_sma50"] is not None and facts["pct_above_sma50"] > cfg["max_above_sma50_pct"]:
        why.append(f"{facts['pct_above_sma50']:.0f}% above its 50-day average")
    if why:
        return {"verdict": "extended", "why": "; ".join(why), **facts}
    last_low = lows[-1] if lows else None
    if (s50 and close < s50 and last_low and close < last_low and vol and vol >= cfg["distribution_ratio"]):
        return {"verdict": "breaking_down", "why": f"below its 50-day average and its last swing low {last_low:.4g} "
                f"on {vol:.1f}x more down-day than up-day volume", **facts}
    return {"verdict": "good", "why": "near support, not overbought, no heavy selling", **facts}


def release(t: dict, sessions_waited: int, cfg: dict) -> bool:
    """Should the held-back part of a staged buy go in now? Yes once timing is `good`, or after `max_wait_sessions`
    unless the stock is still breaking down (then it waits for the dip radar / re-research)."""
    return t["verdict"] == "good" or (sessions_waited >= cfg["max_wait_sessions"] and t["verdict"] != "breaking_down")


if __name__ == "__main__":  # self-check on synthetic prices
    import datetime as _dt
    cfg = {"extended_atr": 3, "max_rsi": 70, "max_above_sma50_pct": 15, "distribution_ratio": 1.3,
           "volume_sessions": 20, "max_wait_sessions": 20}
    d0 = _dt.date(2026, 1, 1)
    mk = lambda cs: [{"date": (d0 + _dt.timedelta(i)).isoformat(), "close": c, "high": c * 1.01, "low": c * 0.99,
                      "volume": 1000} for i, c in enumerate(cs)]
    rally = mk([100 + i * 0.1 for i in range(200)] + [120 + i * 2 for i in range(15)])
    assert assess(rally, cfg)["verdict"] == "extended", assess(rally, cfg)
    flat = mk([100 + (i % 10) * 0.3 for i in range(220)])
    assert assess(flat, cfg)["verdict"] == "good", assess(flat, cfg)
    fall = mk([100 + (i % 10) * 0.5 for i in range(200)] + [97 - i for i in range(20)])
    for i, rw in enumerate(fall[-20:]):
        rw["volume"] = 3000  # heavy selling on the way down
    v = assess(fall, cfg)
    assert v["verdict"] in ("breaking_down", "extended") and v["verdict"] != "good", v
    assert release({"verdict": "good"}, 0, cfg) and not release({"verdict": "extended"}, 5, cfg)
    assert release({"verdict": "extended"}, 20, cfg) and not release({"verdict": "breaking_down"}, 25, cfg)
    print("entry_timing self-check OK")
