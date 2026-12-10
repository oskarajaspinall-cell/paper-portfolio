import pytest

from common import DataError, company_domain
from conftest import FIX
from fetch_data import PARSERS, page_nodes, parse_info, parse_statistics
from screen import percentile_ranks, pick, pillar_scores, score, stock_metrics
from universe import BIGGEST_URL, SP500_URL, build, dedupe_share_classes, fx_available, list_rows, to_ticker


@pytest.mark.parametrize("s,t", [("NVDA", "NVDA"), ("tyo/6857", "TYO:6857"), ("!lon/HSBA", "LON:HSBA"),
                                 ("$AAPL", "AAPL"), ("lon/BT.A", "LON:BT.A")])
def test_to_ticker(s, t):
    assert to_ticker(s) == t


def test_list_pages_parse():
    sp = list_rows((FIX / "list_sp500.html").read_text(), SP500_URL)
    assert len(sp) == 503 and sp[0]["s"] == "NVDA"
    big = list_rows((FIX / "list_biggest_p1.html").read_text(), BIGGEST_URL)
    assert len(big) == 100 and big[-1]["s"] == "tyo/6857" and big[-1]["priceCurrency"] == "JPY"


class ListFetcher:
    pages = {SP500_URL: "list_sp500.html", BIGGEST_URL: "list_biggest_p1.html",
             BIGGEST_URL + "?page=2": "list_biggest_p2.html"}

    def html(self, url):
        return (FIX / self.pages[url]).read_text()

    def section(self, ticker, page):
        if ticker == "LON:SHEL":
            url = "https://stockanalysis.com/quote/lon/SHEL/"
            return {"source_url": url, "data": PARSERS["overview"](page_nodes((FIX / "shel_overview.html").read_text(), url), url)}
        raise DataError(f"https://stockanalysis.com/quote/lon/{ticker}/", "infoTable.Sector", "fund page")


def test_build_universe(cfg, tmp_path):
    ftse = tmp_path / "ftse.txt"
    ftse.write_text("# c\nLON:HSBA # HSBC\nLON:SHEL # Shell\nLON:SMT screen=no # Scottish Mortgage\n")
    rows = {r["ticker"]: r for r in build(ListFetcher(), cfg, 150, ftse, fx_ok=lambda c: c in {"GBX", "TWD", "JPY", "EUR", "HKD", "CNY", "KRW", "CHF", "INR", "SAR", "CAD", "AUD"})}
    assert rows["NVDA"]["indexes"] == "ALLWORLD;SP500" and rows["NVDA"]["screen"] == "yes"
    assert rows["LON:HSBA"]["indexes"] == "ALLWORLD;FTSE100" and rows["LON:HSBA"]["currency"] == "GBX"
    assert rows["TPE:2330"]["screen"] == "yes" and rows["TPE:2330"]["currency"] == "TWD"  # site gives a USD rate
    assert rows["TYO:6857"]["screen"] == "yes"
    assert rows["LON:SMT"]["screen"] == "no" and "investment trust" in rows["LON:SMT"]["note"]
    assert rows["LON:SHEL"]["currency"] == "GBX"  # resolved from its own overview page
    assert sum("ALLWORLD" in r["indexes"] for r in rows.values()) == 150


def test_percentile_ranks():
    r = percentile_ranks({"a": 1, "b": 2, "c": 2, "d": 3, "e": None}, True)
    assert r == {"a": 0, "b": 50, "c": 50, "d": 100}
    assert percentile_ranks({"a": 1, "b": 3}, False) == {"a": 100, "b": 0}


def test_pillar_needs_min_metrics_and_ignores_negative_multiples():
    m = {"A": {"roic": 30, "pe": 10}, "B": {"roic": 10, "pe": -5}, "C": {"roic": 20, "pe": 20}}
    p = pillar_scores(m, ["roic", "-pe"], 2)
    assert p["B"] is None  # negative P/E is not "cheap": treated as missing -> too few metrics
    assert p["A"] > p["C"]


