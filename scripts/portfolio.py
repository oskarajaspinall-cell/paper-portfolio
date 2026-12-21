"""Paper portfolio engine. ALL portfolio arithmetic lives here, never in agent prose.

Paper only: no broker, no broker API, no real orders.

Commands:
    python scripts/portfolio.py submit requests.json [--asof YYYY-MM-DD] [--dry-run] [--at-next-open | --at-market]
    python scripts/portfolio.py fill-now [--dry-run]     fill pending orders whose market is open now, at the live price
    python scripts/portfolio.py fill-pending [--asof YYYY-MM-DD]   (fill queued orders at the next open)
    python scripts/portfolio.py mark [--asof YYYY-MM-DD]
    python scripts/portfolio.py returns [--asof YYYY-MM-DD]
    python scripts/portfolio.py status [--asof YYYY-MM-DD]
    python scripts/portfolio.py stamp --asof YYYY-MM-DD      (weekly run: record the scan date)

A trade-request file is a JSON list. Each request:
    {"ticker": "AAPL", "action": "BUY|ADD|TRIM|SELL", "position_type": "CORE|TACTICAL",
     "conviction": 1-5, "reason": "...", "research_note": "research/AAPL/2026-10-06.md",
     "thesis": "...",                                   # BUY
     "triggers": [{"text": "...", "check": {...}}],     # CORE BUY (2-4)
     "exit_plan": {"target": 250.0, "stop": 200.0, "time_limit": "2027-01-06"},  # TACTICAL BUY
     "target_weight_pct": 4.0,                          # TACTICAL BUY/ADD, optional TRIM
     "cap_pct": 5.0,                                    # CORE BUY/ADD: buy at most up to this weight (funding-
                                                        # queue starter / top-up step); the target stays full size
     "replaces": "XYZ", "replacement_reason": "...",    # when the replacement rule applies
     "core_initiation": true,                           # BUY CORE on a held TACTICAL (re-initiation)
     "fill_date": "YYYY-MM-DD"}                         # SELL/TRIM only: fill at that day's close
                                                        # (mechanical tactical exits at the first crossing close)
The portfolio is kept entirely in USD. Tactical exit-plan levels are in the share's quoted
currency (GBX for LSE) because they are compared with that share's own daily closes.
"""
from __future__ import annotations

import argparse
import copy
import csv
import datetime as dt
import json
import math
import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import ROOT, DataError, Ticker, core_trigger_problem, load_config, read_watchlist  # noqa: E402

PORT = ROOT / "portfolio"
LEDGER_COLS = ["date", "ticker", "type", "side", "shares", "fill_price", "currency", "fill_close_date",
               "fx_usd_per_unit", "gross_usd", "spread_usd", "fx_fee_usd", "costs_usd",
               "cash_change_usd", "source_url", "fx_source_url", "reason"]
REJECT_COLS = ["date", "ticker", "action", "type", "rule", "detail"]
VAL_COLS = ["date", "phase", "total_usd", "cash_usd", "core_usd", "tactical_usd",
            "core_in", "core_out", "tactical_in", "tactical_out", "baseline_usd", "spy_close",
            "core_income", "tactical_income", "spy_div_cum"]  # dividends (net, from the ex-date); SPY's per share
ACTIONS = {"BUY", "ADD", "TRIM", "SELL", "HOLD"}
TYPES = {"CORE", "TACTICAL"}
BASE_CCY = "USD"
# quoted minor units -> (major currency, divisor); used for display only (FX rates are per quoted unit)
MINOR_UNITS = {"GBX": ("GBP", 100), "GBp": ("GBP", 100), "ZAC": ("ZAR", 100), "ZAc": ("ZAR", 100), "ILA": ("ILS", 100)}


# --------------------------------------------------------------------------- market data
EXPECTED_CCY = {None: "USD", "LON": "GBX", "HKG": "HKD", "SHA": "CNY", "SHE": "CNY", "TPE": "TWD", "KRX": "KRW",
                "TYO": "JPY", "NSE": "INR", "TSX": "CAD"}


def price_provider(cfg: dict):
    """The primary portfolio-price source per config [prices] (owner-approved 2026-10-08), or None."""
    if (cfg.get("prices") or {}).get("source") == "yfinance":
        from prices import YahooPrices
        return YahooPrices(period="1y")  # 2026-11-15: >= 200 closes for the smoke alarm's 200-day average
    return None


class Market:
    """Daily prices, sectors and USD rates. Prices come from the optional `prices` provider (Yahoo via
    yfinance, owner-approved) with stockanalysis.com as the fallback; FX from Yahoo too when that provider is
    set (owner 2026-12-09), else stockanalysis.com; sectors are stockanalysis.com.
    Fills use the most recent COMPLETED daily close (date < asof), or a next-open order's opening price."""

    def __init__(self, fetcher, asof: str, cfg: dict, prices=None):
        self.f, self.asof, self.cfg, self.price_source = fetcher, asof, cfg, prices
        self._hist, self._sector, self._fx = {}, {}, {}
        self.fallbacks: list[str] = []

    def _primary(self, ticker: str) -> dict | None:
        if not self.price_source:
            return None
        try:
            y = self.price_source.history(ticker)
            want = EXPECTED_CCY.get(Ticker(ticker).exchange)
            if want and y["currency"] != want:
                raise DataError(y["url"], "currency", f"Yahoo quotes {y['currency']}, expected {want}")
            return y
        except DataError as e:
            self.fallbacks.append(f"{ticker}: {e}")
            return None

    def history(self, ticker: str) -> dict:
        if ticker not in self._hist:
            y = self._primary(ticker)
            if y:
                all_rows, url, ccy, news, src = y["rows"], y["url"], y["currency"], [], "yfinance"
            else:
                s = self.f.section(ticker, "history")
                all_rows, url, ccy = s["data"]["rows"], s["source_url"], s["data"]["info"]["price_currency"]
                news, src = s["data"].get("news", []), "stockanalysis"
            rows = [r for r in all_rows if r["date"] < self.asof]
            if not rows:
                raise DataError(url, "history.close", f"no completed close before {self.asof}")
            self._hist[ticker] = {"url": url, "rows": rows, "all_rows": all_rows, "currency": ccy, "news": news,
                                  "source": src}
        return self._hist[ticker]

    def stockanalysis_open(self, ticker: str, day: str) -> float | None:
        """Cross-check: stockanalysis.com's opening price for `day`, if its page already shows that day."""
        try:
            rows = self.f.section(ticker, "history")["data"]["rows"]
        except DataError:
            return None
        return next((r.get("open") for r in rows if r["date"] == day), None)

    def sector(self, ticker: str) -> str:
        if ticker not in self._sector:
            self._sector[ticker] = self.f.section(ticker, "overview")["data"]["sector"]
        return self._sector[ticker]

    def reporting_currency(self, ticker: str) -> str | None:
        """The currency the company reports in (where its business is; the country-exposure caps key on it):
        the latest research valuation file's `reporting_currency`, else the listing's home currency for the
        Chinese / Hong Kong exchanges, else unknown (None: counted in no group)."""
        d = ROOT / "research" / Ticker(ticker).slug
        for f in sorted(d.glob("20??-??-??-valuation.json"), reverse=True):
            ccy = json.loads(f.read_text()).get("reporting_currency")
            if ccy:
                return ccy
        return {"HKG": "HKD", "SHA": "CNY", "SHE": "CNY"}.get(Ticker(ticker).exchange or "")

    def fx(self, ccy: str) -> dict:
        """USD per quoted unit (e.g. per penny for GBX). With the Yahoo price source (owner 2026-12-09): Yahoo's
        FX close, checked against stockanalysis.com's implied rate, which is used instead when Yahoo has none or
        the two differ by more than [prices].fx_cross_check_pct ('!! FX CHECK'). Owner 2026-12-10: research and fair
        value use Yahoo's rate too (stockanalysis.com's list stopped showing local prices, so its implied rate is
        mostly unavailable; when it reappears it is still the cross-check)."""
        if ccy not in self._fx:
            y = None
            src = self.price_source if hasattr(self.price_source, "fx") else None
            if src is None:
                from prices import YahooPrices
                src = YahooPrices()
            try:
                y = src.fx(ccy, self.asof)
            except DataError as e:
                self.fallbacks.append(f"FX {ccy}: {e}")
            from universe import implied_fx
            try:
                sa = implied_fx(self.f, {ccy}, asof=self.asof).get(ccy)
            except DataError:
                sa = None
            if y and sa:
                lim = float((self.cfg.get("prices") or {}).get("fx_cross_check_pct", 3.0))
                gap = abs(y["rate"] / sa["rate"] - 1) * 100
                if gap > lim:
                    print(f"!! FX CHECK {ccy}: Yahoo {y['rate']:.6g} vs stockanalysis.com {sa['rate']:.6g} "
                          f"({gap:.1f}% apart): stockanalysis.com used", file=sys.stderr)
                    y = None
            if y or sa:
                self._fx[ccy] = y or sa
            else:
                raise DataError("https://stockanalysis.com/list/biggest-companies/", "fx",
                                f"[data unavailable] no USD rate for {ccy} on Yahoo or stockanalysis.com")
        return self._fx[ccy]

    def open_quote(self, ticker: str, on_or_after: str) -> dict | None:
        """Price at the OPEN of the first trading day on/after `on_or_after` (None if it hasn't happened yet)."""
        h = self.history(ticker)
        rows = [r for r in h.get("all_rows", h["rows"]) if r["date"] >= on_or_after and r.get("open")]
        if not rows:
            return None
        r = rows[0]
        q = self.price(ticker, r["open"], r["date"], h["currency"], h["url"])
        q["basis"] = "open"
        q["source"] = h.get("source", "stockanalysis")
        return q

    def quote(self, ticker: str, on_or_before: str | None = None) -> dict:
        h = self.history(ticker)
        rows = [r for r in h["rows"] if on_or_before is None or r["date"] <= on_or_before]
        if not rows:
            raise DataError(h["url"], "history.close", f"no close on/before {on_or_before}")
        last = rows[-1]
        q = self.price(ticker, last["close"], last["date"], h["currency"], h["url"])
        q["source"] = h.get("source", "stockanalysis")
        return q

    def live_quote(self, ticker: str) -> dict | None:
        """The live price (Yahoo 1-minute bars, owner rule 2026-10-09) as a fill quote, or None (no fill now):
        no price, or a currency that differs from the stock's own history currency."""
        from prices import live_price
        try:
            lp = live_price(ticker)
        except DataError:
            return None
        if lp["currency"] != self.history(ticker)["currency"]:
            return None
        q = self.price(ticker, round(lp["price"], 4), lp["date"], lp["currency"], lp["url"])
        q.update(basis="live", source="yfinance live", time=lp["time"])
        return q

    def price(self, ticker, close, date, ccy, url) -> dict:
        fx = None
        if ccy == "USD":
            usd = close
        else:
            fx = self.fx(ccy)
            usd = close * fx["rate"]
        return {"ticker": ticker, "close": close, "date": date, "currency": ccy, "url": url,
                "price_usd": usd, "fx": fx}


