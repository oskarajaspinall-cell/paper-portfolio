import pytest

import entry_watch as EW


def dec(**k):
    d = {"ticker": "ABC", "decision": "AVOID", "conviction": 3, "price_at_decision": 100.0}
    d.update(k)
    return d


def test_rows_from_decisions(cfg):
    val = {"fair_value": {"base": 110.0}}
    r = EW.row_from_decision(dec(entry_price=82.5, entry_basis="P/FCF 5y low [RA]"), "e.md", "2026-10-09", cfg, val, "USD")
    assert (r["entry_price"], r["source"], r["expires"]) == (82.5, "evaluator", "2027-01-07")
    m = EW.row_from_decision(dec(), "e.md", "2026-10-09", cfg, val, "USD")  # no evaluator price: anchor
    assert m["source"] == "mechanical" and m["entry_price"] == pytest.approx(110.0 * (1 - cfg["entry"]["margin_of_safety_pct"] / 100))
    assert EW.row_from_decision(dec(entry_price=None, entry_basis="quality falling"), "e", "2026-10-09", cfg, val) is None
    assert EW.row_from_decision(dec(conviction=2), "e", "2026-10-09", cfg, val) is None
    assert EW.row_from_decision(dec(decision="BUY", conviction=4), "e", "2026-10-09", cfg, val) is None
    assert EW.row_from_decision(dec(), "e", "2026-10-09", cfg, {"fair_value": {"base": 100.0}})["entry_price"] == pytest.approx(100.0 * (1 - cfg["entry"]["margin_of_safety_pct"] / 100))
    assert EW.row_from_decision(dec(), "e", "2026-10-09", cfg, {"fair_value": {"base": 130.0}}) is None  # 104 above price


def test_upsert_replaces_and_removes():
    rows = [{"ticker": "ABC", "entry_price": 80}, {"ticker": "XYZ", "entry_price": 10}]
    assert EW.upsert(rows, {"ticker": "ABC", "entry_price": 75}, "ABC") == [{"ticker": "XYZ", "entry_price": 10},
                                                                         {"ticker": "ABC", "entry_price": 75}]
    assert EW.upsert(rows, None, "ABC") == [{"ticker": "XYZ", "entry_price": 10}]


def test_daily_check_hits_and_expiry():
    rows = [{"ticker": "HIT", "entry_price": "80", "expires": "2027-01-01"},
            {"ticker": "FAR", "entry_price": "50", "expires": "2027-01-01"},
            {"ticker": "OLD", "entry_price": "999", "expires": "2026-10-01"}]
    closes = {"HIT": 79.5, "FAR": 100.0, "OLD": 1.0}
    live, hits, _ = EW.check(rows, lambda t: {"close": closes[t], "date": "2026-10-09"}, "2026-10-10")
    assert [r["ticker"] for r in live] == ["HIT", "FAR"] and [h["ticker"] for h in hits] == ["HIT"]
    assert hits[0]["hit_date"] == "2026-10-09" and live[1]["pct_to_entry"] == pytest.approx(-50.0)


def test_close_to_entry_band():
    rows = [{"ticker": "NEAR", "entry_price": "95", "expires": "2027-01-01"},
            {"ticker": "HIT", "entry_price": "80", "expires": "2027-01-01", "near_since": "2026-10-01"},
            {"ticker": "LEFT", "entry_price": "50", "expires": "2027-01-01", "near_since": "2026-10-01"},
            {"ticker": "EDGE", "entry_price": "90", "expires": "2027-01-01"}]
    closes = {"NEAR": 100.0, "HIT": 79.0, "LEFT": 100.0, "EDGE": 100.0}
    live, hits, entered = EW.check(rows, lambda t: {"close": closes[t], "date": "2026-10-09"}, "2026-10-09", 10)
    by = {r["ticker"]: r for r in live}
    assert [r["ticker"] for r in entered] == ["NEAR", "EDGE"]  # HIT was already in the band: no second alert
    assert by["NEAR"]["near_since"] == "2026-10-09" and by["HIT"]["near_since"] == "2026-10-01"
    assert by["LEFT"]["near_since"] == ""  # left the band
    assert [r["ticker"] for r in EW.near(live, 10)] == ["HIT", "NEAR", "EDGE"]  # -10.0% is inside
    _, _, again = EW.check(live, lambda t: {"close": closes[t], "date": "2026-10-10"}, "2026-10-10", 10)
    assert again == []