def test_score_and_pick(cfg):
    base = {"roic": 0, "roce": 0, "fcfMargin": 0, "operatingMargin": 0, "fScore": 0, "debtEbitda": 1,
            "fcfYield": 0, "earningsYield": 0, "evEbitda": 10, "pe": 10, "ch1y": 0, "price_vs_sma200": 0,
            "price_vs_sma50": 0, "rsi": 50, "earnings_date": None}
    good = dict(base, roic=50, roce=50, fcfMargin=30, operatingMargin=30, fScore=8, debtEbitda=0.5, fcfYield=8,
                earningsYield=8, evEbitda=6, pe=8)
    pull = dict(base, ch1y=60, price_vs_sma200=15, price_vs_sma50=-2, rsi=42, earnings_date="2026-12-01",
                sma50=110, sma200=100)
    hot = dict(pull, price_vs_sma50=12, rsi=74)                     # not a pullback: stretched
    soon = dict(pull, earnings_date="2026-10-20")                    # earnings inside the window
    just = dict(base, price_vs_sma50=6, earnings_date="2027-01-20")  # just reported: drift candidate
    import copy
    cfg = copy.deepcopy(cfg)
    cfg["screen"].update(core_picks=1, tactical_picks=2)
    cfg["agents"]["max_new_initiations_per_week"] = 3
    rows = score({"GOOD": good, "PULL": pull, "HOT": hot, "SOON": soon, "JUST": just, "MID": base}, cfg, "2026-10-06")
    by = {r["ticker"]: r for r in rows}
    assert by["PULL"]["pullback_cand"] is not None
    assert by["HOT"]["pullback_cand"] is None and by["SOON"]["pullback_cand"] is None
    assert by["JUST"]["drift_cand"] == 6 and by["PULL"]["drift_cand"] is None
    # stage 2 decides the setup; simulate its result
    by["PULL"].update(tactical=by["PULL"]["pullback_cand"], setup="pullback", setup_detail="p")
    by["JUST"].update(tactical=9.5, setup="drift", setup_detail="d")
    picks = pick(rows, cfg)
    assert [(p["ticker"], p["type"], p.get("setup")) for p in picks] == [
        ("GOOD", "CORE", None), ("JUST", "TACTICAL", "drift"), ("PULL", "TACTICAL", "pullback")]


def test_stock_metrics_from_real_page():
    url = "https://stockanalysis.com/stocks/aapl/statistics/"
    nodes = page_nodes((FIX / "aapl_statistics.html").read_text(), url)
    m = stock_metrics(parse_statistics(nodes, url), parse_info(nodes, url))
    assert m["earnings_date"] == "2026-10-29" and m["roic"] == pytest.approx(101.57, abs=0.01)
    assert m["price_vs_sma200"] == pytest.approx((m["price"] / 289.757 - 1) * 100)


@pytest.mark.parametrize("w,d", [("https://www.apple.com", "apple.com"), ("https://www.shell.com/", "shell.com"),
                                 ("investors.example.co.uk", "investors.example.co.uk"), (None, None)])
def test_company_domain(w, d):
    assert company_domain(w) == d


def test_fx_available_only_for_currencies_with_a_site_rate():
    assert fx_available("USD", set()) and fx_available("TWD", {"TWD"}) and not fx_available("XYZ", {"TWD"})


def test_dedupe_share_classes():
    def row(name, idx, cap):
        return {"name": name, "indexes": set(idx), "market_cap_usd": cap, "note": []}
    uni = {"GOOGL": row("Alphabet Inc.", ["SP500", "ALLWORLD"], 4e12), "GOOG": row("Alphabet Inc.", ["SP500"], 4e12),
           "ASX:QUB": row("Qube Holdings Limited", ["ALLWORLD"], 5e9), "OTC:QUBHF": row("Qube Holdings Limited", ["ALLWORLD"], 6e9),
           "BRK.B": row("Berkshire Hathaway Inc.", ["SP500"], 1e12), "BRK.A": row("Berkshire Hathaway Inc.", ["ALLWORLD"], 1.1e12),
           "MSFT": row("Microsoft Corporation", ["SP500"], 3e12)}
    dedupe_share_classes(uni)
    assert set(uni) == {"GOOGL", "ASX:QUB", "BRK.B", "MSFT"}  # one line per company; never OTC over an exchange
    assert uni["BRK.B"]["indexes"] == {"SP500", "ALLWORLD"} and "BRK.A dropped" in uni["BRK.B"]["note"][0]


class CustomFetcher(ListFetcher):
    """Overview pages for custom tickers; records which list pages were read."""

    def __init__(self):
        self.read = []

    def html(self, url):
        self.read.append(url)
        return super().html(url)

    def section(self, ticker, page):
        name = {"AAPL": "aapl_overview", "MSFT": "aapl_overview", "LON:SHEL": "shel_overview"}.get(ticker)
        if not name:
            raise DataError(f"https://stockanalysis.com/x/{ticker}/", "http", "status 404")
        url = f"https://stockanalysis.com/x/{ticker}/"
        return {"source_url": url, "data": PARSERS["overview"](page_nodes((FIX / f"{name}.html").read_text(), url), url)}