# --------------------------------------------------------------------------- costs
def trade_costs(gross_usd: float, currency: str, cfg: dict) -> dict:
    """Spread on every trade; FX fee on every trade in a non-USD share. No stamp duty."""
    c = cfg["costs"]
    spread = round(gross_usd * c["spread_pct"] / 100, 2)
    fx = round(gross_usd * c["fx_fee_pct"] / 100, 2) if currency != BASE_CCY else 0.0
    return {"spread_usd": spread, "fx_fee_usd": fx, "costs_usd": round(spread + fx, 2)}


# --------------------------------------------------------------------------- state io
def empty_state(cfg: dict) -> dict:
    return {"base_currency": BASE_CCY, "inception_date": None, "cash_usd": float(cfg["portfolio"]["starting_cash_usd"]),
            "holdings": {}, "flows": {"CORE": {"in": 0.0, "out": 0.0, "income": 0.0},
                                      "TACTICAL": {"in": 0.0, "out": 0.0, "income": 0.0}},
            "baseline": None, "last_marked": None}


def load_state(path: Path, cfg: dict) -> dict:
    return json.loads(path.read_text()) if path.exists() else empty_state(cfg)


def atomic_write(path: Path, text: str):
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(path.suffix + ".tmp")
    tmp.write_text(text)
    os.replace(tmp, path)


def append_csv(path: Path, cols: list[str], rows: list[dict]):
    if not rows:
        return
    if path.exists():  # a column added to the schema later: rewrite the file once under the new header
        with path.open() as fh:
            header = next(csv.reader(fh), [])
        if header and header != cols and set(header) <= set(cols):
            old = read_csv(path)
            tmp = path.with_suffix(path.suffix + ".migrate.tmp")
            tmp.unlink(missing_ok=True)
            append_csv(tmp, cols, old)
            os.replace(tmp, path)
    new = not path.exists()
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("a", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=cols)
        if new:
            w.writeheader()
        for r in rows:
            w.writerow({k: r.get(k, "") for k in cols})


def read_csv(path: Path) -> list[dict]:
    if not path.exists():
        return []
    with path.open() as fh:
        return list(csv.DictReader(fh))


# --------------------------------------------------------------------------- valuation
def mark(state: dict, mkt: Market) -> dict:
    """Mark holdings (and baseline) to the latest completed close. Mutates state."""
    for t, h in state["holdings"].items():
        q = mkt.quote(t)
        if h.get("last_close_date") and h["last_close_date"] <= mkt.asof and q["date"] < h["last_close_date"]:
            continue  # 2026-11-18: an order placed from a stale cached page re-marked every holding a day back; never go back
        h.update(last_close=q["close"], last_close_date=q["date"], last_price_usd=round(q["price_usd"], 6),
                 market_value_usd=round(h["shares"] * q["price_usd"], 2))
        prev = [r for r in mkt.history(t)["rows"] if r["date"] < q["date"] and r.get("close")]
        if prev:  # the session before, for the dashboard's daily change (display only, 2026-10-20)
            h.update(prev_close=prev[-1]["close"], prev_close_date=prev[-1]["date"])
    state["last_marked"] = mkt.asof
    return totals(state)


def totals(state: dict) -> dict:
    core = sum(h["market_value_usd"] for h in state["holdings"].values() if h["type"] == "CORE")
    tac = sum(h["market_value_usd"] for h in state["holdings"].values() if h["type"] == "TACTICAL")
    recv = sum(r["net_usd"] for r in state.get("receivables", []))  # dividends past their ex-date, not yet paid
    total = state["cash_usd"] + core + tac + recv
    sectors: dict[str, float] = {}
    for h in state["holdings"].values():
        sectors[h["sector"]] = sectors.get(h["sector"], 0.0) + h["market_value_usd"]
    return {"total": total, "cash": state["cash_usd"], "core": core, "tactical": tac, "receivable": recv,
            "sectors": sectors, "n": len(state["holdings"])}


INTEREST_COLS = ["from", "through", "days", "aer_pct", "interest_usd", "cash_after_usd", "baseline_interest_usd"]


def accrue_interest(state: dict, through: str, cfg: dict, ledger_rows: list[dict]) -> dict | None:
    """Interest on uninvested cash at a flat AER (owner rule 2026-10-08, [cash]), credited for each calendar
    day after the last credited day up to `through` (inclusive), on that day's END-of-day cash. Past days'
    balances are rebuilt from the ledger (fills dated after day d are undone), so a multi-day gap is exact.
    Daily rate = (1 + AER)^(1/365) - 1, compounding. The baseline earns the same rate on its own cash.
    Returns the log row, or None when nothing is due. Idempotent: never credits a day twice."""
    cc = cfg.get("cash") or {}
    aer = float(cc.get("interest_aer_pct", 0.0))
    if aer <= 0:
        return None
    ci = state.setdefault("cash_interest", {"start": cc.get("interest_start") or state.get("inception_date"),
                                            "accrued_through": None, "total_usd": 0.0})
    start = ci.get("accrued_through")
    first = (dt.date.fromisoformat(start) + dt.timedelta(days=1)) if start else dt.date.fromisoformat(ci["start"])
    last = dt.date.fromisoformat(through)
    if first > last:
        return None
    daily = (1 + aer / 100) ** (1 / 365) - 1
    later = lambda d: sum(float(r.get("cash_change_usd") or 0) for r in ledger_rows  # noqa: E731
                          if (r.get("fill_close_date") or r.get("date") or "") > d)
    total, d = 0.0, first
    while d <= last:
        bal = state["cash_usd"] - later(d.isoformat()) + total  # end-of-day cash on day d, incl. interest so far
        total += max(bal, 0.0) * daily
        d += dt.timedelta(days=1)
    days = (last - first).days + 1
    state["cash_usd"] += total
    ci.update(accrued_through=through, total_usd=ci.get("total_usd", 0.0) + total, aer_pct=aer)
    b_int = 0.0
    if state.get("baseline"):
        b_int = state["baseline"]["cash_usd"] * ((1 + daily) ** days - 1)
        state["baseline"]["cash_usd"] += b_int
    return {"from": first.isoformat(), "through": through, "days": days, "aer_pct": aer,
            "interest_usd": round(total, 2), "cash_after_usd": round(state["cash_usd"], 2),
            "baseline_interest_usd": round(b_int, 2)}


def baseline_value(state: dict, mkt: Market) -> float | None:
    b = state.get("baseline")
    if not b:
        return None
    return b["cash_usd"] + sum(v["shares"] * mkt.quote(t)["price_usd"] for t, v in b["holdings"].items())


def valuation_row(state: dict, mkt: Market, phase: str, spy_div_cum: float | None = None) -> dict:
    tt = totals(state)
    spy = mkt.quote(mkt.cfg["portfolio"]["benchmark"])
    fl = state["flows"]
    bv = baseline_value(state, mkt)
    return {"date": spy["date"], "phase": phase, "total_usd": round(tt["total"], 2), "cash_usd": round(tt["cash"], 2),
            "core_usd": round(tt["core"], 2), "tactical_usd": round(tt["tactical"], 2),
            "core_in": round(fl["CORE"]["in"], 2), "core_out": round(fl["CORE"]["out"], 2),
            "tactical_in": round(fl["TACTICAL"]["in"], 2), "tactical_out": round(fl["TACTICAL"]["out"], 2),
            "baseline_usd": "" if bv is None else round(bv, 2), "spy_close": spy["close"],
            "core_income": round(fl["CORE"].get("income", 0.0), 2),
            "tactical_income": round(fl["TACTICAL"].get("income", 0.0), 2),
            "spy_div_cum": "" if spy_div_cum is None else round(spy_div_cum, 4)}


def spy_div_cum(mkt: Market, vals: list[dict], through: str) -> float | None:
    """SPY's dividends per share with an ex-date after the first valuation and on/before `through`
    (stockanalysis.com dividend page), for the same-money comparison. If the page can't be read, the last
    recorded figure is kept (the next successful read recomputes the whole sum, so nothing is lost)."""
    first = vals[0]["date"] if vals else through
    try:
        rows = mkt.f.section(mkt.cfg["portfolio"]["benchmark"], "dividend")["data"]["rows"]
    except DataError:
        last = next((v["spy_div_cum"] for v in reversed(vals) if v.get("spy_div_cum") not in ("", None)), None)
        return None if last is None else float(last)
    return sum(r["amount"] for r in rows if first < r["ex_date"] <= through)


def record_valuation(path: Path, row: dict) -> str:
    """Append a valuation row. A "daily" row for a close date that is already valued is not duplicated:
    it replaces an earlier daily or post-trade row of that date (a same-day re-run, or trades valued before the
    close, e.g. a fill booked in the afternoon: 2026-10-21) and is skipped when the weekly run recorded that
    date ("pre")."""
    vals = read_csv(path)
    if vals and row["date"] < vals[-1]["date"]:
        return "skipped"  # never dated before the latest valuation (a stale price source would do that)
    if row["phase"] == "daily" and vals and vals[-1]["date"] == row["date"]:
        if vals[-1]["phase"] not in ("daily", "post"):
            return "skipped"
        tmp = path.with_suffix(".rewrite.tmp")
        tmp.unlink(missing_ok=True)
        append_csv(tmp, VAL_COLS, vals[:-1] + [row])  # same writer as every other row
        os.replace(tmp, path)
        return "replaced"
    append_csv(path, VAL_COLS, [row])
    return "appended"


# --------------------------------------------------------------------------- returns
def interval_return(mv0, mv1, fin, fout) -> float | None:
    """Modified Dietz for one interval: buys (fin, incl. costs) weighted at the start,
    sale proceeds (fout) at the end. None when nothing was invested."""
    denom = mv0 + fin
    if denom <= 0:
        return None
    return (mv1 - mv0 - fin + fout) / denom


def _num(row: dict, key: str | None) -> float:
    """A valuation-row number; blank (a column added after the row was written) = 0."""
    v = row.get(key) if key else None
    return float(v) if v not in ("", None) else 0.0


def chain(rows: list[dict], key_mv: str | None = None, key_in: str | None = None, key_out: str | None = None,
          key_level: str | None = None, key_income: str | None = None) -> float | None:
    """Chain-link returns across consecutive valuation rows. With key_level, a simple
    level ratio (no flows) is used: last/first - 1. Dividends (key_income) count like money taken out."""
    if len(rows) < 2:
        return None
    if key_level:
        a, b = rows[0][key_level], rows[-1][key_level]
        if a in ("", None) or b in ("", None) or float(a) == 0:
            return None
        return float(b) / float(a) - 1
    growth, seen = 1.0, False
    for r0, r1 in zip(rows, rows[1:]):
        fin = float(r1[key_in]) - float(r0[key_in])
        fout = float(r1[key_out]) - float(r0[key_out]) + _num(r1, key_income) - _num(r0, key_income)
        r = interval_return(float(r0[key_mv]), float(r1[key_mv]), fin, fout)
        if r is not None:
            growth *= 1 + r
            seen = True
    return growth - 1 if seen else None