def test_why_not_yet_reads_rationale(tmp_path, monkeypatch):
    ev = tmp_path / "e.md"
    ev.write_text('x\n```json\n{"rationale": "' + "Leverage is rising. " * 20 + '"}\n```\n')
    monkeypatch.setattr(EW, "ROOT", tmp_path)
    w = EW.why_not_yet({"evaluation": "e.md"}, 60)
    assert w.startswith("Leverage is rising.") and w.endswith("…") and len(w) <= 60
    assert EW.why_not_yet({"evaluation": "missing.md"}) == ""


def test_intraday_window(cfg):
    import datetime as dt
    assert EW.in_check_window(dt.datetime(2026, 10, 9, 10, 31), cfg)       # Friday 10:31 New York
    assert not EW.in_check_window(dt.datetime(2026, 10, 9, 9, 31), cfg)    # the UK-time run an hour early
    assert not EW.in_check_window(dt.datetime(2026, 10, 10, 10, 31), cfg)  # Saturday


def test_intraday_hits_us_only_and_today_only():
    from common import DataError
    rows = [{"ticker": "HIT", "entry_price": "50"}, {"ticker": "ABOVE", "entry_price": "50"},
            {"ticker": "STALE", "entry_price": "50"}, {"ticker": "NSE:TCS", "entry_price": "9999"},
            {"ticker": "GONE", "entry_price": "50"}, {"ticker": "OLD", "entry_price": "50", "expires": "2026-01-01"}]
    px = {"HIT": (49.5, "2026-10-09"), "ABOVE": (51.0, "2026-10-09"), "STALE": (10.0, "2026-10-08"),
          "OLD": (1.0, "2026-10-09")}

    def price(t):
        if t not in px:
            raise DataError("u", "f", "none")
        p, d = px[t]
        return {"price": p, "date": d, "time": f"{d}T10:31:00-04:00", "url": "u"}
    hits, notes = EW.intraday_hits(rows, price, "2026-10-09")
    assert [h["ticker"] for h in hits] == ["HIT"] and hits[0]["intraday"] and hits[0]["time"] == "10:31 ET"
    assert any("STALE" in n for n in notes) and any("GONE" in n for n in notes)  # TCS (not US) never fetched


def test_daily_check_keeps_unresearched_intraday_hits():
    old = [{"ticker": "A", "intraday": True}, {"ticker": "B", "intraday": True}]
    pending = {"A"}  # B's row was replaced by a re-research
    kept = EW.merge_hits([{"ticker": "C"}], [h for h in old if h["ticker"] in pending])
    assert [h["ticker"] for h in kept] == ["C", "A"]


def test_entry_research_todo(tmp_path):
    import entry_research as ER
    (tmp_path / "research" / "DONE").mkdir(parents=True)
    (tmp_path / "research" / "DONE" / "2026-10-09-evaluation.md").write_text("x")
    st = {"holdings": {"HELD": {}}, "entry_hits": [
        {"ticker": "A", "intraday": True}, {"ticker": "HELD", "intraday": True}, {"ticker": "DONE", "intraday": True},
        {"ticker": "CLOSE"}, {"ticker": "B", "intraday": True}, {"ticker": "C", "intraday": True}]}
    assert [h["ticker"] for h in ER.todo(st, "2026-10-09", 3, tmp_path)] == ["A", "B", "C"]
    (tmp_path / "runs" / "2026-10-09-entry").mkdir(parents=True)
    (tmp_path / "runs" / "2026-10-09-entry" / "done-X").write_text("")
    assert [h["ticker"] for h in ER.todo(st, "2026-10-09", 3, tmp_path)] == ["A", "B"]  # daily cap