def custom_cfg(cfg, size=0):
    import copy
    c = copy.deepcopy(cfg)
    c["universe"].update(sp500=False, ftse100=False, allworld_size=size)
    return c


def test_custom_only_universe_reads_no_list_pages(cfg, tmp_path):
    custom = tmp_path / "custom.txt"
    custom.write_text("# mine\nAAPL\nMSFT screen=no  # keep out of the screen\nNOPE\n")
    f = CustomFetcher()
    rows = {r["ticker"]: r for r in build(f, custom_cfg(cfg), custom_path=custom)}
    assert set(rows) == {"AAPL", "MSFT", "NOPE"} and all(r["indexes"] == "CUSTOM" for r in rows.values())
    assert rows["AAPL"]["screen"] == "yes" and rows["MSFT"]["screen"] == "no"
    assert rows["NOPE"]["screen"] == "no" and "no stock overview" in rows["NOPE"]["note"]
    assert f.read == []  # S&P list, FTSE file and global list all switched off; USD needs no FX page


def test_custom_non_usd_name_gets_fx_from_site(cfg, tmp_path):
    custom = tmp_path / "custom.txt"
    custom.write_text("LON:SHEL\n")
    f = CustomFetcher()
    rows = {r["ticker"]: r for r in build(f, custom_cfg(cfg), custom_path=custom, fx_ok=lambda c: c == "GBX")}
    assert rows["LON:SHEL"]["currency"] == "GBX" and rows["LON:SHEL"]["screen"] == "yes"
    assert f.read == []  # 2026-12-10: the rate comes from Yahoo, no list page needed
    rows = {r["ticker"]: r for r in build(CustomFetcher(), custom_cfg(cfg), custom_path=custom, fx_ok=lambda c: False)}
    assert rows["LON:SHEL"]["screen"] == "no" and "no FX rate for GBX" in rows["LON:SHEL"]["note"]


def test_history_metrics_from_real_ratios_page():
    from screen import history_metrics
    url = "https://stockanalysis.com/stocks/aapl/financials/ratios/"
    ratios = PARSERS["ratios"](page_nodes((FIX / "aapl_ratios.html").read_text(), url), url)
    h = history_metrics(ratios)
    assert h["roic_trend"] == pytest.approx(92.698 - 80.854, abs=0.01)   # FY2021 -> FY2025, in pp
    assert h["roic_min"] == pytest.approx(73.639, abs=0.01)               # worst fiscal year
    assert h["cheap_pe"] < 0                                              # P/E above its 5y max -> not cheap


class RatioFetcher:
    def __init__(self, data, fail=()):
        self.data, self.fail, self.calls = data, set(fail), []

    def section(self, t, page):
        self.calls.append((t, page))
        if t in self.fail:
            raise DataError(f"https://stockanalysis.com/x/{t}/financials/ratios/", "financialData.datekey", "missing")
        return {"source_url": "u", "data": self.data[t]}


def ratios_for(pe_now, pe_hist, roic):
    periods = ["TTM", "2025", "2024", "2023"]
    return {"periods": periods, "rows": {"pe": [pe_now] + pe_hist, "evebitda": [10, 8, 12, 14], "pfcf": [20, 15, 25, 30],
                                         "roic": roic, "roce": roic}}


def test_deep_dive_reranks_only_the_top_n(cfg):
    import copy
    from screen import deep_dive, pick
    c = copy.deepcopy(cfg)
    c["screen"]["deep_dive_top"] = 2
    rows = [{"ticker": t, "quality": q, "valuation": v, "momentum": 50, "core": (q + v) / 2, "tactical": None,
             "earnings_date": None} for t, q, v in [("A", 90, 90), ("B", 85, 85), ("C", 80, 80), ("D", 10, 10)]]
    data = {"A": ratios_for(30, [10, 12, 14], [0.10, 0.12, 0.20, 0.25]),   # dear vs own history, ROIC falling
            "B": ratios_for(9, [10, 12, 14], [0.30, 0.25, 0.20, 0.15])}    # cheap vs own history, ROIC rising
    f = RatioFetcher(data)
    assert deep_dive(rows, f, c) == []
    assert [t for t, _ in f.calls] == ["A", "B"]                  # only the top 2 by stage-1 core score
    by = {r["ticker"]: r for r in rows}
    assert by["B"]["history"] > by["A"]["history"] and by["C"]["history"] is None
    assert pick(rows, c)[0]["ticker"] == "B"                      # history flips the order of A and B