def returns_table(vals: list[dict], asof: str) -> dict:
    """Week (since previous run), month-to-date and since-inception returns for
    total, core, tactical, baseline and SPY (all USD)."""
    if not vals:
        return {}
    run_dates = sorted({v["date"] for v in vals})
    last_date = run_dates[-1]
    week_ago = (dt.date.fromisoformat(last_date) - dt.timedelta(days=7)).isoformat()
    older = [d for d in run_dates if d <= week_ago]  # daily valuations exist: "week" spans >= 7 days
    prev_date = older[-1] if older else run_dates[0]
    month_start = last_date[:8] + "01"
    before_month = [d for d in run_dates if d < month_start]
    mtd_from = before_month[-1] if before_month else run_dates[0]

    def window(start_date):
        rows = [v for v in vals if v["date"] >= start_date]
        first_idx = max(i for i, v in enumerate(rows) if v["date"] == start_date)  # last row of start date
        return rows[first_idx:]

    out = {}
    for label, start in (("week", prev_date), ("mtd", mtd_from), ("inception", run_dates[0])):
        w = window(start) if label != "inception" else vals
        bl = [v for v in w if v["baseline_usd"] not in ("", None)]
        out[label] = {
            "from": w[0]["date"], "to": w[-1]["date"],
            "total": chain(w, key_level="total_usd"),
            "core": chain(w, "core_usd", "core_in", "core_out", key_income="core_income"),
            "tactical": chain(w, "tactical_usd", "tactical_in", "tactical_out", key_income="tactical_income"),
            "baseline": chain(bl, key_level="baseline_usd") if len(bl) > 1 else None,
            "spy": chain(w, key_level="spy_close"),
        }
    return out


def invested_tw(v: dict, prev: dict | None, idx: float | None) -> float | None:
    """Time-weighted index of the money in stocks (2026-11-17). The money-weighted "invested" line is (holdings +
    proceeds + income) / everything ever invested, so its change over a few days is not that period's return: the
    proceeds already taken out don't move, and a day's buys and sells change the divisor (on 17 Nov it showed the S&P
    500 at -0.5% on a -1.0% day). Here each day chains (value + income + sale proceeds) / (yesterday's value + today's
    buys at the open). It is the headline invested return and the chart's invested line."""
    f = lambda r, k: _num(r, k)  # noqa: E731
    val = lambda r: f(r, "core_usd") + f(r, "tactical_usd")  # noqa: E731
    cum = lambda r, side: f(r, f"core_{side}") + f(r, f"tactical_{side}")  # noqa: E731
    if prev is None:
        return None
    # fills are at the open: a buy's money is at work all day (base), a sale's proceeds carry the sold shares'
    # move from yesterday's close to the open (numerator)
    base = val(prev) + (cum(v, "in") - cum(prev, "in"))
    inc = (f(v, "core_income") + f(v, "tactical_income")) - (f(prev, "core_income") + f(prev, "tactical_income"))
    if base <= 0:
        return idx
    return (idx or 100.0) * (val(v) + inc + (cum(v, "out") - cum(prev, "out"))) / base


def invested_series(vals: list[dict]) -> list[dict]:
    """Return on the money put into stocks, cash excluded (owner request 2026-10-14), one point per valuation
    date (the last row of each date). gain = holdings value + sale proceeds + dividends - money in (buys incl.
    costs). pct is the TIME-WEIGHTED return of the money in stocks (invested_tw, 2026-11-18: gain / every buy ever
    made counted recycled sale proceeds twice and showed +6.4% while the whole portfolio, cash included, made +7.5%);
    pct_on_buys keeps gain / money in. spy_pct is SPY bought with everything on day one (owner request 2026-11-17,
    replacing "the same money on the same dates"): SPY's return from the first valuation row's close, plus SPY's
    dividends since then where recorded. Dates before the first buy are left out."""
    out: dict[str, dict] = {}
    spy = spy0 = div0 = div = prev = tw = None
    for v in vals:
        tw, prev = invested_tw(v, prev, tw), v
        cin = _num(v, "core_in") + _num(v, "tactical_in")
        cout = _num(v, "core_out") + _num(v, "tactical_out")
        income = _num(v, "core_income") + _num(v, "tactical_income")
        spy = float(v["spy_close"]) if v.get("spy_close") not in ("", None) else spy
        spy0 = spy0 or spy
        if v.get("spy_div_cum") not in ("", None):  # SPY's cumulative dividend per share
            div = float(v["spy_div_cum"])
            div0 = div if div0 is None else div0
        if cin <= 0:
            continue
        value = _num(v, "core_usd") + _num(v, "tactical_usd")
        gain = value + cout + income - cin
        out[v["date"]] = {"date": v["date"], "invested": round(cin, 2), "value": round(value, 2),
                          "proceeds": round(cout, 2), "dividends": round(income, 2), "gain": round(gain, 2),
                          "pct": (tw or 100.0) / 100 - 1, "pct_on_buys": gain / cin, "spy_pct": None if not (spy and spy0) else (spy + (div or 0) - (div0 or 0)) / spy0 - 1}
    return [out[d] for d in sorted(out)]


def invested_return(vals: list[dict]) -> dict | None:
    """The latest invested_series point, or None when nothing has been invested yet."""
    ser = invested_series(vals)
    return ser[-1] if ser else None


def format_returns(rt: dict) -> str:
    def p(x):
        return "n/a" if x is None else f"{x * 100:+.2f}%"

    def rel(x, s):
        return "n/a" if x is None or s is None else f"{(x - s) * 100:+.2f}pp"

    lines = ["| Period | Total | Core | Tactical | Baseline | SPY | Total vs SPY | Core vs SPY | Tactical vs SPY | Baseline vs SPY |",
             "|---|---|---|---|---|---|---|---|---|---|"]
    for k, name in (("week", "Week"), ("mtd", "Month-to-date"), ("inception", "Since inception")):
        r = rt.get(k)
        if not r:
            continue
        lines.append(f"| {name} ({r['from']}→{r['to']}) | {p(r['total'])} | {p(r['core'])} | {p(r['tactical'])} | "
                     f"{p(r['baseline'])} | {p(r['spy'])} | {rel(r['total'], r['spy'])} | {rel(r['core'], r['spy'])} | "
                     f"{rel(r['tactical'], r['spy'])} | {rel(r['baseline'], r['spy'])} |")
    return "\n".join(lines)


# --------------------------------------------------------------------------- validation + application
class Reject(Exception):
    def __init__(self, rule: str, detail: str, breaches: list[str] | None = None):
        self.rule, self.detail, self.breaches = rule, detail, breaches or []
        super().__init__(f"{rule}: {detail}")


def current_reserve(cfg: dict, asof: str) -> dict:
    """Cash reserve (owner rule 2026-10-09: cash is a holding) from the latest regime file on/before asof
    (scripts/regime.py): {pct, regime, dip_multiplier}, the dip release taken from the newest daily dip check
    after that file when there is one. No regime file yet -> the neutral reserve."""
    cs = cfg.get("cash_strategy")
    if not cs:
        return {"pct": 0.0, "regime": None, "dip_multiplier": 1.0}
    if cs.get("mode") == "residual":  # V2.3 (owner request 2026-11-16): only the operational floor; regime.py is telemetry
        return {"pct": float(cfg["portfolio"]["min_cash_pct"]), "regime": "residual (bottom-up)", "dip_multiplier": 1.0}
    import regime
    doc = regime.latest(asof)
    if not doc:
        return {"pct": float(cs["fallback_reserve_pct"]), "regime": "neutral (no regime file yet)", "dip_multiplier": 1.0}
    dip = regime.latest_dip(asof, doc["asof"])  # the daily dip check since that weekly regime (2026-10-19)
    if dip:
        return {"pct": round(float(doc["base_reserve_pct"]) * dip["multiplier"], 2), "regime": doc["final_regime"],
                "dip_multiplier": dip["multiplier"], "asof": doc["asof"], "dip_asof": dip["asof"]}
    return {"pct": float(doc["reserve_pct"]), "regime": doc["final_regime"], "dip_multiplier": doc["dip"]["multiplier"],
            "asof": doc["asof"]}


