import json
import shutil

import pytest

import decision_log as dl
import weekly_run as wr
from common import DataError
from conftest import FakeMarket
from portfolio import empty_state, mark
from weekly_scan import events_in_window, price_move, reference_close, scan, tactical_exit, trigger_hits, window


def rows(pairs):
    return [{"date": d, "close": c, "high": c, "low": c} for d, c in pairs]


H = rows([("2026-09-03", 100), ("2026-09-04", 100), ("2026-09-08", 104), ("2026-09-09", 93), ("2026-09-10", 88),
          ("2026-09-11", 112), ("2026-09-14", 96)])


# ------------------------------------------------------------------ reference close + window
def test_reference_close_last_close_before_previous_run():
    ref = reference_close(H, "2026-09-05", "2026-08-01")
    assert ref["date"] == "2026-09-04" and [r["date"] for r in window(H, ref)][0] == "2026-09-08"


def test_reference_close_uses_entry_if_opened_after_last_run():
    assert reference_close(H, "2026-09-05", "2026-09-09")["date"] == "2026-09-09"
    assert reference_close(H, None, "2026-09-03")["date"] == "2026-09-03"


# ------------------------------------------------------------------ flag rule 1: price move beyond +/-8%
@pytest.mark.parametrize("closes,flag", [([104, 107.9], False), ([104, 108.1], True), ([96, 91.9], True),
                                         ([92, 100], False), ([120, 101], True)])
def test_price_move_flag(closes, flag):
    ref = {"date": "2026-09-04", "close": 100}
    win = rows([(f"2026-09-0{5 + i}", c) for i, c in enumerate(closes)])
    assert price_move(ref, win, 8)["flag"] is flag


# ------------------------------------------------------------------ flag rule 2: earnings / filing in window
def test_events_in_window():
    ev = [{"date": "2026-09-04"}, {"date": "2026-09-08"}, {"date": "2026-09-14"}, {"date": "2026-10-06"}]
    assert [e["date"] for e in events_in_window(ev, "2026-09-04", "2026-10-06")] == ["2026-09-08", "2026-09-14"]


# ------------------------------------------------------------------ flag rule 3: core trigger hit
def test_trigger_hits():
    stats = {"grossMargin": {"value": 43.0}, "roic": {"value": 60.0}}
    trig = [{"text": "GM < 44", "check": {"source": "statistics", "field": "grossMargin", "op": "<", "value": 44}},
            {"text": "ROIC > 100", "check": {"source": "statistics", "field": "roic", "op": ">", "value": 100}},
            {"text": "Debt rises", "check": {"source": "statistics", "field": "debtEbitda", "op": ">", "value": 3}},
            {"text": "Services growth stalls"}]
    hits, unchecked = trigger_hits(trig, stats)
    assert [h["field"] for h in hits] == ["grossMargin"]
    assert len(unchecked) == 2 and "data unavailable: debtEbitda" in unchecked[0]


# ------------------------------------------------------------------ mechanical tactical exits at the FIRST crossing close
PLAN = {"target": 110, "stop": 90, "time_limit": "2026-12-01"}


def test_stop_fills_at_first_crossing_close_even_on_gap():
    ex = tactical_exit(window(H, H[1]), PLAN, "2026-09-20")
    assert ex["fill_date"] == "2026-09-10" and ex["close"] == 88 and "stop" in ex["why"]  # gapped below 90: fill 88


def test_target_fills_at_first_crossing_close():
    ex = tactical_exit(window(H, H[1]), dict(PLAN, stop=80), "2026-09-20")
    assert ex["fill_date"] == "2026-09-11" and ex["close"] == 112 and "target" in ex["why"]


def test_first_crossing_wins_when_both_levels_crossed():
    ex = tactical_exit(window(H, H[1]), dict(PLAN, stop=94, target=111), "2026-09-20")
    assert ex["fill_date"] == "2026-09-09" and ex["close"] == 93  # stop crossed before the later target


def test_time_limit_exit_at_last_close_and_ignores_later_crossings():
    ex = tactical_exit(window(H, H[1]), dict(PLAN, stop=80, target=200, time_limit="2026-09-09"), "2026-09-20")
    assert ex["fill_date"] == "2026-09-14" and ex["close"] == 96 and "time limit" in ex["why"]
    assert tactical_exit(window(H, H[1]), dict(PLAN, stop=80, target=200), "2026-09-20") is None


# ------------------------------------------------------------------ full scan with fake market
class ScanMarket(FakeMarket):
    def __init__(self, hist, cfg):
        super().__init__({t: (r[-1]["close"], "USD", "Technology") for t, r in hist.items()}, cfg, asof="2026-09-20",
                         close_date="2026-09-14")
        self.hist = hist

    def history(self, t):
        news = [{"title": f"{t} wins big contract", "source": "Reuters", "ago": "2 days ago", "url": f"https://x/{t}/1"},
                {"title": f"{t} price target raised at UBS", "source": "TheFly", "ago": "1 day ago", "url": f"https://x/{t}/2"}]
        return {"url": f"https://stockanalysis.com/fake/{t}/history/", "currency": "USD", "rows": self.hist[t], "news": news}


class ScanFetcher:
    def __init__(self, events=None, stats=None):
        self.events, self.stats, self.calls = events or {}, stats or {}, []

    def section(self, t, page):
        self.calls.append((t, page))
        if page == "filings":
            return {"source_url": f"https://stockanalysis.com/fake/{t}/filings/", "data": {"events": self.events.get(t, [])}}
        return {"source_url": f"https://stockanalysis.com/fake/{t}/statistics/", "data": self.stats.get(t, {})}


def holding(t, ptype, shares, **kw):
    h = {"type": ptype, "shares": shares, "currency": "USD", "sector": "S-" + t, "conviction": 3, "cost_basis_usd": 0,
         "entry_close_date": "2026-09-01", "market_value_usd": 0.0, "triggers": None, "exit_plan": None}
    h.update(kw)
    return h