def test_deep_dive_failed_page_is_listed_not_guessed(cfg):
    import copy
    from screen import deep_dive
    c = copy.deepcopy(cfg)
    c["screen"]["deep_dive_top"] = 1
    rows = [{"ticker": "A", "quality": 90, "valuation": 90, "momentum": 50, "core": 90, "tactical": None, "earnings_date": None}]
    failed = deep_dive(rows, RatioFetcher({}, fail={"A"}), c)
    assert failed[0]["ticker"] == "A" and rows[0]["history"] is None  # listed as failed, nothing guessed
    assert rows[0]["core_deep"] == 90  # keeps its stage-1 score


def test_banks_get_a_history_score_from_pb_and_roe(cfg):
    import copy
    from screen import deep_dive
    c = copy.deepcopy(cfg)
    c["screen"]["deep_dive_top"] = 2
    bank = {"periods": ["TTM", "2025", "2024", "2023"],
            "rows": {"pe": [8, 9, 10, 11], "pb": [0.9, 1.0, 1.2, 1.1], "roe": [0.12, 0.13, 0.11, 0.09]}}
    other = ratios_for(9, [10, 12, 14], [0.30, 0.25, 0.20, 0.15])
    rows = [{"ticker": t, "quality": 80, "valuation": 80, "momentum": 50, "core": 80, "tactical": None,
             "earnings_date": None} for t in ("BANK", "CO")]
    deep_dive(rows, RatioFetcher({"BANK": bank, "CO": other}), c)
    assert all(r["history"] is not None for r in rows)


def test_top_n_name_without_history_keeps_stage1_score(cfg):
    import copy
    from screen import core_rank_key, deep_dive
    c = copy.deepcopy(cfg)
    c["screen"]["deep_dive_top"] = 2
    empty = {"periods": ["TTM", "2025"], "rows": {}}
    rows = [{"ticker": "A", "quality": 90, "valuation": 90, "momentum": 50, "core": 90, "tactical": None, "earnings_date": None},
            {"ticker": "B", "quality": 60, "valuation": 60, "momentum": 50, "core": 60, "tactical": None, "earnings_date": None}]
    deep_dive(rows, RatioFetcher({"A": empty, "B": ratios_for(9, [10, 12, 14], [0.3, 0.25, 0.2, 0.15])}), c)
    a, b = rows
    assert a["history"] is None and a["core_deep"] == 90             # not penalised for missing data
    assert sorted(rows, key=core_rank_key, reverse=True)[0]["ticker"] == "A"


def test_pick_ten_and_ten_within_cap_alternating_setups(cfg):
    rows = [{"ticker": f"C{i}", "core": 100 - i, "tactical": None} for i in range(30)] + \
           [{"ticker": f"D{i}", "core": None, "tactical": 20 - i / 10, "setup": "drift", "setup_detail": ""} for i in range(30)] + \
           [{"ticker": f"P{i}", "core": None, "tactical": 100 - i, "setup": "pullback", "setup_detail": ""} for i in range(2)]
    cfg["screen"].update(core_picks=10, tactical_picks=10)  # the live setting may pause tactical picks (2026-11-17)
    cfg["agents"]["max_new_initiations_per_week"] = 20     # live value 40 since 2026-12-07; this test is about the 10/10 mix
    picks = pick(rows, cfg)
    assert len(picks) == 20
    assert [p["ticker"] for p in picks if p["type"] == "CORE"] == [f"C{i}" for i in range(10)]
    # alternate drift / pullback; when pullbacks run out, drift fills the rest
    assert [p["ticker"] for p in picks if p["type"] == "TACTICAL"] == ["D0", "P0", "D1", "P1"] + [f"D{i}" for i in range(2, 8)]
    cfg["screen"]["tactical_picks"] = 0  # paused: core picks only
    assert {p["type"] for p in pick(rows, cfg)} == {"CORE"}


def daily(closes, vols=None, spread=1.0):
    vols = vols or [1000] * len(closes)
    d0 = __import__("datetime").date(2026, 6, 1)
    return [{"date": (d0 + __import__("datetime").timedelta(days=i)).isoformat(), "open": c, "high": c + spread,
             "low": c - spread, "close": c, "volume": v} for i, (c, v) in enumerate(zip(closes, vols))]


def test_atr_and_pullback_plan(cfg):
    import setups
    rows = daily([100.0] * 30, spread=2.0)          # true range 4 every day
    assert setups.atr(rows) == pytest.approx(4.0)
    assert setups.atr(rows[:10]) is None
    p = setups.plan("pullback", rows, cfg["tactical"])
    assert p["stop"] == pytest.approx(90.0)          # 100 - 2.5 x 4
    assert p["min_target"] == pytest.approx(120.0)   # 2:1
    assert p["size_pct"] == pytest.approx(5.0)       # 1% / 10% risk = 10%, capped at 5%