class Engine:
    def __init__(self, state: dict, mkt: Market, cfg: dict, watchlist: dict, today: str):
        self.s, self.mkt, self.cfg, self.watch, self.today = state, mkt, cfg, watchlist, today
        self.reserve = current_reserve(cfg, today)
        self.ledger: list[dict] = []
        self.rejections: list[dict] = []
        self.applied: list[dict] = []
        self.applied_rows: list[tuple[dict, list[dict]]] = []
        self.override: dict[str, dict] = {}  # ticker -> quote (fills at the next open)
        from risk import Correlator, Sizer
        self.sizer = Sizer(mkt, cfg)
        self.correlator = Correlator(mkt, cfg)

    def quote(self, ticker: str, on_or_before: str | None = None) -> dict:
        return self.override.get(ticker) or self.mkt.quote(ticker, on_or_before)

    # ---- helpers
    def pv(self, s=None) -> float:
        return totals(s or self.s)["total"]

    def weight(self, s, ticker) -> float:
        h = s["holdings"].get(ticker)
        return 0.0 if not h else h["market_value_usd"] / self.pv(s) * 100

    def cost_rate(self, currency: str) -> float:
        c = self.cfg["costs"]
        return (c["spread_pct"] + (c["fx_fee_pct"] if currency != BASE_CCY else 0)) / 100

    def capped_shares(self, target_pct, pv, current_mv, q) -> int:
        """Shares to reach target_pct without exceeding it once this trade's own costs
        have reduced the portfolio: n*p + cur <= t*(pv - n*p*c)."""
        t = target_pct / 100
        return math.floor((t * pv - current_mv) / (q["price_usd"] * (1 + t * self.cost_rate(q["currency"]))))

    def cluster_room(self, ticker: str, s: dict) -> tuple[float | None, list]:
        """(room %, mates): how much total weight `ticker` may take before the group of holdings it moves with
        (daily-return correlation >= cluster_corr) passes cluster_cap_pct; None when the check is off or it has no
        mates. Shaved 0.5% so a fill's own costs can't tip it over the cap (limit_breaches stays the backstop)."""
        from risk import cluster_settings
        ccap, _, _ = cluster_settings(self.cfg)
        mates = self.correlator.cluster(ticker, s) if ccap else []
        if not mates:
            return None, []
        pv = self.pv(s)
        used = sum(s["holdings"][t]["market_value_usd"] for t, _ in mates) / pv * 100
        return max(0.0, ccap - used) * 0.995, mates

    def core_size(self, conviction: int, ticker: str, s: dict, for_trim: bool = False) -> float:
        """Conviction size scaled by the stock's volatility (scripts/risk.py; design by Claude 2026-10-16).
        A scale-UP is capped at the room above the cash reserve: a steadier stock's bigger size never turns a buy
        that fits at its plain conviction size into a reserve breach (it never goes below that size either).
        2026-11-08 (owner-approved): below the buy bar there is no scale-UP (a downgrade always means smaller:
        conviction 3 <= 5%), and the cash-room cap applies to buys/adds only, never to a trim's target."""
        target = self.sizer.target(conviction, ticker, s)[0]
        base = float(self.cfg["core"]["conviction_size_pct"][str(conviction)])
        if conviction < int(self.cfg["core"]["min_buy_conviction"]):
            return min(target, base)
        if target <= base or for_trim:
            return target
        pv = self.pv(s)
        held = (s["holdings"].get(ticker) or {}).get("market_value_usd", 0.0)
        room = (s["cash_usd"] - self.reserve["pct"] / 100 * pv) * 0.995  # 0.5% margin for spread and FX costs
        return round(max(base, min(target, (held + room) / pv * 100)), 2)

    def core_topup_reserve_pct(self, s) -> float:
        """Residual-cash mode: % of the portfolio held back from tactical buys for core starter / top-up steps that
        could really execute (scripts/cash_policy.py): core first, tactical second."""
        return self.core_topup_detail(s)[0]

    def core_topup_detail(self, s) -> tuple[float, dict]:
        """(reserve %, {ticker: executable top-up %}); a waiting starter that maps to 0 is blocked by a cap or too small."""
        import cash_policy
        from funding_queue import _upside
        pv = self.pv(s)
        if not pv:
            return 0.0, {}
        p = self.cfg["portfolio"]
        w = lambda t: s["holdings"][t]["market_value_usd"] / pv  # noqa: E731
        by_sector: dict[str, set] = {}
        for t, h in s["holdings"].items():
            by_sector.setdefault(h["sector"], set()).add(t)
        ccy = lambda t: s["holdings"][t].get("reporting_currency") or self.mkt.reporting_currency(t)  # noqa: E731
        starters = []
        for e in s.get("funding_queue") or []:
            t = e.get("ticker")
            if e.get("stage") != "topup" or t not in s["holdings"] or not e.get("target_pct"):
                continue
            sec = by_sector[s["holdings"][t]["sector"]]
            limits = {"sector": (p["max_sector_pct"] / 100 - sum(w(x) for x in sec), sec)}
            room, mates = self.cluster_room(t, s)
            if room is not None:
                limits["cluster"] = (room / 100 - w(t), {t} | {m for m, _ in mates})
            for g in p.get("country_group_caps", []):
                if ccy(t) in g["currencies"]:
                    mem = {x for x in s["holdings"] if ccy(x) in g["currencies"]}
                    limits["country:" + g["name"]] = (g["max_pct"] / 100 - sum(w(x) for x in mem), mem)
            starters.append({"ticker": t, "current": w(t), "target": e["target_pct"] / 100, "upside": _upside(e),
                             "limits": limits})
        total, per = cash_policy.core_topup_reserve(starters)
        return total * 100, {t: x * 100 for t, x in per.items()}

    # ---- the trade primitive (no rule checks; callers validate)
    def _execute(self, s, ticker, ptype, side, shares, q, reason):
        gross = round(shares * q["price_usd"], 2)
        cost = trade_costs(gross, q["currency"], self.cfg)
        if side in ("BUY", "ADD"):
            cash_change = -(gross + cost["costs_usd"])
            s["flows"][ptype]["in"] += -cash_change
        else:
            cash_change = gross - cost["costs_usd"]
            s["flows"][ptype]["out"] += cash_change
        s["cash_usd"] = round(s["cash_usd"] + cash_change, 2)
        h = s["holdings"].get(ticker)
        if side in ("BUY", "ADD"):
            h["shares"] += shares
            h["cost_basis_usd"] = round(h.get("cost_basis_usd", 0.0) + gross + cost["costs_usd"], 2)
        else:
            h["cost_basis_usd"] = round(h["cost_basis_usd"] * (1 - shares / h["shares"]), 2)
            h["shares"] -= shares
        h["market_value_usd"] = round(h["shares"] * q["price_usd"], 2)
        if h["shares"] == 0:
            del s["holdings"][ticker]
            s.setdefault("last_sold", {})[ticker] = self.today  # re-entry cooldown (owner request 2026-11-15, V2)
        return {"date": self.today, "ticker": ticker, "type": ptype, "side": side, "shares": shares,
                "fill_price": q["close"], "currency": q["currency"], "fill_close_date": q["date"],
                "fx_usd_per_unit": round(q["fx"]["rate"], 8) if q["fx"] else "", "gross_usd": gross, **cost,
                "cash_change_usd": round(cash_change, 2), "source_url": q["url"],
                "fx_source_url": q["fx"]["url"] if q["fx"] else "", "reason": reason}

    # ---- schema
    def _schema(self, r):
        for k in ("ticker", "action", "position_type", "reason"):
            if not r.get(k):
                raise Reject("SCHEMA", f"missing '{k}'")
        if r["action"] not in ACTIONS:
            raise Reject("SCHEMA", f"action must be one of {sorted(ACTIONS)}")
        if r["position_type"] not in TYPES:
            raise Reject("SCHEMA", "position_type must be CORE or TACTICAL")
        if r["action"] != "SELL":
            c = r.get("conviction")
            if not isinstance(c, int) or not 1 <= c <= 5:
                raise Reject("SCHEMA", "conviction must be an integer 1-5")

    def _timing_note(self, t: str) -> str:
        """Owner request 2026-12-04: record the technical entry timing of each core buy (scripts/entry_timing.py).
        Measured only, never changes the size or the fill, until the January review."""
        tc = self.cfg.get("entry_timing")
        if not tc:
            return ""
        try:
            import entry_timing
            v = entry_timing.assess(self.mkt.history(t)["rows"], tc)
        except (DataError, KeyError, TypeError, ZeroDivisionError):
            return ""
        return f" [entry timing: {v['verdict']}: {v['why']}]"

    # ---- per-action validation + application on working state `s`; returns ledger rows
    def _apply(self, s, r) -> list[dict]:
        t, act, ptype = r["ticker"], r["action"], r["position_type"]
        c = self.cfg["core"]
        if (act == "TRIM" and ptype == "CORE" and r.get("conviction") is not None
                and int(r["conviction"]) < int(c["min_buy_conviction"])
                and not float(c["conviction_size_pct"].get(str(r["conviction"]), 0))):
            # owner 2026-12-20: a core holding below the buy bar is sold in full (its size is 0), freeing the cash
            # for the conviction-4 ideas waiting in the funding queue; a trim to a smaller size kept money in a 3
            act = r["action"] = "SELL"
            r["reason"] = f"{r.get('reason', '')} [conviction {r['conviction']} below the buy bar: sold in full]".strip()
        held = s["holdings"].get(t)
        rows = []
        if act == "BUY":
            conversion = bool(held and held["type"] == "TACTICAL" and ptype == "CORE" and r.get("core_initiation"))
            if held and not conversion:
                if held["type"] != ptype:
                    raise Reject("LABEL_FIXED", f"{t} is held as {held['type']}; a tactical position can only become "
                                                "core via a full core initiation (core_initiation=true + research_note)")
                raise Reject("ALREADY_HELD", f"{t} already held; use ADD")
            if conversion and not r.get("research_note"):
                raise Reject("LABEL_FIXED", "core re-initiation of a tactical holding needs research_note")
            if t not in self.watch and not held:
                raise Reject("WATCHLIST", f"{t} is not in universe/universe.csv or universe/watchlist.txt")
            cd, sold = self.cfg["portfolio"].get("reentry_cooldown_days"), (s.get("last_sold") or {}).get(t)
            if cd and sold and not held and self.today < _add_days(sold, int(cd)):
                raise Reject("COOLDOWN", f"{t} was sold on {sold}; no re-entry before {_add_days(sold, int(cd))} "
                                         f"({cd}-day cooldown)")
            if r["conviction"] == 1:
                raise Reject("CONVICTION_NO_POSITION", "conviction 1 means no position")
            self._min_conviction(r)
            q = self.quote(t)
            pv = self.pv(s)
            if ptype == "CORE":
                self._core_entry_fields(r)
                target_pct = self.core_size(r["conviction"], t, s)
            else:
                target_pct = self._tactical_entry_fields(r, q)
            if conversion:
                rows.append(self._convert(s, t, r, q))
                held = s["holdings"][t]
                held["target_pct"] = target_pct
                delta = math.floor((target_pct / 100 * pv - held["market_value_usd"]) / q["price_usd"])
                if delta > 0:
                    rows.append(self._execute(s, t, "CORE", "ADD", delta, q, r["reason"]))
                elif delta < 0:
                    rows.append(self._execute(s, t, "CORE", "TRIM", -delta, q, r["reason"]))
            else:
                buy_pct = target_pct
                if ptype == "CORE" and r.get("cap_pct") is not None:  # a starter position (funding queue,
                    buy_pct = min(target_pct, float(r["cap_pct"]))     # 2026-10-19): the target stays the full size
                room, mates = self.cluster_room(t, s)
                if room is not None and room < buy_pct:  # V2 cluster cap: size down to the room, or skip under the floor
                    # shortcut: a tactical position under 1% isn't worth a trade; make it a config key if that ever matters
                    floor = float(self.cfg["core"].get("min_size_pct", 0)) if ptype == "CORE" else 1.0
                    if room < floor:
                        raise Reject("CLUSTER_MAX", f"{t} moves with {', '.join(m for m, _ in mates)} (correlation >= "
                                                    f"{self.cfg['portfolio']['cluster_corr']}); only {room:.1f}% of room under the "
                                                    f"{self.cfg['portfolio']['cluster_cap_pct']:g}% cluster cap, below the "
                                                    f"{floor:g}% minimum position -- name a holding it replaces or skip it")
                    buy_pct = room
                shares = math.floor(buy_pct / 100 * pv / q["price_usd"]) if ptype == "CORE" \
                    else self.capped_shares(buy_pct, pv, 0.0, q)
                if shares < 1:
                    raise Reject("MIN_SHARES", f"{target_pct}% of ${pv:,.0f} buys <1 share at ${q['price_usd']:,.2f}")
                s["holdings"][t] = self._new_holding(t, ptype, r, q)
                if ptype == "CORE":
                    s["holdings"][t]["target_pct"] = target_pct
                note = self._timing_note(t) if ptype == "CORE" else ""
                rows.append(self._execute(s, t, ptype, "BUY", shares, q, r["reason"] + note))
        elif act == "HOLD":  # re-initiation outcome: no trade, but a new decision record for the holding
            if not held:
                raise Reject("NOT_HELD", f"{t} is not held")
            if held["type"] != ptype:
                raise Reject("LABEL_FIXED", f"{t} is held as {held['type']}, request says {ptype}")
            self._refresh_decision(held, r)
        elif act in ("ADD", "TRIM", "SELL"):
            if not held:
                raise Reject("NOT_HELD", f"{t} is not held")
            if held["type"] != ptype:
                raise Reject("LABEL_FIXED", f"{t} is held as {held['type']}, request says {ptype}")
            q = self.quote(t, r.get("fill_date"))
            if r.get("fill_date") and q["date"] != r["fill_date"]:
                raise Reject("SCHEMA", f"no daily close for {t} on fill_date {r['fill_date']}")
            pv = self.pv(s)
            cur = held["market_value_usd"]
            if act == "SELL":
                rows.append(self._execute(s, t, ptype, "SELL", held["shares"], q, r["reason"]))
            else:
                if r["conviction"] == 1 and act == "ADD":
                    raise Reject("CONVICTION_NO_POSITION", "conviction 1 means no position; use SELL")
                if act == "ADD":
                    self._min_conviction(r)
                if ptype == "CORE":
                    target_pct = r.get("target_weight_pct") if act == "TRIM" and r.get("target_weight_pct") is not None \
                        else self.core_size(r["conviction"], t, s, for_trim=act == "TRIM")
                    full_pct = target_pct
                    if act == "ADD" and r.get("cap_pct") is not None:  # a funding-queue top-up step (2026-10-19)
                        target_pct = min(target_pct, float(r["cap_pct"]))
                    room, mates = self.cluster_room(t, s) if act == "ADD" else (None, [])
                    if room is not None and room < target_pct:  # V2 cluster cap: an ADD stops at the cluster's room
                        if room <= cur / pv * 100:
                            raise Reject("CLUSTER_MAX", f"{t} is already {cur / pv * 100:.2f}% and its cluster "
                                                        f"({', '.join(m for m, _ in mates)}) is at the "
                                                        f"{self.cfg['portfolio']['cluster_cap_pct']:g}% cap")
                        target_pct = room
                else:
                    target_pct = r.get("target_weight_pct")
                    if target_pct is None:
                        raise Reject("SCHEMA", "tactical ADD/TRIM needs target_weight_pct")
                delta = (target_pct / 100 * pv - cur) / q["price_usd"]
                if act == "ADD":
                    n = math.floor(delta) if ptype == "CORE" else self.capped_shares(target_pct, pv, cur, q)
                    if n < 1:
                        raise Reject("CORE_SIZE" if ptype == "CORE" else "TACTICAL_SIZE",
                                     f"ADD to {target_pct}% does not increase the position (now {cur / pv * 100:.2f}%)")
                    note = self._timing_note(t) if ptype == "CORE" and r.get("cap_pct") is None else ""
                    rows.append(self._execute(s, t, ptype, "ADD", n, q, r["reason"] + note))
                    held = s["holdings"][t]
                    held["conviction"] = r["conviction"]
                    if ptype == "CORE":
                        held["target_pct"] = full_pct
                else:
                    n = round(-delta)  # nearest share to the target weight
                    if n < 1:
                        raise Reject("CORE_SIZE" if ptype == "CORE" else "TACTICAL_SIZE",
                                     f"TRIM to {target_pct}% does not reduce the position (now {cur / pv * 100:.2f}%)")
                    if n >= held["shares"]:
                        raise Reject("SCHEMA", "TRIM would close the position; use SELL")
                    rows.append(self._execute(s, t, ptype, "TRIM", n, q, r["reason"]))
                    s["holdings"][t]["conviction"] = r["conviction"]
                    if ptype == "CORE":
                        s["holdings"][t]["target_pct"] = target_pct
                if t in s["holdings"]:
                    self._refresh_decision(s["holdings"][t], r)
        return rows

    def _refresh_decision(self, h: dict, r: dict):
        """A re-initiation (HOLD/ADD/TRIM) replaces a CORE holding's thesis, triggers and conviction, so a
        fired trigger is not re-evaluated every week. Tactical exit plans are never changed."""
        if not r.get("triggers") and not r.get("thesis"):
            return
        if h["type"] == "CORE":
            if r.get("triggers") is not None:
                self._core_entry_fields(r)
                h["triggers"] = r["triggers"]
            if r.get("thesis"):
                h["thesis"] = r["thesis"]
        h["conviction"] = r.get("conviction", h["conviction"])
        if r.get("research_note"):
            h["research_note"] = r["research_note"]
        h["last_decision"] = {"date": self.today, "action": r["action"], "conviction": h["conviction"]}

    def _min_conviction(self, r):
        m = int(self.cfg["core"].get("min_buy_conviction", 2))
        if r["conviction"] < m:
            raise Reject("CONVICTION_TOO_LOW", f"conviction {r['conviction']} is below the minimum {m} to buy/add "
                                               "(owner rule: only high-conviction positions)")

    def _core_entry_fields(self, r):
        trig = r.get("triggers") or []
        if not 2 <= len(trig) <= 4:
            raise Reject("CORE_TRIGGERS", "a CORE entry needs 2-4 measurable invalidation triggers")
        for x in trig:
            prob = core_trigger_problem(x if isinstance(x, dict) else {"text": str(x)})
            if prob:
                raise Reject("CORE_TRIGGERS", f"core triggers must be thesis-only ({prob})")
        if not r.get("thesis"):
            raise Reject("SCHEMA", "missing 'thesis'")

    def _tactical_entry_fields(self, r, q) -> float:
        tc = self.cfg["tactical"]
        ep = dict(r.get("exit_plan") or {})
        if ep.get("target") is None:
            raise Reject("TACTICAL_EXIT_PLAN", "tactical entry needs exit_plan.target")
        if ep.get("stop") is None:  # owner rule 2026-10-08: a volatility-based stop is part of every plan
            raise Reject("TACTICAL_EXIT_PLAN", "tactical entry needs exit_plan.stop (volatility-based, see setups.py)")
        if not ep.get("time_limit"):
            ep["time_limit"] = _add_months(self.today, tc["default_time_limit_months"])
        max_limit = _add_months(self.today, tc["default_time_limit_months"])
        if not ep["stop"] < q["close"] < ep["target"]:
            raise Reject("TACTICAL_EXIT_PLAN",
                         f"need stop < last close < target (stop {ep['stop']}, close {q['close']}, target {ep['target']})")
        if not self.today < ep["time_limit"] <= max_limit:
            raise Reject("TACTICAL_EXIT_PLAN", f"time_limit must be after today and on/before {max_limit}")
        if not r.get("thesis"):
            raise Reject("SCHEMA", "missing 'thesis' (catalyst)")
        # reward:risk from the entry price (last close at decision; the OPEN when a next-open order fills)
        rr = (ep["target"] - q["close"]) / (q["close"] - ep["stop"])
        if rr < tc["min_reward_risk"] - 1e-9:
            raise Reject("TACTICAL_REWARD_RISK", f"reward:risk {rr:.2f} at {q['close']} (target {ep['target']}, "
                                                 f"stop {ep['stop']}) is below {tc['min_reward_risk']}")
        r["exit_plan"] = ep
        w = r.get("target_weight_pct", tc["max_position_pct"])
        if not 0 < w <= tc["max_position_pct"]:
            raise Reject("TACTICAL_POSITION_MAX", f"tactical size {w}% exceeds {tc['max_position_pct']}%")
        # risk-based size: a stop-out costs about risk_per_trade_pct of the portfolio
        risk_w = tc["risk_per_trade_pct"] / ((q["close"] - ep["stop"]) / q["close"])
        return float(min(w, risk_w))

    def _new_holding(self, t, ptype, r, q) -> dict:
        return {"type": ptype, "shares": 0, "currency": q["currency"], "sector": self.mkt.sector(t),
                "reporting_currency": self.mkt.reporting_currency(t),
                "cost_basis_usd": 0.0, "conviction": r["conviction"], "thesis": r.get("thesis", ""),
                "triggers": r.get("triggers") if ptype == "CORE" else None,
                "exit_plan": r.get("exit_plan") if ptype == "TACTICAL" else None,
                "entry_date": self.today, "entry_price": q["close"], "entry_close_date": q["date"],
                "entry_url": q["url"], "research_note": r.get("research_note", ""),
                "last_close": q["close"], "last_close_date": q["date"], "last_price_usd": q["price_usd"],
                "market_value_usd": 0.0}

    def _convert(self, s, t, r, q) -> dict:
        """Tactical -> core via full core initiation: a NEW entry decision. No costs."""
        h = s["holdings"][t]
        mv = h["market_value_usd"]
        s["flows"]["TACTICAL"]["out"] += mv
        s["flows"]["CORE"]["in"] += mv
        h.update(type="CORE", conviction=r["conviction"], thesis=r["thesis"], triggers=r["triggers"], exit_plan=None,
                 entry_date=self.today, entry_price=q["close"], entry_close_date=q["date"], entry_url=q["url"],
                 research_note=r["research_note"], converted_from="TACTICAL")
        return {"date": self.today, "ticker": t, "type": "CORE", "side": "CONVERT", "shares": h["shares"],
                "fill_price": q["close"], "currency": q["currency"], "fill_close_date": q["date"], "gross_usd": mv,
                "spread_usd": 0, "fx_fee_usd": 0, "costs_usd": 0, "cash_change_usd": 0,
                "source_url": q["url"], "reason": "core re-initiation of tactical holding: " + r["reason"]}

    # ---- portfolio-level limits checked AFTER a trade on the working state
    def limit_breaches(self, s, r) -> list[tuple[str, str]]:
        p, tc, cc = self.cfg["portfolio"], self.cfg["tactical"], self.cfg["core"]
        tt = totals(s)
        pv = tt["total"]
        out = []
        if tt["cash"] / pv * 100 < p["min_cash_pct"] - 1e-9:
            out.append(("CASH_MIN", f"cash would be {tt['cash'] / pv * 100:.2f}% (< {p['min_cash_pct']}%)"))
        res = self.reserve["pct"]
        if r.get("replaces") and r.get("_cash_before_pct") is not None:  # 2026-11-08: a swap spends no reserve
            res = min(res, r["_cash_before_pct"])  # if it leaves cash no lower than it found it
        if r["action"] in ("BUY", "ADD") and r.get("position_type") == "TACTICAL" and self.cfg.get(
                "cash_strategy", {}).get("mode") == "residual":
            res += self.core_topup_reserve_pct(s)  # core top-ups claim the cash first (V2.3 waterfall)
        if r["action"] in ("BUY", "ADD") and res > 0 and tt["cash"] / pv * 100 < res - 1e-9:
            out.append(("CASH_RESERVE", f"cash would be {tt['cash'] / pv * 100:.2f}%, below the {res:g}% reserve "
                                        f"({self.reserve['regime']} regime)"))
        if tt["n"] > p["max_holdings"]:
            out.append(("MAX_HOLDINGS", f"{tt['n']} holdings (> {p['max_holdings']})"))
        if tt["tactical"] / pv * 100 > tc["max_sleeve_pct"] + 1e-9:
            out.append(("TACTICAL_SLEEVE_MAX", f"tactical sleeve {tt['tactical'] / pv * 100:.2f}% (> {tc['max_sleeve_pct']}%)"))
        h = s["holdings"].get(r["ticker"])
        if h and r["action"] in ("BUY", "ADD"):
            sec = tt["sectors"][h["sector"]] / pv * 100
            if sec > p["max_sector_pct"] + 1e-9:
                out.append(("SECTOR_MAX", f"{h['sector']} would be {sec:.2f}% (> {p['max_sector_pct']}%)"))
            from risk import cluster_settings
            ccap, cthr, cdays = cluster_settings(self.cfg)
            if ccap:  # owner request 2026-11-15 (V2): names that move together are one exposure, capped combined
                mates = self.correlator.cluster(r["ticker"], s)
                cw = (h["market_value_usd"] + sum(s["holdings"][t]["market_value_usd"] for t, _ in mates)) / pv * 100
                if mates and cw > ccap + 1e-9:
                    room = max(0.0, ccap - sum(s["holdings"][t]["market_value_usd"] for t, _ in mates) / pv * 100)
                    out.append(("CLUSTER_MAX", f"{r['ticker']} with {', '.join(f'{t} {x:.2f}' for t, x in mates)} "
                                               f"(daily-return correlation >= {cthr} over {cdays} sessions) would be "
                                               f"{cw:.2f}% (> {ccap:g}%); room for {r['ticker']}: {room:.1f}%"))
            ccy = h.get("reporting_currency") or self.mkt.reporting_currency(r["ticker"])
            for g in p.get("country_group_caps", []):  # owner-approved 2026-10-19: e.g. China/HK combined
                if ccy in g["currencies"]:
                    gw = sum(x["market_value_usd"] for t, x in s["holdings"].items()
                             if (x.get("reporting_currency") or self.mkt.reporting_currency(t)) in g["currencies"]) / pv * 100
                    if gw > g["max_pct"] + 1e-9:
                        out.append(("COUNTRY_MAX", f"{g['name']} exposure would be {gw:.2f}% (> {g['max_pct']}%)"))
            w = h["market_value_usd"] / pv * 100
            if h["type"] == "TACTICAL" and w > tc["max_position_pct"] + 1e-9:
                out.append(("TACTICAL_POSITION_MAX", f"{w:.2f}% (> {tc['max_position_pct']}%)"))
            entry_cap = cc.get("max_entry_pct", cc["trim_above_pct"])  # a BUY/ADD never takes a core past the entry cap
            if h["type"] == "CORE" and w > entry_cap + 1e-9:
                out.append(("CORE_POSITION_MAX", f"{w:.2f}% (> {entry_cap}%)"))
        return out

    def _reject(self, r, rule, detail, breaches=None):
        """`breaches` (the limit codes behind a REPLACEMENT_REQUIRED) is kept in memory for the funding queue;
        it isn't a rejections.csv column."""
        self.rejections.append({"date": self.today, "ticker": r.get("ticker", ""), "action": r.get("action", ""),
                                "type": r.get("position_type", ""), "rule": rule, "detail": detail,
                                **({"breaches": breaches} if breaches else {})})

    def process(self, requests: list[dict]):
        order = {"SELL": 0, "TRIM": 1, "ADD": 2, "BUY": 3}
        for r in sorted(requests, key=lambda r: order.get(r.get("action"), 9)):
            r = copy.deepcopy(r)
            try:
                self._schema(r)
                work = copy.deepcopy(self.s)
                rows = []
                if r["action"] == "BUY" and r.get("replaces"):
                    rep = r["replaces"]
                    if rep not in work["holdings"] or rep == r["ticker"]:
                        raise Reject("REPLACEMENT_INVALID", f"replaced holding {rep} is not held")
                    if not r.get("replacement_reason"):
                        raise Reject("REPLACEMENT_INVALID", "replacement_reason missing (why the new idea is better)")
                    rh = work["holdings"][rep]
                    bar = int(self.cfg["core"]["min_buy_conviction"])
                    if rh["type"] == "CORE" and int(rh.get("conviction") or 0) >= bar:  # 2026-12-13 (SHA:603939)
                        import funding_queue
                        ok, why = funding_queue.swap_edge(r["ticker"], rep, self.today, self.quote(r["ticker"])["close"],
                                                          self.quote(rep)["close"], self.cfg)
                        if not ok:
                            raise Reject("REPLACEMENT_INVALID", f"{rep} is still conviction {rh.get('conviction')}: {why}")
                    t0 = totals(work)
                    r["_cash_before_pct"] = t0["cash"] / t0["total"] * 100 if t0["total"] else None
                    rows.append(self._execute(work, rep, rh["type"], "SELL", rh["shares"], self.quote(rep),
                                              f"replaced by {r['ticker']}: {r['replacement_reason']}"))
                rows += self._apply(work, r)
                breaches = self.limit_breaches(work, r)
                if breaches:
                    if r["action"] == "BUY" and not r.get("replaces") and any(
                            b[0] in ("CASH_MIN", "CASH_RESERVE", "MAX_HOLDINGS", "TACTICAL_SLEEVE_MAX", "SECTOR_MAX",
                                     "COUNTRY_MAX", "CLUSTER_MAX")
                            for b in breaches):
                        raise Reject("REPLACEMENT_REQUIRED", "BUY would breach " + "; ".join(d for _, d in breaches)
                                     + " -- name the holding it replaces and why the new idea is better",
                                     [b[0] for b in breaches])
                    raise Reject(breaches[0][0], "; ".join(d for _, d in breaches), [b[0] for b in breaches])
            except Reject as e:
                self._reject(r, e.rule, e.detail, e.breaches)
                continue
            self.s.clear()
            self.s.update(work)
            self.ledger += rows
            self.applied.append(r)
            self.applied_rows.append((r, rows))

    def update_baseline(self):
        """Baseline = the first week's picks held unchanged. Trades in the first 7 days
        after inception are mirrored into it, then it is frozen."""
        if not self.applied and self.s.get("baseline") is None:
            return
        if self.s.get("inception_date") is None:
            self.s["inception_date"] = self.today
        b = self.s.get("baseline")
        freeze_after = _add_days(self.s["inception_date"], 7)
        if b is None or (self.today < freeze_after and self.ledger):
            self.s["baseline"] = {"start": self.s["inception_date"], "frozen_from": freeze_after,
                                  "cash_usd": self.s["cash_usd"],
                                  "holdings": {t: {"shares": h["shares"]} for t, h in self.s["holdings"].items()}}