def test_scan_end_to_end(cfg):
    flat = rows([("2026-09-04", 100), ("2026-09-08", 101), ("2026-09-14", 102)])
    hist = {"QUIET": flat, "MOVER": rows([("2026-09-04", 100), ("2026-09-10", 115), ("2026-09-14", 106)]),
            "TRIG": flat, "EARN": flat, "TAC": H, "BIG": flat}
    trig = [{"text": "GM < 44", "check": {"source": "statistics", "field": "grossMargin", "op": "<", "value": 44}},
            {"text": "ROIC < 10", "check": {"source": "statistics", "field": "roic", "op": "<", "value": 10}}]
    s = empty_state(cfg)
    s["last_scan"] = "2026-09-05"
    s["holdings"] = {"QUIET": holding("QUIET", "CORE", 50, triggers=trig), "MOVER": holding("MOVER", "CORE", 50),
                     "TRIG": holding("TRIG", "CORE", 50, triggers=trig), "EARN": holding("EARN", "CORE", 50),
                     "TAC": holding("TAC", "TACTICAL", 30, exit_plan=PLAN), "BIG": holding("BIG", "CORE", 200)}
    s["cash_usd"] = 60000
    mkt = ScanMarket(hist, cfg)
    f = ScanFetcher(events={"EARN": [{"date": "2026-09-10", "title": "Q3", "types": ["earnings_release"]}]},
                    stats={"QUIET": {"grossMargin": {"value": 50}, "roic": {"value": 30}},
                           "TRIG": {"grossMargin": {"value": 40}, "roic": {"value": 30}}})
    res = scan(s, mkt, f, cfg, "2026-09-20")
    assert res["reinitiate"] == ["TRIG"]
    assert sorted(res["review"]) == ["EARN", "MOVER"]
    assert [u["ticker"] for u in res["unflagged"]] == ["QUIET"] and "no material change" in res["unflagged"][0]["line"]
    assert res["exits"][0]["ticker"] == "TAC" and res["exits"][0]["fill_date"] == "2026-09-10"
    assert ("TAC", "filings") not in f.calls  # exited mechanically: nothing else looked up
    req = {r["ticker"]: r for r in res["mechanical_requests"]}
    assert req["TAC"] == {"ticker": "TAC", "action": "SELL", "position_type": "TACTICAL", "fill_date": "2026-09-10",
                          "reason": req["TAC"]["reason"]}
    assert req["BIG"]["action"] == "TRIM" and req["BIG"]["target_weight_pct"] == 15  # 20.4k of ~95k > 15%
    mover = next(f for f in res["flagged"] if f["ticker"] == "MOVER")
    assert [h["title"] for h in mover["figures"]["recent_headlines"]] == ["MOVER wins big contract"]  # rating dropped
    assert all("recent_headlines" not in u for u in res["unflagged"])


# ------------------------------------------------------------------ decision log
EVAL = """# Evaluation
## Bear case
x [Likely]
## Bull case
y [Likely]
## Decision
```json
{"ticker": "AAA", "decision": "%s", "position_type": "CORE", "conviction": %d, "price_at_decision": 100,
 "price_date": "2026-01-05", "research_note": "n", "rationale": "r", "thesis": "t"}
```
"""


class DLMarket:
    """quote(ticker, on_or_before) from a hand-made price table."""

    def __init__(self, cfg, table):
        self.cfg, self.table = cfg, table

    def quote(self, t, d):
        pts = [(k, v) for k, v in sorted(self.table[t].items()) if k <= d]
        if not pts:
            raise DataError("https://stockanalysis.com/x/", "history.close", "too old")
        return {"close": pts[-1][1], "price_usd": pts[-1][1], "currency": "USD", "date": pts[-1][0]}


def test_decision_log_record_update_and_hits(cfg, tmp_path, monkeypatch):
    monkeypatch.setattr(dl, "ROOT", tmp_path)
    (tmp_path / "e1.md").write_text(EVAL % ("BUY", 4))
    (tmp_path / "e2.md").write_text(EVAL % ("AVOID", 2))
    table = {"AAA": {"2026-01-05": 100, "2026-02-05": 110, "2026-04-03": 95},
             "SPY": {"2026-01-05": 500, "2026-02-05": 510, "2026-04-03": 520}}
    m = DLMarket(cfg, table)
    rows_ = dl.record([str(tmp_path / "e1.md"), str(tmp_path / "e2.md")], m, "2026-01-10", [])
    rows_ = dl.record([str(tmp_path / "e1.md")], m, "2026-01-10", rows_)  # idempotent
    assert len(rows_) == 2 and rows_[0]["spy_close"] == 500
    dl.update(rows_, m, "2026-04-10")
    buy, avoid = rows_
    assert buy["ret_1m"] == 10.0 and buy["spy_1m"] == 2.0 and buy["excess_1m"] == 8.0 and buy["hit_1m"] == 1
    assert avoid["hit_1m"] == 0                               # AVOID was wrong: stock beat SPY
    assert buy["hit_3m"] == 0 and avoid["hit_3m"] == 1        # -5% vs +4%: BUY wrong, AVOID right
    assert buy.get("ret_6m", "") == ""                        # not matured yet
    t = dl.hit_table(rows_)
    assert "| All decisions | 2 | 1/2 (50%) | 1/2 (50%) | – | – |" in t
    assert "| Conviction 4 | 1 | 1/1 (100%) | 0/1 (0%) | – | – |" in t
    assert "| TACTICAL | 0 |" in t


def test_decision_log_old_horizon_is_unavailable_not_guessed(cfg):
    r = [{"ticker": "AAA", "decision": "BUY", "price_date": "2026-01-05", "price_usd": 100, "spy_close": 500}]
    notes = dl.update(r, DLMarket(cfg, {"AAA": {"2027-01-01": 1}, "SPY": {"2027-01-01": 1}}), "2027-06-01")
    assert r[0]["ret_1m"] == "n/a" and "data unavailable" in notes[0]


# ------------------------------------------------------------------ weekly run: failure applies nothing
@pytest.fixture
def fake_repo(tmp_path, monkeypatch):
    monkeypatch.setattr(wr, "pick_gate", lambda *a: None)  # 2026-12-07 pre-screen of weekly picks: no network in tests
    port = tmp_path / "portfolio"
    port.mkdir()
    (port / "state.json").write_text(json.dumps({"holdings": {}, "cash_usd": 100000.0}))
    (port / "ledger.csv").write_text("date\n")
    (tmp_path / "reports" / "screen").mkdir(parents=True)
    (tmp_path / "research").mkdir()
    monkeypatch.setattr(wr, "ROOT", tmp_path)
    return tmp_path


def make_sh(root, scan, calls, fail_on=None):
    def sh(args, log, timeout=None):
        cmd = " ".join(args)
        calls.append(cmd)
        if fail_on and fail_on in cmd:
            raise wr.StepFailed(f"simulated failure in {fail_on}")
        run = root / "runs" / "2026-10-10"
        if "weekly_scan.py" in cmd:
            (run / "scan.json").write_text(json.dumps(scan))
            (run / "requests-mechanical.json").write_text(json.dumps(scan["mechanical_requests"]))
        if "portfolio.py submit" in cmd:  # pretend a trade was applied
            (root / "portfolio" / "ledger.csv").write_text("date\n2026-10-10,TAC,SELL\n")
            (root / "portfolio" / "state.json").write_text(json.dumps({"holdings": {}, "cash_usd": 1.0}))
            (run / "submit-mechanical.json").write_text(json.dumps({"applied": [{"ticker": "TAC"}], "rejected": []}))
        return ""
    return sh


SCAN_QUIET = {"reinitiate": [], "review": [], "unflagged": [{"ticker": "Q", "line": "Q: no material change"}],
              "exits": [{"ticker": "TAC"}], "mechanical_requests": [{"ticker": "TAC", "action": "SELL"}]}