def test_drift_signal_needs_jump_volume_and_hold(cfg):
    import setups
    tc = cfg["tactical"]
    closes = [100.0] * 60 + [108.0, 107.0, 106.0]
    vols = [1000] * 60 + [3500, 1500, 1200]
    sig = setups.drift_signal(daily(closes, vols), tc)
    assert sig["jump_pct"] == pytest.approx(8.0) and sig["volume_x"] == pytest.approx(3.5)
    assert sig["held_pct"] == pytest.approx(75.0) and sig["sessions_ago"] == 2 and sig["day_low"] == 107.0
    assert setups.drift_signal(daily(closes, [1000] * 63), tc) is None                    # no volume surge
    assert setups.drift_signal(daily(closes[:-1] + [102.0], vols), tc) is None            # faded below half
    assert setups.drift_signal(daily([100.0] * 60 + [108.0] + [107.0] * 12, vols + [1000] * 10), tc) is None  # too old
    assert setups.plan("drift", daily(closes, vols), tc, sig) is None   # already below the jump-day low: broken
    ok = daily([100.0] * 60 + [108.0, 107.8, 108.4], vols)
    p = setups.plan("drift", ok, tc, setups.drift_signal(ok, tc))
    assert p["stop"] == pytest.approx(107.0 - 0.25 * setups.atr(ok)) and p["min_target"] > 108.4


def test_tactical_check_confirms_setups_from_history(cfg):
    import screen
    rows = [{"ticker": "D", "drift_cand": 6, "pullback_cand": None, "setup": None, "tactical": None},
            {"ticker": "NOJUMP", "drift_cand": 5, "pullback_cand": None, "setup": None, "tactical": None},
            {"ticker": "P", "drift_cand": None, "pullback_cand": 88, "setup": None, "tactical": None},
            {"ticker": "BAD", "drift_cand": None, "pullback_cand": 80, "setup": None, "tactical": None}]
    hist = {"D": daily([100.0] * 60 + [108.0, 107.0], [1000] * 60 + [3000, 1500]),
            "NOJUMP": daily([100.0] * 62), "P": daily([70.0 + i for i in range(30)], spread=2.0),  # steady uptrend
            "SPY": daily([500.0] * 30)}

    class F:
        def section(self, t, page):
            if t not in hist:
                raise screen.DataError(f"https://x/{t}", "history", "no page")
            return {"data": {"rows": hist[t]}}

    failed = screen.tactical_check(rows, F(), cfg, "2026-12-31")
    by = {r["ticker"]: r for r in rows}
    assert by["D"]["setup"] == "drift" and by["D"]["tactical"] == pytest.approx(8.0)
    assert "post-earnings drift" in by["D"]["setup_detail"]
    assert by["NOJUMP"]["setup"] is None
    assert by["P"]["setup"] == "pullback" and by["P"]["tactical"] == 88 and "suggested stop 89" in by["P"]["setup_detail"]
    assert "clear overhead" in by["P"]["setup_detail"]  # a steady uptrend sits at its 3-month high
    assert [f["ticker"] for f in failed] == ["BAD"] and by["BAD"]["setup"] is None


def test_index_screen_filters_universe(cfg, monkeypatch):
    import screen
    uni = [{"ticker": "AAA", "name": "A", "indexes": "ALLWORLD;SP500", "screen": "yes"},
           {"ticker": "LON:BBB", "name": "B", "indexes": "FTSE100", "screen": "yes"},
           {"ticker": "CCC", "name": "C", "indexes": "ALLWORLD", "screen": "yes"}]
    seen = []

    class F:
        def html(self, url):
            seen.append(url)
            raise screen.DataError(url, "test", "no page")

    monkeypatch.setattr(screen, "read_universe", lambda: uni)
    monkeypatch.setattr(screen, "recently_researched", lambda days, asof, kind=None: set())
    monkeypatch.setattr(screen, "deep_dive", lambda rows, f, c: [])
    res = screen.run(F(), cfg, "2026-10-07", index="SP500")
    assert len(seen) == 1 and "/aaa/" in seen[0] and [x["ticker"] for x in res["failed"]] == ["AAA"]