def _add_months(iso: str, months: int) -> str:
    d = dt.date.fromisoformat(iso)
    y, m = divmod(d.month - 1 + months, 12)
    for day in (d.day, 30, 29, 28):
        try:
            return dt.date(d.year + y, m + 1, day).isoformat()
        except ValueError:
            continue
    raise ValueError(iso)


def _add_days(iso: str, days: int) -> str:
    return (dt.date.fromisoformat(iso) + dt.timedelta(days=days)).isoformat()


# --------------------------------------------------------------------------- CLI
def target_warnings(state: dict, cfg: dict) -> list[str]:
    """Targets that are reported, not enforced by rejection (they can't hold while building up)."""
    p, tt = cfg["portfolio"], totals(state)
    out = []
    if tt["n"] < p["min_holdings"]:
        out.append(f"holdings {tt['n']} below target minimum {p['min_holdings']}")
    if tt["total"]:
        res = current_reserve(cfg, dt.date.today().isoformat())
        out.append(f"cash {tt['cash'] / tt['total'] * 100:.1f}% vs a {res['pct']:g}% reserve ({res['regime']} regime"
                   + (f", dip release x{res['dip_multiplier']:g}" if res["dip_multiplier"] < 1 else "") + ")")
    for t, h in state["holdings"].items():
        w = h["market_value_usd"] / tt["total"] * 100
        if h["type"] == "CORE" and w > cfg["core"]["trim_above_pct"]:
            out.append(f"{t} core weight {w:.1f}% above {cfg['core']['trim_above_pct']}% -> TRIM due")
    return out