def test_run_makes_no_model_calls_for_unflagged_or_exits(fake_repo, monkeypatch):
    calls, agents = [], []
    monkeypatch.setattr(wr, "sh", make_sh(fake_repo, SCAN_QUIET, calls))
    assert wr.run("2026-10-10", False, 0, agent=lambda *a: agents.append(a)) == 0
    assert [a[0] for a in agents] == []  # quiet week; the weekly macro view is skipped in residual cash mode (V2.3)
    assert any("portfolio.py submit" in c and "requests-mechanical.json" in c for c in calls)


def test_run_reinitiates_fired_core_trigger(fake_repo, monkeypatch):
    scan_ = dict(SCAN_QUIET, reinitiate=["TRIG"], exits=[], mechanical_requests=[])
    (fake_repo / "portfolio" / "state.json").write_text(json.dumps({"holdings": {"TRIG": {"type": "CORE"}}}))
    calls = []
    base_sh = make_sh(fake_repo, scan_, calls)

    def sh(args, log, timeout=None):  # the SEC delta step reports a written file
        return "OK research/TRIG/sec-delta-2026-10-10.md" if "sec_delta.py" in " ".join(args) else base_sh(args, log, timeout)
    monkeypatch.setattr(wr, "sh", sh)
    seen, prompts = [], []

    def agent(name, prompt, log):
        seen.append(name)
        prompts.append(prompt)
        d = fake_repo / "research" / "TRIG"
        d.mkdir(exist_ok=True)
        if name == "researcher":
            (d / "2026-10-10.md").write_text("note")
        if name == "evaluator":
            (d / "2026-10-10-evaluation.md").write_text(EVAL.replace("AAA", "TRIG") % ("HOLD", 3))
        if name == "portfolio-manager":
            (fake_repo / "runs" / "2026-10-10" / "submit.json").write_text("{}")

    assert wr.run("2026-10-10", False, 0, agent=agent) == 0
    assert seen == ["researcher", "macro-overlay", "evaluator", "portfolio-manager"]  # no Monte Carlo (owner 2026-10-11)
    assert "Reason for review: tripwire." in prompts[0] and "flagged by: core or macro trigger fired" in prompts[0]
    assert "SEC filing delta: research/TRIG/sec-delta-2026-10-10.md" in prompts[0]
    assert "Reason for review: tripwire." in prompts[2]  # handling lives in evaluator.md (neutral prompts)


def test_failed_run_applies_no_trades_and_logs_error(fake_repo, monkeypatch):
    before = {p.name: p.read_bytes() for p in (fake_repo / "portfolio").iterdir()}
    monkeypatch.setattr(wr, "sh", make_sh(fake_repo, SCAN_QUIET, [], fail_on="decision_log.py update"))
    assert wr.run("2026-10-10", False, 0, agent=lambda *a: None) == 1
    after = {p.name: p.read_bytes() for p in (fake_repo / "portfolio").iterdir()}
    assert after == before  # the mechanical SELL that was "applied" mid-run is rolled back
    err = (fake_repo / "runs" / "2026-10-10" / "error.log").read_text()
    assert "FAILED at step: decision log" in err and "No trades from this run were applied" in err
    assert not (fake_repo / "runs" / "2026-10-10" / ".portfolio-backup").exists()


def test_paused_exits_without_changes(fake_repo, monkeypatch, tmp_path):
    monkeypatch.setattr(wr, "LOCK", tmp_path / "lock")
    (fake_repo / "PAUSED").write_text("")
    monkeypatch.setattr(wr, "sh", lambda *a: pytest.fail("no step may run while paused"))
    assert wr.main(["--asof", "2026-10-10"]) == 0
    assert not (fake_repo / "runs").exists()


def test_local_flag_runs_despite_paused(fake_repo, monkeypatch, tmp_path):
    monkeypatch.setattr(wr, "LOCK", tmp_path / "lock")
    (fake_repo / "PAUSED").write_text("")
    calls = []
    monkeypatch.setattr(wr, "sh", make_sh(fake_repo, SCAN_QUIET, calls))
    monkeypatch.setattr(wr, "claude_agent", lambda *a: None)
    assert wr.main(["--asof", "2026-10-10", "--local", "--max-new", "0"]) == 0
    assert any("weekly_scan.py" in c for c in calls)  # it ran


def test_recently_researched_counts_only_logged_decisions(tmp_path, monkeypatch):
    import screen
    monkeypatch.setattr(screen, "ROOT", tmp_path)
    (tmp_path / "research" / "AAPL").mkdir(parents=True)
    (tmp_path / "research" / "AAPL" / "2026-10-01.md").write_text("dry-run note")
    assert screen.recently_researched(90, "2026-10-07") == set()  # a note alone doesn't block
    (tmp_path / "portfolio").mkdir()
    (tmp_path / "portfolio" / "decisions.csv").write_text("date,ticker\n2026-10-01,LON:SHEL\n2026-01-01,MSFT\n")
    assert screen.recently_researched(90, "2026-10-07") == {"LON-SHEL"}
    (tmp_path / "portfolio" / "decisions.csv").write_text("date,ticker,type\n2026-10-01,LON:SHEL,CORE\n2026-10-02,AMD,TACTICAL\n")
    assert screen.recently_researched(90, "2026-10-07", "CORE") == {"LON-SHEL"}
    assert screen.recently_researched(90, "2026-10-07", "TACTICAL") == {"AMD"}


def test_report_lists_new_initiation_reasons(tmp_path):
    import weekly_report
    run = tmp_path / "run"
    run.mkdir()
    (run / "run.json").write_text(json.dumps({"decisions": [{"kind": "new", "ticker": "AMD", "decision": "AVOID",
        "conviction": 1, "rationale": "gap risk through the stop", "evaluation": "research/AMD/x.md"}]}))
    (tmp_path / "port").mkdir()
    md = weekly_report.build(run, "2026-10-07", tmp_path / "port")
    sec4 = md.split("## 4. Review notes")[1].split("## 5.")[0]
    assert "**AMD** new initiation → AVOID (conviction 1): gap risk through the stop" in sec4


def test_second_concurrent_review_refuses(fake_repo, monkeypatch, tmp_path):
    lock = tmp_path / "review.lock"
    monkeypatch.setattr(wr, "LOCK", lock)
    lock.mkdir()
    monkeypatch.setattr(wr, "sh", lambda *a: pytest.fail("must not run while another review holds the lock"))
    assert wr.main(["--asof", "2026-10-10", "--local"]) == 1
    lock.rmdir()