def test_stage1_reads_a_past_earnings_date_as_just_reported(cfg):
    import setups
    tc = cfg["tactical"]
    d = {"price_vs_sma50": 4, "earnings_date": "2026-09-30"}       # reported a week ago, next date not set
    assert setups.drift_candidate(d, tc, "2026-10-07")
    assert not setups.drift_candidate(dict(d, earnings_date="2026-08-01"), tc, "2026-10-07")   # too long ago
    assert not setups.drift_candidate(dict(d, earnings_date="2026-10-20"), tc, "2026-10-07")   # report still ahead
    assert setups.drift_candidate(dict(d, earnings_date="2026-12-15"), tc, "2026-10-07")       # next one far away
    p = {"price_vs_sma200": 10, "price_vs_sma50": -1, "rsi": 45, "ch1y": 20, "sma50": 110, "sma200": 100}
    assert setups.pullback_candidate(dict(p, earnings_date="2026-09-30"), tc, "2026-10-07")    # just reported
    assert not setups.pullback_candidate(dict(p, earnings_date="2026-10-20"), tc, "2026-10-07")  # inside 30 days



def test_structure_checks_room_to_resistance_and_intact_uptrend(cfg):
    import setups
    tc = cfg["tactical"]
    rise = [80.0 + 2 * i for i in range(12)]                       # 80 .. 102, no pivots
    fall = lambda top, n: [top - (top - 100) * (i + 1) / n for i in range(n)]  # noqa: E731  gentle slide to 100
    # a swing high (high 112) just above, then a pullback to 100: stop ~90, 2:1 needs ~120 -> no room
    rows = daily(rise + [106, 110, 106] + fall(105, 15), spread=2.0)
    p = setups.plan("pullback", rows, tc)
    why = setups.structure_problem("pullback", rows, p, tc)
    assert "3-month peak 112" in why and p["resistance"]["price"] == 112
    # the last high far above the 2:1 target: room
    rows = daily(rise + [140, 150, 140] + fall(135, 15), spread=2.0)
    p = setups.plan("pullback", rows, tc)
    assert setups.structure_problem("pullback", rows, p, tc) is None and p["resistance"]["room_x"] >= 2
    # broken structure: a swing low (low 93), a bounce, then a close through it
    rows = daily(rise + [100, 97, 95, 97, 100, 103, 105, 104, 102, 99, 96, 94, 92], spread=2.0)
    p = setups.plan("pullback", rows, tc)
    assert p is not None and "broke its most recent swing low 93" in setups.structure_problem("pullback", rows, p, tc)



def test_minor_wiggles_are_not_resistance(cfg):
    import setups
    tc = cfg["tactical"]
    # peak 150 a few weeks ago, then a choppy slide to 100 with small bounces just above the close
    closes = [100.0 + 5 * i for i in range(11)] + [140, 130, 120, 112, 104, 99, 101, 103, 101, 102, 101, 102, 101, 100]
    rows = daily(closes, spread=2.0)
    p = setups.plan("pullback", rows, tc)
    assert setups.structure_problem("pullback", rows, p, tc) is None and p["resistance"]["price"] == 152



def test_pullback_trend_quality_checks(cfg):
    import setups
    tc = cfg["tactical"]
    d = {"price_vs_sma200": 10, "price_vs_sma50": -1, "rsi": 45, "earnings_date": "2026-12-15",
         "ch1y": 20, "sma50": 110, "sma200": 100}
    assert setups.pullback_candidate(d, tc, "2026-10-07")
    assert not setups.pullback_candidate(dict(d, ch1y=-6.5), tc, "2026-10-07")             # down over 12 months
    assert not setups.pullback_candidate(dict(d, sma50=101.2), tc, "2026-10-07")           # 50d barely above 200d
    rise = [80.0 + 2 * i for i in range(12)]
    # a series of lower highs: three falling bounces
    rows = daily(rise + [114] + [110, 106, 102, 100, 98, 100] + [104, 108] + [104, 100, 98, 96, 98, 100]
                 + [102, 104] + [102, 100, 99, 99.5, 100, 100.5], spread=2.0)            # swing highs 116 > 110 > 106
    p = setups.plan("pullback", rows, tc)
    assert "series of lower highs" in setups.structure_problem("pullback", rows, p, dict(tc, resistance_min_room_x=0))
    # a fresh 20-session low in the last 5 sessions
    rows = daily(rise + [106, 110, 106] + [105 - 0.6 * i for i in range(16)], spread=2.0)  # one-way slide, no swing low yet
    p = setups.plan("pullback", rows, tc)
    assert "fresh breakdown" in setups.structure_problem("pullback", rows, p, tc)
    # completed close vs the averages, and relative strength vs SPY
    base = rise + [140, 150, 140] + [135, 130, 125, 120, 115, 110, 105, 100, 98, 99, 100, 99.5, 100, 99.8, 100]
    rows = daily(base, spread=2.0)
    p = setups.plan("pullback", rows, tc)
    assert "vs the 50-day" in setups.structure_problem("pullback", rows, p, tc, {"sma50": 110.0, "sma200": 90.0})
    assert setups.structure_problem("pullback", rows, p, tc, {"sma50": 101.0, "sma200": 90.0}) is None
    tc2 = dict(tc, rs_sessions=10)
    spy_up = daily([500.0 + 10 * i for i in range(len(base))])
    assert "weaker than SPY" in setups.structure_problem("pullback", rows, p, tc2, None, spy_up)



