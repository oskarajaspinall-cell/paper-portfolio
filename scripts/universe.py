"""Build the investable universe: universe/universe.csv

Sources (switch each on/off in CLAUDE.md [universe]; all stockanalysis.com except the two text files):
- S&P 500: https://stockanalysis.com/list/sp-500-stocks/ (full list, one page)
- FTSE 100: universe/ftse100.txt (pasted by the owner; update at each quarterly review)
- FTSE All-World (approximation): the largest primary-listed stocks worldwide by USD market cap from
  https://stockanalysis.com/list/biggest-companies/?page=N . The official FTSE constituent list is not
  freely available; this proxy keeps every input on stockanalysis.com.

- Custom: your own tickers in universe/custom.txt (stockanalysis.com format, e.g. AAPL, LON:SHEL, TYO:7203).

A stock is screenable only if it is a primary-listed common stock, its quote currency has a USD rate
(Yahoo's daily FX close since 2026-12-10, see fx_rate_ok), and it is not tagged `screen=no`.

Usage:
    python scripts/universe.py build [--allworld-size 8000]
"""
from __future__ import annotations

import argparse
import csv
import datetime as dt
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import BASE_URL, ROOT, DataError, load_config  # noqa: E402
from fetch_data import Fetcher, page_nodes, table_rows  # noqa: E402

UNIVERSE = ROOT / "universe" / "universe.csv"
COLS = ["ticker", "name", "country", "currency", "market_cap_usd", "indexes", "screen", "note"]
SP500_URL = BASE_URL + "/list/sp-500-stocks/"
BIGGEST_URL = BASE_URL + "/list/biggest-companies/"


def to_ticker(s: str) -> str:
    """stockanalysis list symbol -> our ticker: 'NVDA' -> 'NVDA', 'tyo/6857' -> 'TYO:6857', '!lon/HSBA' -> 'LON:HSBA'."""
    s = s.lstrip("!$")
    if "/" in s:
        ex, sym = s.split("/", 1)
        return f"{ex.upper()}:{sym}"
    return s.upper()


def list_rows(html: str, url: str) -> list[dict]:
    page = page_nodes(html, url)[-1]
    rows = table_rows(page.get("stockData"))
    if not isinstance(rows, list) or not rows:
        raise DataError(url, "stockData", "list table missing")
    for r in rows:
        if not r.get("s"):
            raise DataError(url, "stockData.s", f"row without symbol: {r}")
    return rows


def read_ftse100(path: Path) -> dict[str, dict]:
    out = {}
    for line in path.read_text().splitlines():
        code, _, comment = line.partition("#")
        parts = code.split()
        if not parts:
            continue
        out[parts[0]] = {"name": comment.strip(), "screen": "screen=no" not in parts[1:]}
    return out


# 2026-12-10: the global list stopped showing each stock's quote currency. A listed stock's currency defaults to its
# exchange's (from the 2026-12-10 universe; a handful of USD-quoted lines on LON/SGX/TSX/BVL get the local one, which
# only affects the screen's FX check: prices always come from the stock's own page).
EXCHANGE_CCY = {
    "ADX": "AED", "AIM": "GBX", "AMS": "EUR", "ASE": "JOD", "ASX": "AUD", "ATH": "EUR", "BAX": "BHD", "BCBA": "ARS",
    "BDB": "USD", "BIT": "EUR", "BKK": "THB", "BME": "EUR", "BMV": "MXN", "BOM": "INR", "BRVM": "XOF", "BSSE": "EUR",
    "BUD": "HUF", "BUL": "EUR", "BVB": "RON", "BVC": "COP", "BVL": "PEN", "BVMF": "BRL", "BVMT": "TND", "CBSE": "MAD",
    "CCSE": "VES", "CPH": "DKK", "CYS": "EUR", "DAR": "TZS", "DFM": "AED", "DSE": "BDT", "DUSE": "EUR", "EBR": "EUR",
    "EGX": "EGP", "ELI": "EUR", "EPA": "EUR", "ETR": "EUR", "FRA": "EUR", "GHSE": "GHS", "HAM": "EUR", "HEL": "EUR",
    "HKG": "HKD", "HNX": "VND", "HOSE": "VND", "ICE": "ISK", "IDX": "IDR", "ISE": "EUR", "IST": "TRY", "JSE": "ZAc",
    "KASE": "KZT", "KLSE": "MYR", "KOSDAQ": "KRW", "KRX": "KRW", "KWSE": "KWD", "LJSE": "EUR", "LON": "GBX",
    "LUX": "EUR", "MAL": "MWK", "MSE": "EUR", "MSM": "OMR", "NASE": "KES", "NGX": "NGN", "NSE": "INR", "NZE": "NZD",
    "OSL": "NOK", "OTC": "USD", "PRA": "CZK", "PSE": "PHP", "PSX": "PKR", "QSE": "QAR", "SGX": "SGD", "SHA": "CNY",
    "SHE": "CNY", "SNSE": "CLP", "STO": "SEK", "SWX": "CHF", "TADAWUL": "SAR", "TAL": "EUR", "TLV": "ILA", "TPE": "TWD",
    "TPEX": "TWD", "TSX": "CAD", "TSXV": "CAD", "TTSE": "TTD", "TYO": "JPY", "UGSE": "UGX", "VIE": "EUR", "VSE": "EUR",
    "WSE": "PLN", "ZMSE": "ZWG", "ZSE": "EUR"}