def test_parallel_initiations_skip_failures_and_continue(fake_repo, monkeypatch):
    import threading
    import time as _t
    picks = [{"ticker": f"N{i}", "type": "CORE", "score": 90 - i} for i in range(6)]
    (fake_repo / "reports" / "screen" / "2026-10-10.json").write_text(json.dumps({"picks": picks}))
    monkeypatch.setattr(wr, "sh", make_sh(fake_repo, dict(SCAN_QUIET, exits=[], mechanical_requests=[]), []))
    live, peak, pm_prompt = [0], [0], []
    lock = threading.Lock()

    def agent(name, prompt, log):
        t = prompt.split()[1].rstrip(",") if name != "portfolio-manager" else None
        if name == "portfolio-manager":
            pm_prompt.append(prompt)
            (fake_repo / "runs" / "2026-10-10" / "submit.json").write_text("{}")
            return
        if name == "evaluator":
            t = prompt.split()[1]
        with lock:
            live[0] += 1
            peak[0] = max(peak[0], live[0])
        _t.sleep(0.05)
        with lock:
            live[0] -= 1
        if t == "N2":
            raise wr.StepFailed("simulated researcher crash")
        d = fake_repo / "research" / t
        d.mkdir(exist_ok=True)
        if name == "researcher":
            (d / "2026-10-10.md").write_text("note")
        else:
            (d / "2026-10-10-evaluation.md").write_text(EVAL.replace("AAA", t) % ("AVOID", 1))

    assert wr.run("2026-10-10", False, None, agent=agent) == 0           # one failure did not cancel the week
    assert 1 < peak[0] <= 3                                               # ran in parallel, never more than 3
    m = json.loads((fake_repo / "runs" / "2026-10-10" / "run.json").read_text())
    assert [x["ticker"] for x in m["skipped"]] == ["N2"]
    assert sorted(d["ticker"] for d in m["decisions"]) == ["N0", "N1", "N3", "N4", "N5"]
    assert "N2" not in pm_prompt[0] and "N5" in pm_prompt[0]
    assert not (fake_repo / "research" / "N2" / "2026-10-10.md").exists()  # no half-finished docs


def test_reinitiation_failure_still_cancels_the_week(fake_repo, monkeypatch):
    scan_ = dict(SCAN_QUIET, reinitiate=["TRIG"], exits=[], mechanical_requests=[])
    (fake_repo / "portfolio" / "state.json").write_text(json.dumps({"holdings": {"TRIG": {"type": "CORE"}}}))
    monkeypatch.setattr(wr, "sh", make_sh(fake_repo, scan_, []))

    def agent(name, prompt, log):
        raise wr.StepFailed("researcher crashed")
    assert wr.run("2026-10-10", False, 0, agent=agent) == 1
    assert "reinitiate TRIG" in (fake_repo / "runs" / "2026-10-10" / "error.log").read_text()


def test_run_builds_dashboard_but_its_failure_is_not_fatal(fake_repo, monkeypatch):
    calls = []
    base = make_sh(fake_repo, SCAN_QUIET, calls)

    def sh(args, log, timeout=None):
        if "dashboard.py" in " ".join(args):
            calls.append("dashboard")
            raise wr.StepFailed("disk full")
        return base(args, log)
    monkeypatch.setattr(wr, "sh", sh)
    assert wr.run("2026-10-10", False, 0, agent=lambda *a: None) == 0
    assert "dashboard" in calls and "dashboard not updated" in (fake_repo / "runs" / "2026-10-10" / "run.log").read_text()


def test_dashboard_series_and_safe_embedding():
    import dashboard
    vals = [{"date": "2026-10-09", "total_usd": "100000", "spy_close": "500", "baseline_usd": ""},
            {"date": "2026-10-09", "total_usd": "99990", "spy_close": "500", "baseline_usd": "99990"},
            {"date": "2026-10-16", "total_usd": "102000", "spy_close": "505", "baseline_usd": "101000"}]
    s = dashboard.series(vals, 100000)
    assert [p["date"] for p in s] == ["2026-10-09", "2026-10-16"]          # last row per date
    assert s[1]["portfolio"] == pytest.approx(102) and s[1]["spy"] == pytest.approx(101)
    assert s[1]["baseline"] == pytest.approx(101)
    html = dashboard.render({"x": "</script><script>alert(1)</script>"})
    assert "</script><script>alert(1)" not in html                          # data can't break out of its tag


def test_decision_log_relabels_low_conviction_buys(real_cfg, tmp_path, monkeypatch):
    monkeypatch.setattr(dl, "ROOT", tmp_path)
    (tmp_path / "e.md").write_text(EVAL % ("BUY", 3))
    m = DLMarket(real_cfg, {"AAA": {"2026-01-05": 100}, "SPY": {"2026-01-05": 500}})
    rows = dl.record([str(tmp_path / "e.md")], m, "2026-01-10", [])
    assert rows[0]["decision"] == "AVOID" and "below the minimum 4" in rows[0]["note"]
    out = tmp_path / "d.csv"
    dl.write(rows, out)
    assert dl.read(out)[0]["note"].startswith("relabelled BUY->AVOID")


def macro_md(**over):
    d = {"macro_weight": "secondary", "macro_basis": "long-duration growth multiple is sensitive to real yields",
         "dominant_chain": "real yields -> discount rate -> multiple", "market_pricing": "breakevens 2.36%",
         "macro_bull": "real yields fall -> multiple +", "macro_bear": "real yields rise -> multiple -",
         "macro_tilt": {"direction": "toward bear", "size": "small", "reason": "real yields rising"},
         "refresh_triggers": [{"text": "10y real yield above 3.2%", "check": {"source": "fred", "series": "DFII10", "op": ">", "value": 3.2}},
                              {"text": "PBoC cuts the RRR"}],
         "sources": ["https://fred.stlouisfed.org/graph/fredgraph.csv?id=DFII10 (2026-10-05)"]}
    d.update(over)
    return MACRO_OK % json.dumps(d)


MACRO_OK = """# Macro overlay: X (X) — 2026-10-07
## Assessment
Real yields rose 0.7pp in 3 months [Certain] (https://fred.stlouisfed.org/graph/fredgraph.csv?id=DFII10, 2026-10-05).
## Overlay
```json
%s
```
"""


def test_check_macro_valid_and_invalid(real_cfg):
    from check_docs import check_macro
    assert check_macro(macro_md(), real_cfg)[0] == []
    assert check_macro(macro_md(macro_weight="context", dominant_chain=None, refresh_triggers=None), real_cfg)[0] == []
    assert any("macro_weight" in e for e in check_macro(macro_md(macro_weight="huge"), real_cfg)[0])
    assert any("refresh_triggers" in e for e in check_macro(macro_md(refresh_triggers=[{"text": "x"}]), real_cfg)[0])
    assert any("macro_tilt" in e for e in check_macro(macro_md(macro_tilt={"direction": "up"}), real_cfg)[0])
    bad = macro_md(refresh_triggers=[{"text": "a", "check": {"source": "bloomberg", "series": "X", "op": ">", "value": 1}}, {"text": "b"}])
    assert any("trigger check" in e for e in check_macro(bad, real_cfg)[0])
    bad_src = macro_md().replace("## Overlay", "See https://www.zerohedge.com/x [Guessing].\n## Overlay")
    assert any("not on the allowlist" in e for e in check_macro(bad_src, real_cfg)[0])