def test_recent_core_decision_does_not_hide_a_tactical_setup(cfg, monkeypatch):
    import screen
    uni = [{"ticker": "AAA", "name": "A", "indexes": "SP500", "screen": "yes"},
           {"ticker": "BBB", "name": "B", "indexes": "SP500", "screen": "yes"}]
    recent = {"CORE": {"AAA"}, "TACTICAL": {"BBB"}}
    seen = []

    class F:
        def html(self, url):
            seen.append(url)
            raise screen.DataError(url, "test", "no page")

    monkeypatch.setattr(screen, "read_universe", lambda: uni)
    monkeypatch.setattr(screen, "read_watchlist", lambda: {"ONDS": None, "AAA": None})
    monkeypatch.setattr(screen, "recently_researched", lambda days, asof, kind=None: recent.get(kind, set()))
    monkeypatch.setattr(screen, "deep_dive", lambda rows, f, c: [])
    screen.run(F(), cfg, "2026-10-07")
    # both still screened (each is blocked for one kind only); the watchlist adds ONDS, not AAA twice
    assert sorted(u.split("/")[-3] for u in seen) == ["aaa", "bbb", "onds"]
    fake = lambda m, c, a: [{"ticker": t, "core": 50.0, "pullback_cand": 50.0, "drift_cand": 1.0, "setup": None,  # noqa: E731
                             "tactical": None, "earnings_date": None} for t in ("AAA", "BBB")]
    monkeypatch.setattr(screen, "score", fake)
    monkeypatch.setattr(screen, "tactical_check", lambda rows, f, c, a: [])
    by = {r["ticker"]: r for r in screen.run(F(), cfg, "2026-10-07")["rows"]}
    assert by["AAA"]["core"] is None and by["AAA"]["pullback_cand"] == 50.0      # recent CORE: tactical still open
    assert by["BBB"]["core"] == 50.0 and by["BBB"]["pullback_cand"] is None      # recent TACTICAL: core still open


def test_liquidity_from_real_page():
    from screen import liquidity
    url = "https://stockanalysis.com/stocks/aapl/statistics/"
    nodes = page_nodes((FIX / "aapl_statistics.html").read_text(), url)
    m = stock_metrics(parse_statistics(nodes, url), parse_info(nodes, url))
    liq = liquidity(m, 4.84e12)
    assert liq["addv_usd"] == pytest.approx(39896300 / 14594180000 * 4.84e12)
    assert liq["float_pct"] == pytest.approx(14569114269 / 14594180000 * 100)


@pytest.mark.parametrize("liq,fails", [
    ({"addv_usd": 50e6, "float_pct": 80}, None),
    ({"addv_usd": 50e6, "float_pct": None}, None),           # missing float figure: not held against the stock
    ({"addv_usd": 1.5e6, "float_pct": 80}, "ADDV"),         # under the $2M gate (2026-12-07; was $10M)
    ({"addv_usd": 3e6, "float_pct": 80}, None),
    ({"addv_usd": None, "float_pct": 80}, "ADDV unavailable"),
    ({"addv_usd": 50e6, "float_pct": 15}, "free float"),
    ({"addv_usd": 500e6, "float_pct": 2}, None),            # closely held but heavily traded (Saudi Aramco)
])
def test_liquidity_gate(cfg, liq, fails):
    from screen import liquidity_fail
    why = liquidity_fail(liq, cfg["screen"])
    assert (why is None) if fails is None else why.startswith(fails)


