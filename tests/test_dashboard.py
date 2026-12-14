import pytest

import dashboard as D


def test_max_drawdown():
    assert D.max_drawdown([100, 110, 99, 120, None, 114]) == pytest.approx(-10.0) and D.max_drawdown([]) == 0.0


def test_add_world_indexes_to_the_first_date():
    ser = [{"date": "2026-10-06"}, {"date": "2026-10-07"}]
    D.add_world(ser, {"2026-10-05": 50.0, "2026-10-07": 55.0})
    assert [p["world"] for p in ser] == pytest.approx([100.0, 110.0])
    D.add_world(ser, None)
    assert ser[0]["world"] is None


def test_funnel_counts_stocks_not_rows():
    dec = [{"date": "2026-11-15", "ticker": "A", "decision": "AVOID", "conviction": "3"},
           {"date": "2026-11-16", "ticker": "A", "decision": "BUY", "conviction": "4"},
           {"date": "2026-11-16", "ticker": "H", "decision": "HOLD", "conviction": "4"},   # a holding: not a new-name verdict
           {"date": "2026-10-25", "ticker": "B", "decision": "AVOID", "conviction": "2"}]
    led = [{"date": "2026-11-16", "ticker": "A", "side": "BUY"}, {"date": "2026-11-16", "ticker": "Z", "side": "TRIM"}]
    f = D.funnel(dec, led, "2026-11-17")
    assert f["7"] == {"researched": 1, "conv4": 1, "bought": 1} and f["30"]["researched"] == 2


def test_attention_lists_what_is_waiting():
    hold = [{"ticker": "CI", "conviction": 4, "latest_conviction": 3, "latest_eval_date": "2026-11-16"},
            {"ticker": "OTIS", "conviction": 3, "latest_conviction": 3, "latest_eval_date": "2026-11-16"}]  # already resized
    watch = [{"ticker": "N", "pct_to_entry": "-1.0"}, {"ticker": "F", "pct_to_entry": "-9"},
             {"ticker": "S", "pct_to_entry": "2", "skipped_hit_date": "2026-11-17"}]
    a = D.attention([{"action": "BUY", "ticker": "T", "fills": "next open"}, {"action": "HOLD", "ticker": "Q"}], hold,
                    [{"ticker": "X"}], watch, [1], 4)
    text = " | ".join(i["text"] for i in a)
    assert "BUY T" in text and "CI:" in text and "OTIS" not in text and "re-research: X" in text
    assert "skipped" in text and "S" in text and "Within 2% of entry price: N" in text and "1 conviction-4" in text
    assert D.attention([], [], [], [], [], 4) == []
    assert "HKG:1024" in D.attention([], [], [], [], [], 4, [{"ticker": "HKG:1024"}])[0]["text"]


def test_health_reads_the_last_run_and_problem_lines(tmp_path):
    (tmp_path / "fills-2026-11-16.log").write_text("== start\n!! upload failed\n")
    (tmp_path / "fills-2026-10-01.log").write_text("!! old problem\n")
    h = D.health(tmp_path, "2026-11-17")
    daily = h["jobs"][0]
    assert daily["last"] == "2026-11-16" and daily["ok"] is False and h["jobs"][1]["last"] is None
    assert [p["line"] for p in h["problems"]] == ["!! upload failed"]


def test_page_renders_with_the_new_sections():
    data = D.build_data(live=False)
    h1 = data["hits"]["1m"]  # buys and avoids are scored apart and add up to the blended figure
    assert h1["buy"]["n"] + h1["avoid"]["n"] == h1["n"] and h1["buy"]["hits"] + h1["avoid"]["hits"] == h1["hits"]
    html = D.render(data)
    assert 'id="near"' not in html and html.index('id="risk"') > html.index('data-page="holdings"')
    for needle in ('data-page="overview"', 'id="att"', 'id="funnel"', 'id="score"', 'id="jobs"', "function setPage"):
        assert needle in html


def test_daily_html_shows_the_latest_run_and_folds_the_rest(tmp_path):
    assert D.daily_html(tmp_path) == ""
    (tmp_path / "2026-11-13.md").write_text("# old\n\n**Trades**\n- None.\n")
    (tmp_path / "2026-11-16.md").write_text("# Daily\n\n**Trades**\n- BUY A <b>\n\n**Watchlist**: quiet\n\n**Problems**: none.\n")
    h = D.daily_html(tmp_path)
    assert "2026-11-16" in h and "<li>BUY A &lt;b&gt;</li>" in h and "old" not in h
    top, rest = h.split("<details>")
    assert "Problems" in top and "Watchlist" in rest