def test_fred_trigger_fires_only_in_window():
    from macro_data import fired, parse_csv
    rows = parse_csv("observation_date,DFII10\n2026-09-28,3.0\n2026-09-29,.\n2026-10-01,3.3\n2026-10-05,3.1\n", "u")
    assert [r["date"] for r in rows] == ["2026-09-28", "2026-10-01", "2026-10-05"]   # '.' = missing, skipped
    assert fired(rows, ">", 3.2, "2026-09-30", "2026-10-07") == {"date": "2026-10-01", "value": 3.3}
    assert fired(rows, ">", 3.2, "2026-10-02", "2026-10-07") is None
    assert fired(rows, "<", 3.05, None, "2026-10-07")["date"] == "2026-09-28"


def test_scan_macro_trigger_reinitiates_and_no_change_line(cfg, tmp_path, monkeypatch):
    import weekly_scan as ws
    monkeypatch.setattr("common.ROOT", tmp_path)
    for t in ("HOT", "CALM"):
        (tmp_path / "research" / t).mkdir(parents=True)
        (tmp_path / "research" / t / "2026-09-01-macro.md").write_text(macro_md())

    class Fred:
        def __init__(self, v): self.v = v
        def series(self, sid): return {"rows": [{"date": "2026-09-15", "value": self.v}]}

    hot = ws.macro_check("HOT", "2026-09-05", "2026-09-20", Fred(3.4))
    assert hot["fired"] and "DFII10 = 3.4" in hot["fired"][0] and hot["text_triggers"] == ["PBoC cuts the RRR"]
    calm = ws.macro_check("CALM", "2026-09-05", "2026-09-20", Fred(2.9))
    assert calm["fired"] == [] and "macro: no change" in calm["line"]
    assert ws.macro_check("NONE", None, "2026-09-20", Fred(9))["line"] is None   # no overlay: nothing to check


def test_macro_failure_never_blocks_research(fake_repo, monkeypatch):
    seen = []
    def agent(name, prompt, log):
        seen.append((name, prompt))
        d = fake_repo / "research" / "N0"
        d.mkdir(exist_ok=True)
        if name == "researcher":
            (d / "2026-10-10.md").write_text("note")
        elif name == "macro-overlay":
            raise wr.StepFailed("FRED unreachable")
        elif name == "evaluator":
            (d / "2026-10-10-evaluation.md").write_text(EVAL.replace("AAA", "N0") % ("AVOID", 1))
    (fake_repo / "runs" / "2026-10-10").mkdir(parents=True, exist_ok=True)
    monkeypatch.setattr(wr, "sh", lambda args, log, timeout=None: "")
    ev = wr.research_and_evaluate("N0", "CORE", "2026-10-10", wr.reason_text("screen"), agent, lambda m: None, fake_repo / "runs" / "2026-10-10")
    assert ev.name == "2026-10-10-evaluation.md"
    evaluator_prompt = next(p for n, p in seen if n == "evaluator")
    assert "macro overlay" not in evaluator_prompt                      # evaluated without it, not blocked


def test_dashboard_week_tile_spans_seven_days():
    import dashboard
    ser = [{"date": d, "portfolio": p, "spy": 100.0} for d, p in
           (("2026-10-02", 100.0), ("2026-10-05", 101.0), ("2026-10-09", 102.0), ("2026-10-13", 104.0))]
    w = dashboard.week_change(ser)
    assert w["from"] == "2026-10-05" and w["portfolio"] == pytest.approx(104 / 101 - 1)
    assert dashboard.week_change(ser[:1]) is None


@pytest.mark.parametrize("second_ep,expected", [(1050, 1050), (None, None)])
def test_second_opinion_downgrade_keeps_its_entry_price(tmp_path, monkeypatch, second_ep, expected):
    """2026-11-16 (LON:RR): a BUY downgraded to AVOID by the second opinion keeps that evaluator's entry price, so the
    near miss is watched; with no price from it, none is set."""
    (tmp_path / "research" / "XYZ").mkdir(parents=True)
    (tmp_path / "portfolio").mkdir()
    (tmp_path / "portfolio" / "state.json").write_text(json.dumps({"holdings": {}}))
    monkeypatch.setattr(wr, "ROOT", tmp_path)
    monkeypatch.setattr(wr, "check_doc", lambda *a: None)
    monkeypatch.setattr(wr, "sh", lambda *a, **k: "")
    monkeypatch.setattr(wr, "run_macro", lambda *a: False)

    def agent(name, prompt, log):
        d = tmp_path / "research" / "XYZ"
        if name == "researcher":
            (d / "2026-10-10.md").write_text("note")
        if name == "evaluator":
            second = "Independent second" in prompt
            body = {"decision": "AVOID" if second else "BUY", "conviction": 3 if second else 4}
            if second:
                body.update(entry_price=second_ep, entry_basis="back at the 5y median multiple")
            (d / ("2026-10-10-evaluation-2.md" if second else "2026-10-10-evaluation.md")).write_text(
                "# E\n```json\n" + json.dumps(body) + "\n```\n")
    ev = wr.research_and_evaluate("XYZ", "CORE", "2026-10-10", wr.reason_text("screen"), agent, lambda m: None, tmp_path)
    d = json.loads(ev.read_text().split("```json")[1].split("```")[0])
    assert d["decision"] == "AVOID" and d["entry_price"] == expected
    assert ("back at the 5y median" in d["entry_basis"]) == (expected is not None)


@pytest.mark.parametrize("decision,held", [("AVOID", False), ("BUY", False), ("HOLD", True)])
def test_no_monte_carlo_step(tmp_path, monkeypatch, decision, held):
    """Owner 2026-10-11: the Monte Carlo step is removed (usage). Research runs researcher -> evaluator only."""
    (tmp_path / "research" / "XYZ").mkdir(parents=True)
    (tmp_path / "portfolio").mkdir()
    (tmp_path / "portfolio" / "state.json").write_text(json.dumps({"holdings": {"XYZ": {}} if held else {}}))
    monkeypatch.setattr(wr, "ROOT", tmp_path)
    monkeypatch.setattr(wr, "check_doc", lambda *a: None)
    monkeypatch.setattr(wr, "sh", lambda *a, **k: "")
    monkeypatch.setattr(wr, "run_macro", lambda *a: False)
    names = []

    def agent(name, prompt, log):
        names.append(name)
        d = tmp_path / "research" / "XYZ"
        if name == "researcher":
            (d / "2026-10-10.md").write_text("note")
        if name == "evaluator":
            f = "2026-10-10-evaluation-2.md" if "Independent second" in prompt else "2026-10-10-evaluation.md"
            c = 3 if "Independent second" in prompt else 4
            (d / f).write_text("# E\n```json\n" + json.dumps({"decision": decision, "conviction": c}) + "\n```\n")
    ev = wr.research_and_evaluate("XYZ", "CORE", "2026-10-10", wr.reason_text("screen"), agent, lambda m: None, tmp_path)
    # a BUY gets an independent second opinion (2026-11-09); below 4 there it becomes AVOID
    assert names == ["researcher", "evaluator"] + (["evaluator"] if decision == "BUY" else [])
    assert not hasattr(wr, "run_montecarlo")
    if decision == "BUY":
        d = json.loads(ev.read_text().split("```json")[1].split("```")[0])
        assert d["decision"] == "AVOID" and d["conviction"] == 3 and d["second_opinion"]["conviction"] == 3