def test_illiquid_names_are_excluded_before_ranking(cfg, monkeypatch):
    import screen
    uni = [{"ticker": "BIG", "name": "B", "indexes": "SP500", "screen": "yes", "market_cap_usd": "1e11"},
           {"ticker": "TINY", "name": "T", "indexes": "SP500", "screen": "yes", "market_cap_usd": "1e8"}]

    class F:
        def html(self, url):
            return url

    monkeypatch.setattr(screen, "read_universe", lambda: uni)
    monkeypatch.setattr(screen, "read_watchlist", lambda: {})
    monkeypatch.setattr(screen, "recently_researched", lambda days, asof, kind=None: set())
    monkeypatch.setattr(screen, "page_nodes", lambda html, url: url)
    monkeypatch.setattr(screen, "parse_statistics", lambda nodes, url: {})
    monkeypatch.setattr(screen, "parse_info", lambda nodes, url: {})
    monkeypatch.setattr(screen, "stock_metrics", lambda s, i: {"averageVolume": 1e6, "sharesout": 1e9, "float": 9e8})
    scored = {}
    monkeypatch.setattr(screen, "score", lambda m, c, a: scored.update(m) or [])
    monkeypatch.setattr(screen, "deep_dive", lambda rows, f, c: [])
    monkeypatch.setattr(screen, "tactical_check", lambda rows, f, c, a: [])
    res = screen.run(F(), cfg, "2026-10-07")
    # turnover 0.1%/day: BIG trades $100M a day, TINY $0.1M
    assert list(scored) == ["BIG"] and [x["ticker"] for x in res["illiquid"]] == ["TINY"]
    assert "Excluded by the liquidity gate" in screen.report_md(res)


def test_zero_float_is_a_data_gap():
    from screen import liquidity
    assert liquidity({"averageVolume": 1e6, "sharesout": 1e9, "float": 0}, 1e11)["float_pct"] is None


def test_parser_reads_dedup_wrapper():
    from fetch_data import JSLiteralParser
    v = JSLiteralParser('(function(a,b){a[0]="x";b[1]=2;return {k:a[0],v:b[1],cols:a}}(Array(1),Array(2)))').parse()
    assert v == {"k": "x", "v": 2, "cols": ["x"]}


def test_peak_profit_ratio_from_roic_history():
    from screen import history_metrics
    per = ["TTM", "2025", "2024", "2023", "2022", "2021"]
    peak = {"periods": per, "rows": {"roic": [0.41, 0.556, 0.395, 0.221, 0.164, 0.121]}}
    steady = {"periods": per, "rows": {"roic": [0.248, 0.255, 0.251, 0.23, 0.226, 0.186]}}
    bank = {"periods": per, "rows": {"roe": [0.12, 0.11, 0.10, 0.12, 0.11, 0.10]}}
    assert history_metrics(peak)["peak_ratio"] == 1.86  # rising, but today far below the last year: a past peak
    assert history_metrics(steady)["peak_ratio"] is None  # a steady climb is not a peak
    zigzag = {"periods": per, "rows": {"roic": [0.39, 0.29, 0.03, 0.01, 0.06, 0.11]}}
    assert history_metrics(zigzag)["peak_ratio"] == 6.5
    assert history_metrics(bank)["peak_basis"] == "roe"


def test_two_sets_alternate_and_cover_everyone():
    from screen import fresh_this_week
    ts = [f"T{i}" for i in range(400)]
    wk1 = {t for t in ts if fresh_this_week(t, "2026-12-12", 2)}
    wk2 = {t for t in ts if fresh_this_week(t, "2026-12-19", 2)}
    assert not wk1 & wk2 and wk1 | wk2 == set(ts)          # each stock fresh every other week
    assert 150 < len(wk1) < 250                              # roughly half
    assert all(fresh_this_week(t, "2026-12-12", 1) for t in ts)


def test_html_recent_reuses_newest_saved_copy_within_age(tmp_path, monkeypatch):
    from fetch_data import BASE_URL, Fetcher
    f = Fetcher(today="2026-12-12", cache_dir=tmp_path)
    url = BASE_URL + "/stocks/abc/statistics/"
    for d, body in (("2026-12-05", "week-old"), ("2026-11-20", "too-old")):
        (tmp_path / d).mkdir()
        (tmp_path / d / "stocks__abc__statistics.html").write_text(body)
    assert f.html_recent(url, 15) == ("week-old", "2026-12-05")
    (tmp_path / "2026-12-05" / "stocks__abc__statistics.html").unlink()
    monkeypatch.setattr(f, "html", lambda u: "live")
    assert f.html_recent(url, 15) == ("live", "2026-12-12")  # 22 days old: fetched live instead


def test_list_currency_new_layout():
    from universe import list_currency
    assert list_currency({"s": "tyo/6857", "priceCurrency": "JPY"}) == "JPY"  # old layout still read
    assert list_currency({"s": "bvmf/CURY3"}) == "BRL" and list_currency({"s": "NVDA"}) == "USD"  # 2026-12-10 layout
    assert list_currency({"s": "xyz/ABC"}) is None  # unknown exchange: the build reads the stock's overview