def test_invested_tw_is_the_period_return_not_the_money_weighted_change():
    row = lambda val, inn, out, inc=0: {"core_usd": val, "tactical_usd": 0, "core_in": inn, "tactical_in": 0,  # noqa: E731
                                        "core_out": out, "tactical_out": 0, "core_income": inc, "tactical_income": 0}
    a, b = row(1000, 1000, 0), row(1100, 1000, 0)               # +10%, no flows
    assert D.invested_tw(b, a, 100.0) == pytest.approx(110.0)
    c = row(600, 1000, 500)                                     # sold 500 at the open, the rest fell 0%: 600 of 600
    assert D.invested_tw(c, b, 110.0) == pytest.approx(110.0)
    d = row(1200, 1600, 500)                                    # bought 600 at the open, all flat
    assert D.invested_tw(d, c, 110.0) == pytest.approx(110.0)
    assert D.invested_tw(a, None, None) is None


def test_review_items_have_a_status_each():
    import dashboard as D
    items = D.review_items([{"date": "2026-11-17", "decision": "BUY", "ticker": "RELY", "excess_1m": ""}], "2026-11-18")
    assert len(items) == 10 and all(i["status"] and i["question"] and i["decides"] for i in items)
    assert "RELY" in items[1]["status"] and items[0]["status"].startswith("first one-month results")


def test_stock_vs_index_sells_the_same_share_of_the_index():
    from dashboard import stock_vs_index
    ledger = [
        {"date": "2026-10-01", "ticker": "A", "side": "BUY", "shares": "10", "cash_change_usd": "-1000"},
        {"date": "2026-10-10", "ticker": "A", "side": "TRIM", "shares": "5", "cash_change_usd": "600"},
        {"date": "2026-10-15", "ticker": "A", "side": "DIVIDEND", "shares": "5", "cash_change_usd": "10"},
        {"date": "2026-10-01", "ticker": "B", "side": "BUY", "shares": "5", "cash_change_usd": "-500"},
        {"date": "2026-10-10", "ticker": "B", "side": "SELL", "shares": "5", "cash_change_usd": "450"},
    ]
    state = {"holdings": {"A": {"market_value_usd": 700.0}}, "receivables": [{"ticker": "A", "net_usd": 5}]}
    spy = {"2026-10-01": 100.0, "2026-10-10": 120.0, "2026-10-20": 110.0}
    rows = {r["ticker"]: r for r in stock_vs_index(ledger, state, spy, None)}
    a = rows["A"]
    # ours: -1000 + 600 + 10 + 700 + 5 = 315; index: 10 units, half sold at 120 (+600) -> 5 x 110 = 550 -> 150
    assert (a["held"], a["invested"], a["gain"], a["vs_spy"], a["vs_vt"]) == (True, 1000, 315, 165, None)
    b = rows["B"]
    # ours: -50; index: 5 units all sold at 120 = +100, nothing left to drift after the sale
    assert (b["held"], b["gain"], b["vs_spy"]) == (False, -50, -150)
    spy["2026-10-30"] = 50.0  # the index moving after the sale changes nothing for a sold stock
    assert {r["ticker"]: r for r in stock_vs_index(ledger, state, spy, None)}["B"]["vs_spy"] == -150


def test_live_snapshot_falls_back_for_unmapped_exchange(monkeypatch):
    import dashboard as D
    def yahoo(t):
        if t == "BUD:RICHTER":
            raise RuntimeError("no Yahoo bars")
        return {"price": 10.0, "date": "2026-12-10", "time": "2026-12-10T17:00:00+00:00"}
    monkeypatch.setattr(D, "sa_quotes", lambda ts: {t: {"price": 14740.0, "date": "2026-12-10", "uk": "x"} for t in ts})
    snap = D.live_snapshot(["ACGL", "BUD:RICHTER"], fetch=yahoo, fallback=["BUD:RICHTER", "ACGL"])
    assert snap["ACGL"]["price"] == 10.0 and snap["BUD:RICHTER"]["price"] == 14740.0  # ACGL not re-fetched


def test_stock_vs_index_uses_the_index_open_when_the_stock_filled_at_the_open():
    from dashboard import stock_vs_index
    ledger = [{"date": "2026-10-01", "fill_close_date": "2026-10-01", "ticker": "A", "side": "BUY", "shares": "10",
               "cash_change_usd": "-1000", "reason": "x [order 1 filled at the open of 2026-10-01]"},
              {"date": "2026-10-02", "fill_close_date": "2026-10-01", "ticker": "B", "side": "BUY", "shares": "10",
               "cash_change_usd": "-1000", "reason": "priced on the previous close"}]
    state = {"holdings": {"A": {"market_value_usd": 1000.0}, "B": {"market_value_usd": 1000.0}}}
    spy = {"2026-10-01": 100.0, "2026-10-02": 125.0}
    rows = {r["ticker"]: r for r in stock_vs_index(ledger, state, spy, None, {"spy": {"2026-10-01": 80.0, "2026-10-02": 90.0}})}
    assert rows["A"]["vs_spy"] == -562.5  # 12.5 units bought at the 80 open -> 1562.5 now
    assert rows["B"]["vs_spy"] == -250    # priced on the 1 Oct close: 10 units at 100 -> 1250
    assert {r["ticker"]: r for r in stock_vs_index(ledger, state, spy, None)}["A"]["vs_spy"] == -250  # no opens: close