def corr_warnings(requests, state: dict, mkt, cfg: dict) -> list[str]:
    """Inform-only: a new core BUY that moves closely with a current holding (scripts/risk.py). Never rejects."""
    out = []
    try:
        from risk import Correlator
        c = Correlator(mkt, cfg)
        for r in requests or []:
            if r.get("action") == "BUY" and r.get("position_type") == "CORE" and r.get("ticker") not in state["holdings"]:
                w = c.warning(r["ticker"], state)
                if w:
                    out.append(w)
    except Exception as e:  # a warning must never stop a trade
        out.append(f"correlation check unavailable: {e}")
    return out


def investable() -> dict:
    """Tickers a BUY may target: the universe (S&P 500, FTSE 100, All-World proxy) plus the watchlist."""
    names = dict(read_watchlist())
    uni = ROOT / "universe" / "universe.csv"
    if uni.exists():
        names.update({r["ticker"]: None for r in read_csv(uni)})
    return names


def run_submit(requests, state_path, mkt, cfg, watch, today, dry_run=False, port_dir=PORT) -> dict:
    state = load_state(state_path, cfg)
    if not read_csv(port_dir / "valuations.csv") and not dry_run:
        append_csv(port_dir / "valuations.csv", VAL_COLS, [valuation_row(state, mkt, "inception")])
    mark(state, mkt)
    cash_before = state["cash_usd"]
    eng = Engine(state, mkt, cfg, watch, today)
    eng.process(requests)
    eng.update_baseline()
    summary = {"cash_before_usd": cash_before, "cash_after_usd": state["cash_usd"],
               "applied": [{k: r.get(k, "") for k in ("side", "ticker", "type", "shares", "fill_price", "currency",
                                                     "fill_close_date", "gross_usd", "costs_usd", "cash_change_usd",
                                                     "reason")}
                           for r in eng.ledger],
               "rejected": eng.rejections,
               "warnings": target_warnings(state, cfg) + corr_warnings(requests, state, mkt, cfg)}
    if not dry_run:
        append_csv(port_dir / "rejections.csv", REJECT_COLS, eng.rejections)
        if eng.applied:  # nothing applied -> state.json, ledger and valuations are left byte-for-byte untouched
            atomic_write(state_path, json.dumps(state, indent=1, sort_keys=True))
            append_csv(port_dir / "ledger.csv", LEDGER_COLS, eng.ledger)
            append_csv(port_dir / "valuations.csv", VAL_COLS, [valuation_row(state, mkt, "post")])
    return summary


def size_down_requests(state: dict, eng, cfg: dict, only=None) -> list[dict]:
    """Owner request 2026-11-08: a CORE holding whose conviction is below the buy bar (`min_buy_conviction`) is held
    at no more than its conviction size (vol-scaled, as a new buy at that conviction would be). Above it by more
    than `[core].downgrade_trim_gap_pp` -> a TRIM to that size; a conviction with size 0 -> SELL. Holdings at the
    buy bar or above keep their size (winners may run to `trim_above_pct`)."""
    c, out = cfg["core"], []
    bar, gap = int(c["min_buy_conviction"]), float(c.get("downgrade_trim_gap_pp", 1.0))
    pv = eng.pv(state)
    for t, h in state["holdings"].items():
        conv = h.get("conviction")
        if h["type"] != "CORE" or conv is None or conv >= bar or (only is not None and t not in only) or not pv:
            continue
        w = h["market_value_usd"] / pv * 100
        base = float(c["conviction_size_pct"][str(conv)])
        size = eng.core_size(conv, t, state, for_trim=True) if base else 0.0
        if w <= size + gap:
            continue
        why = (f"conviction {conv} sizing: below the buy bar ({bar}), so held at no more than its conviction size "
               f"{size:.1f}% (now {w:.1f}%)")
        out.append({"ticker": t, "position_type": "CORE", "conviction": conv, "reason": why,
                    **({"action": "TRIM", "target_weight_pct": round(size, 2)} if size > 0 else {"action": "SELL"})})
    return out