def test_fair_value_reached_fires_once_per_crossing(cfg):
    from weekly_scan import fair_value_reached
    fv = {"base": 100.0}
    assert not fair_value_reached(99.0, fv, None, "2026-10-09", cfg)
    assert fair_value_reached(100.0, fv, None, "2026-10-09", cfg)
    assert not fair_value_reached(100.0, None, None, "2026-10-09", cfg)  # no valuation: never
    prior = {"date": "2026-10-09", "close": 101.0}
    assert not fair_value_reached(105.0, fv, prior, "2026-10-16", cfg)   # already reviewed this crossing
    assert fair_value_reached(111.2, fv, prior, "2026-10-16", cfg)       # a further 10% rise re-arms
    assert fair_value_reached(102.0, fv, prior, "2027-01-08", cfg)       # 90 days later re-arms


def test_scan_fair_value_reinitiates_and_records(cfg, monkeypatch, tmp_path):
    import weekly_scan as WS
    flat = rows([("2026-09-04", 100), ("2026-09-08", 101), ("2026-09-14", 102)])
    s = empty_state(cfg)
    s["last_scan"] = "2026-09-05"
    text = [{"text": "Bookings growth below 4% for two quarters"}]
    s["holdings"] = {"FV": holding("FV", "CORE", 50, triggers=text), "LOW": holding("LOW", "CORE", 50, triggers=text)}
    s["cash_usd"] = 60000
    vals = {"FV": {"base": 101.5, "currency": "USD", "file": "research/FV/v.json", "asof": "2026-09-01"},
            "LOW": {"base": 150.0, "currency": "USD", "file": "research/LOW/v.json", "asof": "2026-09-01"}}
    monkeypatch.setattr(WS, "latest_base_fair_value", lambda t: vals[t])
    f = ScanFetcher(events={"LOW": [{"date": "2026-09-10", "title": "Q3", "types": ["earnings_release"]}]}, stats={})
    res = scan(s, ScanMarket({"FV": flat, "LOW": flat}, cfg), f, cfg, "2026-09-20")
    assert res["reinitiate"] == ["FV"] and res["review"] == ["LOW"]
    fl = {x["ticker"]: x for x in res["flagged"]}
    assert any(r.startswith("FAIR VALUE:") and "not a sell signal" in r for r in fl["FV"]["reasons"])
    assert fl["LOW"]["figures"]["text_triggers"] == ["Bookings growth below 4% for two quarters"]
    WS.record_fv_reviews(res["fair_value_reached"], "2026-09-20")
    again = scan(s, ScanMarket({"FV": flat, "LOW": flat}, cfg), ScanFetcher(events={}, stats={}), cfg, "2026-09-27")
    assert again["reinitiate"] == []  # the crossing was reviewed


def test_decision_log_records_live_price_during_market_hours(cfg, tmp_path, monkeypatch):
    monkeypatch.setattr(dl, "ROOT", tmp_path)
    (tmp_path / "e1.md").write_text(EVAL % ("AVOID", 3))
    (tmp_path / "e2.md").write_text(EVAL % ("AVOID", 2))
    table = {"AAA": {"2026-01-05": 100, "2026-02-05": 110}, "SPY": {"2026-01-05": 500, "2026-02-05": 510}}
    m = DLMarket(cfg, table)

    def live(t):
        p = {"AAA": 88.0, "SPY": 498.0}[t]
        return {"ticker": t, "close": p, "date": "2026-01-06", "currency": "USD", "url": "u", "price_usd": p,
                "fx": None, "time": "2026-01-06T12:39:00-05:00"}
    r = dl.record([str(tmp_path / "e1.md")], m, "2026-01-06", [], live=live)[0]
    assert (r["price"], r["price_date"], r["price_usd"], r["spy_close"]) == (88.0, "2026-01-06", 88.0, 498.0)
    assert "price: live 88 USD at 12:39" in r["note"] and "the research used the" in r["note"]
    dl.update([r], m, "2026-03-10")
    assert r["ret_1m"] == 25.0  # 88 -> 110: measured from the live price, not the stale close
    r2 = dl.record([str(tmp_path / "e2.md")], m, "2026-01-06", [], live=lambda t: None)[0]  # market closed
    assert "price: live" not in r2["note"] and r2["spy_close"] == 500


def test_decision_log_reprice_intraday_rows(real_cfg):
    import datetime as dt
    rows = [{"date": "2026-10-09", "ticker": "AAA", "price": "171.31", "price_date": "2026-10-08", "currency": "USD",
             "price_usd": "171.31", "spy_close": "773.93", "note": "", "evaluation": "x", "ret_1m": ""},
            {"date": "2026-10-09", "ticker": "PRE", "price": "50", "price_date": "2026-10-08", "currency": "USD",
             "price_usd": "50", "spy_close": "773.93", "note": "", "evaluation": "y", "ret_1m": ""}]

    class M:
        cfg = real_cfg

        def price(self, t, p, d, c, u):
            return {"close": p, "date": d, "currency": c, "url": u, "price_usd": p}
    when = {"AAA": dt.datetime(2026, 10, 9, 16, 39, tzinfo=dt.timezone.utc),   # 12:39 New York: open
            "PRE": dt.datetime(2026, 10, 9, 13, 20, tzinfo=dt.timezone.utc)}   # 09:20: before the open
    bars = {"AAA": 149.93, "SPY": 771.5}
    out = dl.reprice(rows, "2026-10-09", M(), lambda r: when[r["ticker"]],
                     lambda t, w: {"price": bars[t], "date": "2026-10-09", "time": "2026-10-09T12:39:00-04:00",
                                   "currency": "USD", "url": "u"})
    assert out == ["AAA: 171.31 -> 149.93 at 12:39"]
    assert (rows[0]["price"], rows[0]["spy_close"], rows[0]["price_date"]) == (149.93, 771.5, "2026-10-09")
    assert "re-priced afterwards" in rows[0]["note"] and rows[1]["price"] == "50"


def test_funding_queue_swap_is_submitted_as_a_replacement(fake_repo, monkeypatch):
    q = [{"ticker": "WAIT", "added": "2026-10-08", "request": {"ticker": "WAIT", "action": "BUY", "position_type": "CORE",
                                                               "conviction": 4, "reason": "cheap"}}]
    (fake_repo / "portfolio" / "state.json").write_text(json.dumps({"holdings": {}, "cash_usd": 1.0, "funding_queue": q}))
    calls = []
    base_sh = make_sh(fake_repo, dict(SCAN_QUIET, exits=[], mechanical_requests=[]), calls)
    run = fake_repo / "runs" / "2026-10-10"

    def sh(args, log, timeout=None):
        cmd = " ".join(args)
        if "funding_queue.py brief" in cmd:
            (run / "funding-queue.md").write_text("brief")
            (run / "funding-queue.json").write_text(json.dumps({"buy": "WAIT", "candidates": ["WEAK"]}))
            calls.append(cmd)
            return "OK runs/2026-10-10/funding-queue.md"
        if "requests-swap.json" in cmd or "requests-mechanical.json" in cmd and "portfolio.py submit" in cmd:
            calls.append(cmd)  # (the default fake submit would overwrite state.json and its queue)
            return ""
        return base_sh(args, log, timeout)
    monkeypatch.setattr(wr, "sh", sh)
    seen = []

    def agent(name, prompt, log):
        seen.append(name)
        if name == "swap-reviewer":
            (run / "swap-review.md").write_text('```json\n{"swap": true, "buy": "WAIT", "replaces": "WEAK", '
                                                '"replacement_reason": "better business, cheaper"}\n```')

    assert wr.run("2026-10-10", False, 0, agent=agent) == 0
    assert seen == ["swap-reviewer"]
    req = json.loads((run / "requests-swap.json").read_text())[0]
    assert (req["ticker"], req["replaces"], req["replacement_reason"]) == ("WAIT", "WEAK", "better business, cheaper")
    assert any("portfolio.py submit" in c and "requests-swap.json" in c and "--at-market" in c for c in calls)