def test_entry_hit_reason():
    import weekly_run as wr
    assert "traded at 49.5 at 10:31 ET" in wr.entry_hit_reason({"entry_price": 50, "close": 49.5, "intraday": True,
                                                                 "time": "10:31 ET", "hit_date": "2026-10-09"})
    assert "closed at 49.5 on 2026-10-09" in wr.entry_hit_reason({"entry_price": 50, "close": 49.5, "hit_date": "2026-10-09"})


def test_a_bounced_hit_stays_pending_until_researched():
    rows = [{"ticker": "A", "hit_date": "2026-10-28", "last_close": "190", "entry_price": "175"},   # hit, then bounced
            {"ticker": "B", "hit_date": "", "last_close": "50", "entry_price": "40"},               # never hit
            {"ticker": "C", "hit_date": "2026-11-01", "last_close": "9", "entry_price": "10"}]      # held now
    assert [h["ticker"] for h in EW.pending_hits(rows, {"C"})] == ["A"]


def test_intraday_hit_upgrades_a_waiting_daily_hit():
    merged = EW.merge_hits([{"ticker": "UHS", "hit_date": "2026-10-28"}],
                           [{"ticker": "UHS", "intraday": True, "time": "10:30 ET"}, {"ticker": "X", "intraday": True}])
    assert [h["ticker"] for h in merged] == ["UHS", "X"] and merged[0]["intraday"] and merged[0]["hit_date"] == "2026-10-28"


def test_rehit_research_is_logged_as_a_conversion(cfg, tmp_path, monkeypatch):
    monkeypatch.setattr(EW, "WATCH", tmp_path / "entry_watch.csv")
    EW.write([{"ticker": "A", "entry_price": "80", "hit_date": "2026-11-10", "points_short": "1.0"}], EW.WATCH)
    monkeypatch.setattr(EW, "read", lambda path=None: [dict(r) for r in __import__("csv").DictReader(EW.WATCH.open())])
    monkeypatch.setattr(EW, "write", lambda rows, path=None: None)
    d = {"ticker": "A", "decision": "AVOID", "conviction": 3, "entry_price": None, "position_type": "CORE"}
    from pathlib import Path
    assert EW.record_decision(d, Path("research/A/2026-11-16-evaluation.md"), "2026-11-16", cfg) is None
    log = (tmp_path / "entry_conversions.csv").read_text().splitlines()
    assert log[1] == "2026-11-16,A,2026-11-10,80,1.0,AVOID,3"


def test_points_short_is_blank_when_it_cannot_be_scored(cfg, tmp_path):
    assert EW.points_short({"position_type": "CORE", "price_at_decision": 100.0}, tmp_path / "2026-11-16-evaluation.md", cfg) == ""


def test_a_hit_too_far_from_4_is_dated_but_not_researched():
    q = lambda t: {"close": 70.0, "date": "2026-11-17", "price": 70.0, "time": "2026-11-17 10:30", "url": "u"}  # noqa: E731
    mk = lambda short: [{"ticker": "A", "entry_price": "80", "points_short": short, "expires": "2027-01-01"}]  # noqa: E731
    live, hits, _ = EW.check(mk("2.0"), q, "2026-11-17", skip_short=2)
    assert not hits and live[0]["skipped_hit_date"] == "2026-11-17" and not live[0].get("hit_date")
    assert not EW.intraday_hits(mk("2.0"), q, "2026-11-17", skip_short=2)[0]
    for short, skip in (("1.0", 2), ("", 2), ("3.0", None), ("3.0", 0)):  # one point short, unscored, or the rule off: researched
        assert [h["ticker"] for h in EW.check(mk(short), q, "2026-11-17", skip_short=skip)[1]] == ["A"]