def list_currency(r: dict) -> str | None:
    if r.get("priceCurrency"):
        return r["priceCurrency"]
    t = to_ticker(r["s"])
    return EXCHANGE_CCY.get(t.split(":")[0]) if ":" in t else "USD"


def fx_rate_ok(ccy: str, asof: str) -> bool:
    """Is there a usable USD rate for `ccy`? Yahoo's daily FX close (prices.YahooPrices.fx)."""
    from prices import YahooPrices
    try:
        YahooPrices().fx(ccy, asof)
        return True
    except DataError:
        return False


def implied_fx(fetcher, needed: set[str] | None = None, max_pages: int = 60, asof: str | None = None) -> dict:
    """USD per quoted unit for each currency, implied by stockanalysis.com's own conversion on the
    global list page (each row shows `price` in its quote currency and `priceUSD`). Quote units are kept
    as the site writes them, so GBX/ZAc rates are per penny/cent. Pages are read until every `needed`
    currency is found (or all pages up to max_pages when needed is None)."""
    import statistics as st
    found: dict[str, list[float]] = {}
    urls: dict[str, str] = {}
    for page in range(1, max_pages + 1):
        url = BIGGEST_URL + (f"?page={page}" if page > 1 else "")
        rows = list_rows(fetcher.html(url), url)
        if not any("priceCurrency" in r for r in rows):
            break  # 2026-12-10: the list no longer shows local prices; nothing to imply a rate from
        for r in rows:
            if r.get("price") and r.get("priceUSD") and r.get("priceCurrency"):
                found.setdefault(r["priceCurrency"], []).append(r["priceUSD"] / r["price"])
                urls.setdefault(r["priceCurrency"], url)
        if needed is not None and needed <= set(found):
            break
    date = asof or dt.date.today().isoformat()
    return {c: {"rate": st.median(v), "date": date, "url": urls[c], "n": len(v)} for c, v in found.items()}


def fx_available(ccy: str, seen: set[str]) -> bool:
    return ccy == "USD" or ccy in seen