def test_funding_queue_problem_never_cancels_the_week(fake_repo, monkeypatch):
    calls = []
    monkeypatch.setattr(wr, "sh", make_sh(fake_repo, SCAN_QUIET, calls, fail_on="funding_queue.py review"))
    assert wr.run("2026-10-10", False, 0, agent=lambda *a: None) == 0


def test_discard_partial_removes_only_that_days_files(fake_repo):
    d = fake_repo / "research" / "LON-SHEL"
    d.mkdir(parents=True)
    keep = ["2026-10-09.md", "factsheet-2026-10-09.md", "2026-10-09-evaluation.md"]
    gone = ["2026-10-10.md", "2026-10-10-macro.md", "2026-10-10-valuation.json", "factsheet-2026-10-10.md",
            "sec-delta-2026-10-10.md"]
    for n in keep + gone:
        (d / n).write_text("x")
    wr.discard_partial("LON:SHEL", "2026-10-10")
    assert sorted(p.name for p in d.iterdir()) == sorted(keep)


def test_rerun_reuses_todays_checked_research(fake_repo, monkeypatch):
    d = fake_repo / "research" / "AAA"
    d.mkdir(parents=True)
    (d / "2026-10-10.md").write_text("note")
    (d / "2026-10-10-evaluation.md").write_text("eval")
    monkeypatch.setattr(wr, "check_doc", lambda kind, path, log: None)
    calls = []
    ev = wr.research_and_evaluate("AAA", "CORE", "2026-10-10", wr.reason_text("screen"), lambda *a: calls.append(a), lambda m: None,
                                  fake_repo / "runs" / "2026-10-10")
    assert ev == d / "2026-10-10-evaluation.md" and calls == []  # no agent called


def test_rolling_reviews_pick_the_oldest_research_first(fake_repo):
    for t, d in (("A", "2026-10-07"), ("B", "2026-10-17"), ("C", "2026-10-09"), ("D", "2026-10-08")):
        (fake_repo / "research" / t).mkdir(parents=True)
        (fake_repo / "research" / t / f"{d}-evaluation.md").write_text("x")
    state = {"holdings": {t: {"type": "CORE", "entry_date": "2026-10-08"} for t in "ABCDE"} |
             {"T": {"type": "TACTICAL"}}}
    # E has no research at all (oldest); A is being re-researched anyway this week
    assert wr.rolling_reviews(state, {"A"}, "2026-10-31", 3) == ["E", "D", "C"]
    assert wr.rolling_reviews(state, set(), "2026-10-31", 0) == []


def test_check_macro_country_risk(real_cfg):
    from check_docs import check_macro
    ok = {"country": "Brazil", "exposure": "meal vouchers ~10% of revenue", "currency": "BRL -7% on 26 Oct",
          "policy_rate": "Selic held at 13.75%", "politics": "Lula re-elected", "assessment": "toward bear, small"}
    assert check_macro(macro_md(country_risk=ok), real_cfg)[0] == []
    errs = check_macro(macro_md(country_risk={"country": "Brazil"}), real_cfg)[0]
    assert any("country_risk needs" in e for e in errs)
    # a wire report of a dated event is an allowed source; a random site is not
    md = macro_md(country_risk=ok).replace("2026-10-05).", "2026-10-05; https://www.reuters.com/world/x).", 1)
    assert check_macro(md, real_cfg)[0] == []
    assert any("allowlist" in e for e in check_macro(md.replace("reuters.com", "example.com"), real_cfg)[0])


def test_bcb_series_parses_and_drops_forward_filled_dates(tmp_path):
    import macro_data as M

    class F:
        dir = tmp_path

        def _get(self, url):
            assert "bcdata.sgs.432" in url
            return '[{"data":"03/11/2026","valor":"14.00"},{"data":"05/11/2026","valor":"13.75"},{"data":"05/12/2026","valor":"13.75"}]'

    got = M.bcb_series(F(), "432", "2026-11-08")
    assert got["id"] == "BCB432" and got["rows"][0] == {"date": "2026-11-03", "value": 14.0}
    s = M.summarise(got["id"], "Selic", got["rows"], got["source_url"], "2026-11-08")
    assert s["value"] == 13.75 and s["date"] == "2026-11-05"


def test_universe_excludes_sanctioned_markets():
    from universe import excluded
    assert excluded("MOEX:GMKN", "Russia", {"russia"}, {"MOEX"})
    assert excluded("LON:XYZ", "Russia", {"russia"}, set())
    assert not excluded("LON:SHEL", "United Kingdom", {"russia"}, {"MOEX"})


def test_reason_codes_are_neutral_and_enforced():
    import weekly_run as wr
    t = wr.reason_text("entry_hit", entry_price=50, price="closed at 49.5 on 2026-10-09")
    assert t.startswith("Reason for review: entry_hit.") and "49.5" in t
    assert wr.check_reason(t) == t
    import pytest
    with pytest.raises(ValueError):
        wr.reason_text("buy_this")
    with pytest.raises(wr.StepFailed):
        wr.check_reason("A temporary dip can be conviction 4. Decide BUY.")


def test_fair_value_reliability_flag():
    import valuation as V
    ok = {"price": 100, "fair_value": {"base": 130}, "methods": [
        {"status": "ok", "values": {"base": 120}}, {"status": "ok", "values": {"base": 140}}]}
    assert V.reliability(ok)["reliable"]
    wide = dict(ok, methods=[{"status": "ok", "values": {"base": 50}}, {"status": "ok", "values": {"base": 160}}])
    assert not V.reliability(wide)["reliable"]
    assert not V.reliability(dict(ok, fair_value={"base": 211}))["reliable"]   # > +100%
    assert not V.reliability(dict(ok, fair_value={"base": 1}))["reliable"]     # Mizrahi-style -99%
    assert not V.is_reliable(None)