def test_scorecard_sets_the_entry_price(cfg, monkeypatch):
    val = {"fair_value": {"base": 110.0}}
    r = EW.row_from_decision(dec(entry_price=82.5), "e.md", "2026-11-18", cfg, val, "USD", sc=71.0)
    assert (r["entry_price"], r["source"]) == (71.0, "scorecard")  # the scorecard beats the evaluator's and the 85% anchor
    assert EW.row_from_decision(dec(), "e.md", "2026-11-18", cfg, val, "USD", sc=None) is None  # a buy at no price: not watched
    assert EW.row_from_decision(dec(), "e.md", "2026-11-18", cfg, val, "USD", sc="")["source"] == "mechanical"  # unscorable

    import scorecard as S
    cfg["core"]["min_buy_conviction"] = 4
    monkeypatch.setattr(S, "inputs_for", lambda p: ({"t": 1}, {}))
    monkeypatch.setattr(S, "calibration_offset", lambda: 0.0)
    monkeypatch.setattr(S, "score", lambda d, t, v, c, o: {"conviction": 4 if d["price_at_decision"] <= 80 else 3})
    assert EW.scorecard_entry(dec(position_type="CORE"), None, cfg) == 80.0      # highest price that scores a 4
    monkeypatch.setattr(S, "score", lambda d, t, v, c, o: {"conviction": 3})
    assert EW.scorecard_entry(dec(position_type="CORE"), None, cfg) is None


def _hist(closes, vol=1000, down_vol=None):
    rows = []
    for i, c in enumerate(closes):
        v = down_vol if down_vol and i and c < closes[i - 1] else vol
        rows.append({"date": f"2026-{1 + i // 28:02d}-{1 + i % 28:02d}", "close": c, "high": c * 1.01, "low": c * 0.99, "volume": v})
    return {"rows": rows}


def test_support_states_holding_broken_and_cleared(cfg, tmp_path):
    flat = [100 + (i % 10) * 0.3 for i in range(220)]                       # resting just above its averages
    fall = [100 + (i % 10) * 0.5 for i in range(200)] + [97 - i for i in range(20)]  # through its lows on heavy selling
    hist = {"HOLD": _hist(flat), "KNIFE": _hist(fall, down_vol=3000)}
    rows = [{"ticker": "HOLD", "entry_price": "98", "pct_to_entry": "-2", "last_close": "100", "currency": "USD", "last_close_date": "d"},
            {"ticker": "KNIFE", "entry_price": "76", "pct_to_entry": "-1", "last_close": "78", "currency": "USD", "last_close_date": "d"},
            {"ticker": "FAR", "entry_price": "50", "pct_to_entry": "-50", "support": "1", "support_state": "holding"}]
    touches = EW.support_states(rows, lambda t: hist[t], cfg["entry_timing"], 10)
    by = {r["ticker"]: r for r in rows}
    assert by["HOLD"]["support_state"] == "holding" and by["HOLD"]["support"] != ""
    assert by["KNIFE"]["support_state"] == "broken" and EW.support_label(by["KNIFE"]) == "broken: still falling"
    assert by["FAR"]["support_state"] == "" and by["FAR"]["support"] == ""       # left the band: cleared
    assert sorted(t["state"] for t in touches) == ["broken", "holding"]
    log = tmp_path / "t.csv"
    EW.log_touches(touches, log)
    EW.log_touches(touches, log)                                                # same day twice: logged once
    assert len(EW.read(log)) == 2


def test_support_states_no_history_never_blocks(cfg):
    rows = [{"ticker": "X", "entry_price": "98", "pct_to_entry": "-2"}]
    def boom(t):
        raise EW.DataError("u", "f", "no data")
    assert EW.support_states(rows, boom, cfg["entry_timing"], 10) == [] and rows[0]["support_state"] == ""