def apply_holds(requests, state_path, mkt, cfg, watch, today, dry_run=False, port_dir=PORT) -> tuple[list, dict]:
    """HOLD requests record a re-initiation's refreshed thesis, triggers and conviction. No trade and no price is
    involved, so they apply at once, whatever the market hours (2026-10-17: they used to wait in the order queue
    with the trades). Returns (the other requests, summary)."""
    holds = [r for r in requests if r.get("action") == "HOLD"]
    rest = [r for r in requests if r.get("action") != "HOLD"]
    if not holds:
        return rest, {"applied": [], "rejected": []}
    state = load_state(state_path, cfg)
    before = {t: h.get("conviction") for t, h in state["holdings"].items()}
    eng = Engine(state, mkt, cfg, watch, today)
    eng.process(holds)
    if not dry_run:
        append_csv(port_dir / "rejections.csv", REJECT_COLS, eng.rejections)
        if eng.applied:
            atomic_write(state_path, json.dumps(state, indent=1, sort_keys=True))
    # a downgrade below the buy bar resizes the holding to its new conviction size, as a trade with this run
    down = {r["ticker"] for r in eng.applied
            if (r.get("conviction") or 99) < (before.get(r["ticker"]) or 0)}
    rest += [q for q in size_down_requests(state, eng, cfg, only=down) if q["ticker"] not in {x["ticker"] for x in rest}]
    return rest, {"applied": [{"side": "HOLD", "ticker": r["ticker"], "type": r["position_type"], "shares": 0,
                               "reason": r.get("reason", "")} for r in eng.applied],
                  "rejected": eng.rejections}


def first_eligible_open(order: dict, ticker: str, cfg: dict) -> str:
    """Earliest session date whose OPEN comes after the decision. With the order's `placed_at` (UTC) and the
    exchange's opening time ([fills].open_times, local time + timezone; daylight saving via zoneinfo), a
    decision made before that day's open may fill at it. Otherwise (old orders, unknown exchange) the safe
    default: the first session after the placing date."""
    from zoneinfo import ZoneInfo
    spec = cfg.get("fills", {}).get("open_times", {}).get(Ticker(ticker).exchange or "US")
    if not order.get("placed_at") or not spec:
        return (dt.date.fromisoformat(order["placed"]) + dt.timedelta(days=1)).isoformat()
    tzname, hhmm = spec.split()
    tz = ZoneInfo(tzname)
    at = dt.datetime.fromisoformat(order["placed_at"]).astimezone(tz)
    h, m = map(int, hhmm.split(":"))
    opens = dt.datetime.combine(at.date(), dt.time(h, m), tzinfo=tz)
    return (at.date() if at < opens else at.date() + dt.timedelta(days=1)).isoformat()


def _exchange_tz(ticker: str, cfg: dict, key: str):
    from zoneinfo import ZoneInfo
    spec = cfg.get("fills", {}).get(key, {}).get(Ticker(ticker).exchange or "US")
    if not spec:
        return None, None
    tzname, hhmm = spec.split()
    h, m = map(int, hhmm.split(":"))
    return ZoneInfo(tzname), dt.time(h, m)


def market_open_now(ticker: str, cfg: dict, now: dt.datetime) -> bool:
    """Weekday and between the exchange's [fills].open_times and close_times (local time). Holidays are
    caught by live-quote freshness (no bar today -> no fill)."""
    tz, opens = _exchange_tz(ticker, cfg, "open_times")
    tz2, closes = _exchange_tz(ticker, cfg, "close_times")
    if not tz or not tz2:
        return False
    local = now.astimezone(tz)
    return local.weekday() < 5 and opens <= local.time() < closes


def live_fresh(q: dict | None, ticker: str, cfg: dict, now: dt.datetime) -> bool:
    """A live quote traded today (exchange-local) within [fills].live_max_age_min of `now`."""
    if not q or not q.get("time"):
        return False
    tz, _ = _exchange_tz(ticker, cfg, "open_times")
    t = dt.datetime.fromisoformat(q["time"])
    age = (now - t).total_seconds() / 60
    return q["date"] == now.astimezone(tz).date().isoformat() and -1 <= age <= cfg["fills"].get("live_max_age_min", 15)


def fill_now(state_path, mkt, cfg, watch, ids=None, now: dt.datetime | None = None, dry_run=False,
             port_dir=PORT) -> dict:
    """Owner rule 2026-10-09: a pending order whose market is open NOW fills at once at the live price
    (re-checking every rule at that price, like fill_pending). Orders whose market is closed, or with no fresh
    live price, stay pending for the next open. `ids` limits it to those orders (submit --at-market)."""
    now = now or dt.datetime.now(dt.timezone.utc)
    state = load_state(state_path, cfg)
    pending = state.get("pending", [])
    out = {"applied": [], "rejected": [], "still_pending": []}
    if not pending:
        return out
    mark(state, mkt)
    ledger, rejections, remaining = [], [], []
    rank = {"SELL": 0, "TRIM": 1, "HOLD": 1, "ADD": 2, "BUY": 3}
    for o in sorted(pending, key=lambda o: (o["placed"], rank.get(o["request"]["action"], 9))):
        r = o["request"]
        tickers = [r["ticker"]] + ([r["replaces"]] if r.get("replaces") else [])
        quotes = {}
        # an order whose first eligible open has already happened belongs to fill_pending (it fills at that open)
        opened = any(first_eligible_open(o, t, cfg) <= now.astimezone(_exchange_tz(t, cfg, "open_times")[0]).date().isoformat()
                     for t in tickers if _exchange_tz(t, cfg, "open_times")[0])
        if (ids is None or o["id"] in ids) and not opened and all(market_open_now(t, cfg, now) for t in tickers):
            quotes = {t: mkt.live_quote(t) for t in tickers}
        if not quotes or not all(live_fresh(q, t, cfg, now) for t, q in quotes.items()):
            remaining.append(o)
            out["still_pending"].append(o["id"])
            continue
        fill_day = max(q["date"] for q in quotes.values())
        eng = Engine(state, mkt, cfg, watch, fill_day)
        eng.override = quotes
        eng.process([r])
        for row in eng.ledger:
            q = quotes.get(row["ticker"], {})
            row["reason"] = (f"{row['reason']} [order {o['id']} filled at the live price {q.get('close')} "
                             f"{q.get('currency', '')} at {str(q.get('time', ''))[11:16]} exchange time; {q.get('source', '')}]")
        for rej in eng.rejections:
            rej["detail"] = f"at the live price on {fill_day}: {rej['detail']}"
        eng.update_baseline()
        ledger += eng.ledger
        rejections += eng.rejections
    state["pending"] = remaining
    mark(state, mkt)
    out["applied"] = [{k: r.get(k, "") for k in ("side", "ticker", "type", "shares", "fill_price", "currency",
                                                 "fill_close_date", "gross_usd", "costs_usd", "cash_change_usd", "reason")}
                      for r in ledger]
    out["rejected"] = rejections
    if not dry_run:
        append_csv(port_dir / "rejections.csv", REJECT_COLS, rejections)
        if ledger or rejections:
            atomic_write(state_path, json.dumps(state, indent=1, sort_keys=True))
        if ledger:
            append_csv(port_dir / "ledger.csv", LEDGER_COLS, ledger)
            append_csv(port_dir / "valuations.csv", VAL_COLS, [valuation_row(state, mkt, "post")])
    return out


def place_orders(requests, state_path, mkt, cfg, watch, today, dry_run=False, port_dir=PORT,
                 now: dt.datetime | None = None) -> dict:
    """Owner rule: decided trades fill at the NEXT OPEN. Validate every rule now (on a copy, at the latest
    close) and queue the valid requests as pending orders; nothing is bought or sold yet."""
    state = load_state(state_path, cfg)
    mark(state, mkt)
    work = copy.deepcopy(state)
    eng = Engine(work, mkt, cfg, watch, today)
    # orders already waiting for their open have claimed their cash: apply them to the working copy first,
    # so the new requests are checked against what will really be left (cash floor, reserve, sector caps)
    eng.process([copy.deepcopy(o["request"]) for o in state.get("pending", [])])
    for r in requests:  # a holding a waiting order already sells (2026-12-21, HKG:2096 / RICHTER): use that sale's cash
        if r.get("replaces") in state["holdings"] and r["replaces"] not in work["holdings"]:
            r.pop("replaces")
            r.pop("replacement_reason", None)
    k_rows, k_rej = len(eng.applied_rows), len(eng.rejections)
    eng.process(requests)
    eng.rejections = eng.rejections[k_rej:]
    n0 = len(state.get("pending", []))
    orders = []
    for i, (r, rows) in enumerate(eng.applied_rows[k_rows:]):
        main_rows = [x for x in rows if x["ticker"] == r["ticker"]] or rows or [{}]
        last = main_rows[-1]
        orders.append({"id": f"{today}-{n0 + i + 1}", "placed": today, "request": r,
                       **({"placed_at": now.astimezone(dt.timezone.utc).isoformat(timespec="seconds")} if now else {}),
                       "estimate": {"side": last.get("side", r["action"]), "shares": last.get("shares", 0),
                                    "price": last.get("fill_price"), "currency": last.get("currency"),
                                    "close_date": last.get("fill_close_date"), "usd": last.get("gross_usd")}})
    summary = {"mode": "next_open",
               "placed": [{"id": o["id"], "ticker": o["request"]["ticker"], "action": o["request"]["action"],
                           "type": o["request"]["position_type"], **{f"est_{k}": v for k, v in o["estimate"].items()},
                           "replaces": o["request"].get("replaces"), "reason": o["request"].get("reason", "")}
                          for o in orders],
               "applied": [], "rejected": eng.rejections,
               "warnings": target_warnings(state, cfg) + corr_warnings(requests, state, mkt, cfg)}
    if not dry_run:
        append_csv(port_dir / "rejections.csv", REJECT_COLS, eng.rejections)
        import funding_queue  # a BUY stopped only by the cash reserve waits for room (2026-10-18)
        queued = funding_queue.enqueue(state, eng.rejections, requests, eng.quote, cfg, today, port_dir)
        if orders:
            state.setdefault("pending", []).extend(orders)
            queued |= funding_queue.drop_ordered(state, {o["request"]["ticker"] for o in orders
                                                         if not o["request"].get("funding_stage")}, today, port_dir)
        if orders or queued:
            atomic_write(state_path, json.dumps(state, indent=1, sort_keys=True))
    return summary


def price_check(mkt, ticker: str, q: dict, cfg: dict) -> str:
    """Ledger note on the fill price's source; a Yahoo open is cross-checked against stockanalysis.com's
    open for the same day when that page already shows it (>cross_check_pct apart -> '!! PRICE CHECK')."""
    src = q.get("source", "stockanalysis")
    if src != "yfinance":
        return f"; open from {src}"
    sa = mkt.stockanalysis_open(ticker, q["date"])
    if sa is None:
        return "; open from yfinance (stockanalysis.com shows no open for that day yet)"
    diff = abs(q["close"] / sa - 1) * 100
    lim = float((cfg.get("prices") or {}).get("cross_check_pct", 1.0))
    flag = f" !! PRICE CHECK: {diff:.2f}% apart (> {lim:g}%)" if diff > lim else ""
    return f"; open {q['close']:g} from yfinance, stockanalysis.com {sa:g}{flag}"