def test_failed_run_keeps_finished_research_and_logs_its_decisions(fake_repo, monkeypatch):
    """2026-11-23 (owner): a failure at the portfolio-manager step undoes the trades but keeps the evaluations."""
    scan_ = dict(SCAN_QUIET, reinitiate=["TRIG"], exits=[], mechanical_requests=[])
    (fake_repo / "portfolio" / "state.json").write_text(json.dumps({"holdings": {"TRIG": {"type": "CORE"}}}))
    before = (fake_repo / "portfolio" / "state.json").read_bytes()
    calls = []
    monkeypatch.setattr(wr, "sh", make_sh(fake_repo, scan_, calls))

    def agent(name, prompt, log):
        d = fake_repo / "research" / "TRIG"
        d.mkdir(exist_ok=True)
        if name == "researcher":
            (d / "2026-10-10.md").write_text("note")
        if name == "evaluator":
            (d / "2026-10-10-evaluation.md").write_text(EVAL.replace("AAA", "TRIG") % ("HOLD", 3))
        if name == "portfolio-manager":
            raise wr.StepFailed("You've hit your session limit")
    assert wr.run("2026-10-10", False, 0, agent=agent) == 1
    assert (fake_repo / "portfolio" / "state.json").read_bytes() == before            # no trades
    assert (fake_repo / "research" / "TRIG" / "2026-10-10-evaluation.md").exists()    # research kept
    rec = [c for c in calls if "decision_log.py record" in c]
    assert rec and "research/TRIG/2026-10-10-evaluation.md" in rec[-1]               # logged after the restore
    err = (fake_repo / "runs" / "2026-10-10" / "error.log").read_text()
    assert "NOT acted on" in err and "research/TRIG/2026-10-10-evaluation.md" in err


def test_research_phase_then_trade_phase(fake_repo, monkeypatch):
    """2026-11-23 (owner): Saturday researches with no trades; Sunday's trades step runs the portfolio manager on it."""
    scan_ = dict(SCAN_QUIET, reinitiate=["TRIG"], exits=[], mechanical_requests=[])
    (fake_repo / "portfolio" / "state.json").write_text(json.dumps({"holdings": {"TRIG": {"type": "CORE"}}}))
    calls, seen = [], []
    monkeypatch.setattr(wr, "sh", make_sh(fake_repo, scan_, calls))

    def agent(name, prompt, log):
        seen.append(name)
        d = fake_repo / "research" / "TRIG"
        d.mkdir(exist_ok=True)
        if name == "researcher":
            (d / "2026-10-10.md").write_text("note")
        if name == "evaluator":
            (d / "2026-10-10-evaluation.md").write_text(EVAL.replace("AAA", "TRIG") % ("HOLD", 3))
        if name == "portfolio-manager":
            (fake_repo / "runs" / "2026-10-10" / "submit.json").write_text("{}")

    run = fake_repo / "runs" / "2026-10-10"
    assert wr.run("2026-10-10", False, 0, agent=agent, phase="research") == 0
    assert "portfolio-manager" not in seen and not any("portfolio.py submit" in c for c in calls)
    assert json.loads((run / "evals.json").read_text())["evals"] == [["reinitiation", "research/TRIG/2026-10-10-evaluation.md"]]
    seen.clear(); calls.clear()
    assert wr.run("2026-10-10", False, 0, agent=agent, phase="trade") == 0
    assert seen == ["portfolio-manager"] and not any("weekly_scan.py" in c for c in calls)
    assert any("decision_log.py record" in c and "TRIG" in c for c in calls)
    assert not (run / "evals.json").exists() and (run / "evals-traded.json").exists()   # never trades twice


def test_check_macro_home_market_country_risk(real_cfg, tmp_path):
    """2026-11-30 (owner): a home market with a 1%+ country risk premium needs the country check too (Yifeng)."""
    from check_docs import check_macro, home_currency
    ctx = macro_md(macro_weight="context", dominant_chain=None, refresh_triggers=None)
    assert any("country_risk is required" in e for e in check_macro(ctx, real_cfg, "CNY")[0])
    ok = {"country": "China", "exposure": "home market, all revenue", "assessment": "stable"}
    assert check_macro(macro_md(macro_weight="context", dominant_chain=None, refresh_triggers=None, country_risk=ok),
                       real_cfg, "CNY")[0] == []
    assert check_macro(ctx, real_cfg, "USD")[0] == [] and check_macro(ctx, real_cfg, "EUR")[0] == []
    (tmp_path / "factsheet-2026-11-28.md").write_text("Sector: X · Price ccy: HKD · Financials ccy: CNY · Market cap")
    (tmp_path / "factsheet-2026-12-05.md").write_text("Price ccy: USD")
    assert home_currency(tmp_path / "2026-11-28-macro.md") == "CNY"   # the fact sheet of that date, not a later one


def test_weekly_pick_gate_skips_only_what_prescreen_skips(cfg, monkeypatch):
    import prescreen
    monkeypatch.setattr(prescreen, "record", lambda row: None)
    verdicts = {"CHEAP": {"verdict": "PASS", "reason": "ok"}, "DEAR": {"verdict": "SKIP", "reason": "cannot reach 4"}}
    monkeypatch.setattr(prescreen, "check", lambda t, *a: verdicts[t] if t in verdicts else 1 / 0)
    cfg["screen"]["prescreen_weekly_picks"] = True
    assert wr.pick_gate("CHEAP", "2026-12-12", cfg) is None
    assert wr.pick_gate("DEAR", "2026-12-12", cfg) == "cannot reach 4"
    assert wr.pick_gate("BROKEN", "2026-12-12", cfg) is None          # a gate error researches, never blocks
    cfg["screen"]["prescreen_weekly_picks"] = False
    assert wr.pick_gate("DEAR", "2026-12-12", cfg) is None


def test_ruled_out_picks_are_replaced_from_the_reserve(fake_repo, monkeypatch):
    """Owner 2026-12-13: research the top N names that CAN reach conviction 4, not the top N minus the pre-screen's skips."""
    picks = [{"ticker": f"P{i}", "type": "CORE", "score": 90 - i} for i in range(3)]
    reserve = [{"ticker": f"R{i}", "type": "CORE", "score": 80 - i} for i in range(3)]
    (fake_repo / "reports" / "screen" / "2026-10-10.json").write_text(json.dumps({"picks": picks, "reserve": reserve}))
    monkeypatch.setattr(wr, "sh", make_sh(fake_repo, dict(SCAN_QUIET, exits=[], mechanical_requests=[]), []))
    monkeypatch.setattr(wr, "pick_gate", lambda t, *a: "cannot reach 4" if t in ("P1", "R0") else None)
    seen = []

    def agent(name, prompt, log):
        if name == "researcher":
            seen.append(prompt.split()[1].rstrip(","))
        raise wr.StepFailed("stop here")

    wr.run("2026-10-10", False, 3, agent=agent)
    assert sorted(seen) == ["P0", "P2", "R1"]   # P1 and R0 ruled out; R1 fills the third slot; R2 not needed
    m = json.loads((fake_repo / "runs" / "2026-10-10" / "run.json").read_text())
    assert [x["ticker"] for x in m["screened_out"]] == ["P1", "R0"]