def build(fetcher, cfg: dict, allworld_size: int | None = None, ftse_path: Path | None = None,
          custom_path: Path | None = None, fx_ok=None) -> list[dict]:
    """Sources are switched on/off in CLAUDE.md [universe]; allworld_size overrides the config.
    fx_ok(ccy) -> bool: is there a USD rate (default: Yahoo's FX close, fx_rate_ok)."""
    today = dt.date.today().isoformat()
    fx_ok = fx_ok or (lambda c: fx_rate_ok(c, today))
    ucfg = cfg.get("universe", {})
    size = ucfg.get("allworld_size", 8000) if allworld_size is None else allworld_size
    ftse_path = ftse_path or ROOT / "universe" / "ftse100.txt"
    custom_path = custom_path or (ROOT / ucfg["custom_file"] if ucfg.get("custom_file") else None)
    uni: dict[str, dict] = {}

    def add(t, idx, **kw):
        row = uni.setdefault(t, {"ticker": t, "indexes": set(), "screen": True, "note": []})
        row["indexes"].add(idx)
        for k, v in kw.items():
            if v not in (None, "") and not row.get(k):
                row[k] = v
        return row

    if ucfg.get("sp500", True):
        for r in list_rows(fetcher.html(SP500_URL), SP500_URL):
            add(to_ticker(r["s"]), "SP500", name=r.get("n"), country="United States", currency="USD",
                market_cap_usd=r.get("marketCap"))

    page, kept = 1, 0
    while kept < size:
        url = BIGGEST_URL + (f"?page={page}" if page > 1 else "")
        html = fetcher.html(url)
        flt = (page_nodes(html, url)[-1].get("stockQuery") or {}).get("filters") or []
        if not {"isPrimaryListing-is-true", "subtype-is-stock"} <= set(flt):  # rows no longer say so themselves
            raise DataError(url, "stockQuery.filters", f"list not limited to primary-listed stocks: {flt}")
        rows = list_rows(html, url)
        for r in rows:
            if kept >= size:
                break
            kept += 1
            add(to_ticker(r["s"]), "ALLWORLD", name=r.get("n"), country=r.get("country"),
                currency=list_currency(r), market_cap_usd=r.get("marketCapUSD"))
        page += 1

    if ucfg.get("ftse100", True) and ftse_path.exists():
        for t, info in read_ftse100(ftse_path).items():
            row = add(t, "FTSE100", name=info["name"], country="United Kingdom")
            if not info["screen"]:
                row["screen"] = False
                row["note"].append("excluded from screen (investment trust/fund)")

    if custom_path and custom_path.exists():  # the user's own tickers (same file format as ftse100.txt)
        for t, info in read_ftse100(custom_path).items():
            row = add(t, "CUSTOM", name=info["name"])
            if not info["screen"]:
                row["screen"] = False
                row["note"].append("excluded from screen (screen=no)")

    seen: set[str] = set()
    for row in uni.values():
        if not row.get("currency"):  # names outside the global top list: confirm on the site
            try:
                sec = fetcher.section(row["ticker"], "overview")
                row["currency"] = sec["data"]["info"]["price_currency"]
                row["name"] = row.get("name") or sec["data"]["info"]["name"]
            except DataError as e:
                row["screen"] = False
                row["note"].append(f"no stock overview on stockanalysis.com ({e.field})")
                continue
        ccy = row.get("currency")
        if ccy != "USD" and ccy not in seen:
            if fx_ok(ccy):
                seen.add(ccy)
        if not fx_available(ccy, seen):
            row["screen"] = False
            row["note"].append(f"no FX rate for {ccy}")
    # owner rule 2026-11-08: sanctioned markets are not investable at all (dropped, not just unscreened)
    ex_c = {c.lower() for c in ucfg.get("excluded_countries", [])}
    ex_x = {x.upper() for x in ucfg.get("excluded_exchanges", [])}
    for t in [t for t, r in uni.items() if excluded(t, r.get("country"), ex_c, ex_x)]:
        del uni[t]
    dedupe_share_classes(uni)
    out = []
    for t in sorted(uni, key=lambda k: -(uni[k].get("market_cap_usd") or 0)):
        r = uni[t]
        out.append({"ticker": t, "name": r.get("name", ""), "country": r.get("country", ""),
                    "currency": r.get("currency", ""), "market_cap_usd": r.get("market_cap_usd") or "",
                    "indexes": ";".join(sorted(r["indexes"])), "screen": "yes" if r["screen"] else "no",
                    "note": "; ".join(r["note"])})
    return out


def excluded(ticker: str, country: str | None, countries: set[str], exchanges: set[str]) -> bool:
    return (":" in ticker and ticker.split(":")[0].upper() in exchanges) or (country or "").lower() in countries


def dedupe_share_classes(uni: dict[str, dict]) -> None:
    """Keep one line per company (same name): prefer an index member (SP500/FTSE100), then an exchange
    listing over OTC, then the larger market cap. The kept line inherits the dropped lines' indexes."""
    by_name: dict[str, list[str]] = {}
    for t, r in uni.items():
        if r.get("name"):
            by_name.setdefault(r["name"].strip().lower(), []).append(t)
    for tickers in by_name.values():
        if len(tickers) < 2:
            continue
        def rank(t):
            r = uni[t]
            return (bool(r["indexes"] & {"SP500", "FTSE100"}), not t.startswith("OTC:"), r.get("market_cap_usd") or 0)
        keep, *drop = sorted(tickers, key=rank, reverse=True)
        for t in drop:
            uni[keep]["indexes"] |= uni[t]["indexes"]
            uni[keep]["note"].append(f"other share class {t} dropped")
            del uni[t]


def read_universe(path: Path = UNIVERSE) -> list[dict]:
    with path.open() as fh:
        return list(csv.DictReader(fh))


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("cmd", choices=["build"])
    ap.add_argument("--allworld-size", type=int, help="override CLAUDE.md [universe] allworld_size")
    a = ap.parse_args(argv)
    cfg = load_config()
    try:
        rows = build(Fetcher(cfg), cfg, a.allworld_size)
    except DataError as e:
        print(f"ERROR: {e}", file=sys.stderr)
        return 2
    with UNIVERSE.open("w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=COLS)
        w.writeheader()
        w.writerows(rows)
    by = lambda k: sum(1 for r in rows if k in r["indexes"].split(";"))  # noqa: E731
    print(f"{UNIVERSE.relative_to(ROOT)}: {len(rows)} stocks (SP500 {by('SP500')}, FTSE100 {by('FTSE100')}, "
          f"ALLWORLD {by('ALLWORLD')}, CUSTOM {by('CUSTOM')}); screenable {sum(r['screen'] == 'yes' for r in rows)} "
          f"[built {dt.date.today().isoformat()}]")
    return 0


if __name__ == "__main__":
    sys.exit(main())