def fill_pending(state_path, mkt, cfg, watch, dry_run=False, port_dir=PORT, max_wait_days: int = 14) -> dict:
    """Fill each pending order at the first OPEN after its decision (`first_eligible_open`),
    re-checking every rule at that price. Orders whose open hasn't happened yet stay pending; orders
    older than `max_wait_days` expire. Tactical orders that open beyond their stop/target are rejected."""
    state = load_state(state_path, cfg)
    pending = state.get("pending", [])
    out = {"applied": [], "rejected": [], "still_pending": [], "expired": []}
    if not pending:
        return out
    mark(state, mkt)
    ledger, rejections, remaining = [], [], []
    rank = {"SELL": 0, "TRIM": 1, "HOLD": 1, "ADD": 2, "BUY": 3}
    for o in sorted(pending, key=lambda o: (o["placed"], rank.get(o["request"]["action"], 9))):
        r = o["request"]
        tickers = [r["ticker"]] + ([r["replaces"]] if r.get("replaces") else [])
        # never an open from before the decision (look-ahead)
        quotes = {t: mkt.open_quote(t, first_eligible_open(o, t, cfg)) for t in tickers}
        if any(q is None for q in quotes.values()):
            age = (dt.date.fromisoformat(mkt.asof) - dt.date.fromisoformat(o["placed"])).days
            if age > max_wait_days:
                rejections.append({"date": mkt.asof, "ticker": r["ticker"], "action": r["action"],
                                   "type": r["position_type"], "rule": "ORDER_EXPIRED",
                                   "detail": f"no opening price within {max_wait_days} days of {o['placed']}"})
                out["expired"].append(o["id"])
            else:
                remaining.append(o)
                out["still_pending"].append(o["id"])
            continue
        fill_day = max(q["date"] for q in quotes.values())
        eng = Engine(state, mkt, cfg, watch, fill_day)
        eng.override = quotes
        eng.process([r])
        for row in eng.ledger:
            q = quotes.get(row["ticker"], {})
            row["reason"] = (f"{row['reason']} [order {o['id']} filled at the open of {row['fill_close_date']}"
                             f"{price_check(mkt, row['ticker'], q, cfg)}]")
        for rej in eng.rejections:
            rej["detail"] = f"at the open of {fill_day}: {rej['detail']}"
        if not dry_run:  # an order the open price pushed below the cash reserve waits for room (2026-10-18)
            import funding_queue
            funding_queue.enqueue(state, eng.rejections, [r], eng.quote, cfg, fill_day, port_dir)
        eng.update_baseline()
        ledger += eng.ledger
        rejections += eng.rejections
    state["pending"] = remaining
    mark(state, mkt)
    out["applied"] = [{k: r.get(k, "") for k in ("side", "ticker", "type", "shares", "fill_price", "currency",
                                                 "fill_close_date", "gross_usd", "costs_usd", "cash_change_usd", "reason")}
                      for r in ledger]
    out["rejected"] = rejections
    if not dry_run:
        append_csv(port_dir / "rejections.csv", REJECT_COLS, rejections)
        if ledger or rejections or len(remaining) != len(pending):
            atomic_write(state_path, json.dumps(state, indent=1, sort_keys=True))
        if ledger:
            append_csv(port_dir / "ledger.csv", LEDGER_COLS, ledger)
            append_csv(port_dir / "valuations.csv", VAL_COLS, [valuation_row(state, mkt, "post")])
    return out


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("cmd", choices=["submit", "fill-pending", "fill-now", "mark", "returns", "status", "stamp", "cancel"])
    ap.add_argument("--id", action="append", help="fill-now: only these pending order ids; cancel: the ids to cancel")
    ap.add_argument("--why", help="cancel: the reason, logged in rejections.csv")
    ap.add_argument("--at-market", action="store_true",
                    help="submit: validate, then fill at once at the live price where the market is open (else next open)")
    ap.add_argument("--at-next-open", action="store_true",
                    help="submit: validate now, queue as pending orders filled at the next open (owner rule for decided trades)")
    ap.add_argument("--save", help="submit: also write the JSON summary to this path")
    ap.add_argument("requests", nargs="?")
    ap.add_argument("--asof", default=dt.date.today().isoformat())
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--phase", default="pre", choices=["pre", "daily"], help="mark: valuation row label (daily = weekday re-pricing)")
    args = ap.parse_args(argv)
    cfg = load_config()
    from fetch_data import Fetcher

    # fills and re-pricing need today's prices, not a page cached before the market opened
    mkt = Market(Fetcher(cfg, refresh=args.cmd in ("fill-pending", "fill-now", "mark")), args.asof, cfg, price_provider(cfg))
    state_path = PORT / "state.json"
    try:
        if args.cmd == "submit":
            reqs = json.loads(Path(args.requests).read_text())
            hold_sp = state_path
            if args.dry_run and (args.at_market or args.at_next_open):
                import shutil
                import tempfile
                hold_sp = Path(tempfile.mkdtemp()) / "state.json"
                shutil.copy(state_path, hold_sp)
            if args.at_market or args.at_next_open:  # decision records apply now; only trades wait for an open
                reqs, holds = apply_holds(reqs, hold_sp, mkt, cfg, investable(), args.asof, args.dry_run,
                                          port_dir=hold_sp.parent if args.dry_run else PORT)
                if args.dry_run:
                    state_path = hold_sp
            if args.at_market:  # owner rule 2026-10-09: fill now where the market is open, else at the next open
                now = dt.datetime.now(dt.timezone.utc)
                if args.dry_run:  # validate + fill on a scratch copy so nothing real changes
                    import shutil
                    import tempfile
                    tmpd = Path(tempfile.mkdtemp())
                    shutil.copy(state_path, tmpd / "state.json")
                    sp, pd = tmpd / "state.json", tmpd
                else:
                    sp, pd = state_path, PORT
                out = place_orders(reqs, sp, mkt, cfg, investable(), args.asof, False, port_dir=pd, now=now)
                ids = [p["id"] for p in out["placed"]]
                fn = fill_now(sp, mkt, cfg, investable(), ids=ids, now=now, port_dir=pd)
                out.update(mode="at_market", applied=fn["applied"], rejected=out["rejected"] + fn["rejected"],
                           filled_now=[a["ticker"] for a in fn["applied"]],
                           queued_for_next_open=[p for p in out["placed"] if p["id"] in fn["still_pending"]])
            elif args.at_next_open:  # the decision time decides which open is the first one after it
                out = place_orders(reqs, state_path, mkt, cfg, investable(), args.asof, args.dry_run,
                                   now=dt.datetime.now(dt.timezone.utc))
            else:
                out = run_submit(reqs, state_path, mkt, cfg, investable(), args.asof, args.dry_run)
            if args.at_market or args.at_next_open:
                out["applied"] = holds["applied"] + out.get("applied", [])
                out["rejected"] = holds["rejected"] + out.get("rejected", [])
            out["dry_run"] = args.dry_run
            if args.save:
                Path(args.save).parent.mkdir(parents=True, exist_ok=True)
                Path(args.save).write_text(json.dumps(out, indent=1))
            print(json.dumps(out, indent=1))
        elif args.cmd == "fill-now":
            out = fill_now(state_path, mkt, cfg, investable(), ids=args.id or None, dry_run=args.dry_run)
            if args.save:
                Path(args.save).parent.mkdir(parents=True, exist_ok=True)
                Path(args.save).write_text(json.dumps(out, indent=1))
            print(json.dumps(out, indent=1))
        elif args.cmd == "fill-pending":
            out = fill_pending(state_path, mkt, cfg, investable(), args.dry_run)
            if args.save:
                Path(args.save).parent.mkdir(parents=True, exist_ok=True)
                Path(args.save).write_text(json.dumps(out, indent=1))
            print(json.dumps(out, indent=1))
        elif args.cmd == "cancel":  # owner 2026-12-13: withdraw a pending order before its open, logged as CANCELLED
            if not args.id or not args.why:
                raise DataError("portfolio/state.json", "cancel", "cancel needs --id and --why")
            state = load_state(state_path, cfg)
            gone = [o for o in state.get("pending", []) if o["id"] in args.id]
            if len(gone) != len(set(args.id)):
                raise DataError("portfolio/state.json", "cancel", f"no pending order with id {set(args.id) - {o['id'] for o in gone}}")
            state["pending"] = [o for o in state["pending"] if o["id"] not in args.id]
            if not args.dry_run:
                atomic_write(state_path, json.dumps(state, indent=1, sort_keys=True))
                append_csv(PORT / "rejections.csv", REJECT_COLS, [
                    {"date": args.asof, "ticker": o["request"]["ticker"], "action": o["request"]["action"],
                     "type": o["request"]["position_type"], "rule": "CANCELLED", "detail": f"order {o['id']}: {args.why}"}
                    for o in gone])
            print(json.dumps({"cancelled": [o["id"] for o in gone], "dry_run": args.dry_run}))
        elif args.cmd == "stamp":  # record the weekly scan date (end of a successful weekly run)
            state = load_state(state_path, cfg)
            state["last_scan"] = args.asof
            atomic_write(state_path, json.dumps(state, indent=1, sort_keys=True))
            print(f"last_scan = {args.asof}")
        elif args.cmd == "mark":
            state = load_state(state_path, cfg)
            if not read_csv(PORT / "valuations.csv"):
                append_csv(PORT / "valuations.csv", VAL_COLS, [valuation_row(state, mkt, "inception")])
            mark(state, mkt)
            # interest on cash through the last completed day (the day before asof), after that day's fills
            through = (dt.date.fromisoformat(args.asof) - dt.timedelta(days=1)).isoformat()
            irow = accrue_interest(state, through, cfg, read_csv(PORT / "ledger.csv"))
            atomic_write(state_path, json.dumps(state, indent=1, sort_keys=True))
            if irow:
                append_csv(PORT / "interest.csv", INTEREST_COLS, [irow])
            vals = read_csv(PORT / "valuations.csv")
            sdc = spy_div_cum(mkt, vals, mkt.quote(cfg["portfolio"]["benchmark"])["date"])
            record_valuation(PORT / "valuations.csv", valuation_row(state, mkt, args.phase, sdc))
            print(json.dumps({k: round(v, 2) if isinstance(v, float) else v for k, v in totals(state).items()}))
        elif args.cmd == "returns":
            print(format_returns(returns_table(read_csv(PORT / "valuations.csv"), args.asof)))
        elif args.cmd == "status":
            state = load_state(state_path, cfg)
            tt = totals(state)
            print(json.dumps({"total_usd": round(tt["total"], 2), "cash_pct": round(tt["cash"] / tt["total"] * 100, 2),
                              "holdings": {t: {"type": h["type"], "weight_pct": round(h["market_value_usd"] / tt["total"] * 100, 2),
                                               "sector": h["sector"]} for t, h in state["holdings"].items()},
                              "warnings": target_warnings(state, cfg)}, indent=1))
    except DataError as e:
        print(f"ERROR: {e}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
