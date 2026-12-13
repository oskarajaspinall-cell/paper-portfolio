import scorecard as S

CFG = {"scorecard": {}, "funding_queue": {"fair_value_weight": 0.5}}


def trends(roic=20.0, falling=(), nd=1.0, pe_pos=20.0):
    rec = {m: {"direction": "falling" if m in falling else "flat", "direction_3y": "flat"}
           for m in ("ROIC", "Operating margin", "FCF margin")}
    return {"quality": {"ROIC": {"ttm": roic}, "Net debt / EBITDA (debt − cash & ST inv.)": {"ttm": nd}},
            "recent": rec, "valuation": {"P/E": {"pos_pct": pe_pos}, "EV/EBITDA": {"pos_pct": pe_pos}}}


def decision(ev=140.0, price=100.0, moat="narrow", risk="low", cause="none", veto=None, dec="BUY", conv=None):
    d = {"decision": dec, "position_type": "CORE", "price_at_decision": price,
         "scenarios": {"base": {"probability": 1.0, "target_price_12m": ev}},
         "scorecard": {"decline_cause": cause, "decline_evidence": "guided reset" if cause != "none" else "",
                       "moat": moat, "key_risk": risk, "key_risk_text": "x", "veto": veto}}
    if conv is not None:
        d["conviction"] = conv
    return d


VAL = {"price": 100.0, "fair_value": {"base": 150.0}, "methods": [{"status": "ok", "values": {"base": 140.0}},
                                                                   {"status": "ok", "values": {"base": 160.0}}]}


def test_strong_cheap_business_scores_4_plus_and_veto_only_lowers():
    r = S.score(decision(), trends(), VAL, CFG)
    assert r["conviction"] >= 4 and not r["vetoed"]
    v = S.score(decision(veto={"code": "governance", "reason": "x"}), trends(), VAL, CFG)
    assert v["conviction"] == 3 and v["vetoed"]


def test_gates_block_a_4_without_quality_or_discount():
    assert S.score(decision(), trends(roic=5.0), VAL, CFG)["conviction"] <= 3          # quality 0
    assert S.score(decision(ev=101), trends(), dict(VAL, fair_value={"base": 102}), CFG)["conviction"] <= 3  # no discount


def test_python_decides_falling_and_temporary_only_adds_one_point():
    t = trends(falling=("Operating margin", "FCF margin"))
    s = S.score(decision(cause="structural"), t, VAL, CFG)
    tmp = S.score(decision(cause="temporary"), t, VAL, CFG)
    assert s["parts"]["quality_direction"] == 0 and tmp["parts"]["quality_direction"] == 1
    assert any("must be structural or temporary" in e for e in S.problems(decision(cause="none", conv=1), s))


def test_unreliable_fair_value_is_ignored():
    wild = dict(VAL, fair_value={"base": 400.0}, methods=[{"status": "ok", "values": {"base": 400.0}}])
    r = S.score(decision(ev=110), trends(), wild, CFG)
    assert round(r["upside_pct"]) == 10 and "unreliable" in " ".join(r["notes"])


def test_hold_band_and_add_needs_buy_threshold():
    hold = decision(dec="HOLD", risk="medium", ev=115.0)
    r = S.score(hold, trends(), dict(VAL, fair_value={"base": 112.0}), {**CFG, "scorecard": {"hold_4": 6}})
    assert r["conviction"] == 4 and not r["add_allowed"]
    add = dict(hold, decision="ADD", conviction=4)
    assert any("ADD needs the full buy threshold" in e for e in S.problems(add, r))


def test_conviction_must_match_and_fields_are_closed_sets():
    r = S.score(decision(), trends(), VAL, CFG)
    errs = S.problems(decision(conv=r["conviction"] + 1 if r["conviction"] < 5 else 3, moat="huge"), r)
    assert any("conviction must be" in e for e in errs) and any("moat" in e for e in errs)


def test_invented_owner_rule_fails_real_ones_pass():
    from check_docs import owner_rule_problems
    assert owner_rule_problems("Good but not compelling: conviction 3, so AVOID under the owner rule.") == []
    errs = owner_rule_problems("Cheap, but the owner rule buys quality on a stable or improving trend.")
    assert errs and "doesn't exist" in errs[0]


def test_consistency_needs_new_evidence(tmp_path):
    import json
    from check_docs import consistency_problems
    old = {"decision": "AVOID", "conviction": 3, "price_at_decision": 85.0}
    (tmp_path / "2026-11-08-evaluation.md").write_text("x\n```json\n" + json.dumps(old) + "\n```\n")
    p = tmp_path / "2026-11-09-evaluation.md"
    new = {"decision": "BUY", "conviction": 4, "price_at_decision": 85.2}
    assert any("verdict differs" in e for e in consistency_problems(p, new))
    assert any("needs more than 10%" in e for e in consistency_problems(p, dict(new, new_evidence={"type": "price_move", "text": "fell"})))
    assert consistency_problems(p, dict(new, price_at_decision=70.0, new_evidence={"type": "price_move", "text": "fell 18%"})) == []
    assert any("cite the dated source" in e for e in consistency_problems(p, dict(new, new_evidence={"type": "guidance", "text": "raised"})))
    assert consistency_problems(p, dict(old)) == []          # same verdict: nothing to explain
    assert consistency_problems(p, dict(old, conviction=2)) == []   # same side of the buy line: method change, fine


def test_calibration_shrinks_and_gates():
    import calibration as C
    assert C.shrunk([10.0] * 10, 30) == 2.5          # 10 decisions barely move it
    assert round(C.shrunk([10.0] * 90, 30), 2) == 7.5
    assert C.shrunk([], 30) is None


def test_calibration_offset_only_when_gate_met(tmp_path):
    import json
    p = tmp_path / "latest.json"
    p.write_text(json.dumps({"gate_met": False, "score_offset": -1}))
    assert S.calibration_offset(p) == 0.0
    p.write_text(json.dumps({"gate_met": True, "score_offset": -1}))
    assert S.calibration_offset(p) == -1.0


def test_method_change_only_for_pre_scorecard_verdicts(tmp_path):
    import json
    from check_docs import consistency_problems
    (tmp_path / "2026-11-08-evaluation.md").write_text("x\n```json\n" + json.dumps({"decision": "BUY", "conviction": 4}) + "\n```\n")
    new = {"decision": "AVOID", "conviction": 3, "new_evidence": {"type": "method_change", "text": "scorecard"}}
    assert consistency_problems(tmp_path / "2026-11-09-evaluation.md", new) == []
    (tmp_path / "2026-11-10-evaluation.md").write_text("x\n```json\n" + json.dumps({"decision": "BUY", "conviction": 4}) + "\n```\n")
    assert consistency_problems(tmp_path / "2026-11-11-evaluation.md", new)


# ---- trend strength (owner request 2026-11-15): a business that is working can reach 4 without a discount
EXPENSIVE = dict(VAL, fair_value={"base": 102})


def with_trend(ext=20.0, ch1y=30.0, fcf=2.5, **kw):
    t = trends(**kw)
    t["trend"] = {"price_vs_sma200_pct": ext, "ch1y_pct": ch1y, "fcf_yield_pct": fcf}
    return t


def test_a_leader_above_its_200_day_reaches_4_without_a_discount():
    flat = S.score(decision(ev=101), trends(), EXPENSIVE, CFG)                      # no trend data: as before
    assert flat["conviction"] <= 3 and flat["trend_strength"] == 0
    r = S.score(decision(ev=101), with_trend(), EXPENSIVE, CFG)
    assert r["conviction"] >= 4 and r["trend_strength"] == 2 and r["parts"]["valuation"] == 2
    assert S.score(decision(ev=101), with_trend(ch1y=5.0), EXPENSIVE, CFG)["trend_strength"] == 1   # up, not yet strong


def test_no_strength_when_below_the_200_day_overextended_or_no_fcf():
    for bad in (with_trend(ext=-4.0), with_trend(ext=80.0), with_trend(fcf=0.4), with_trend(fcf=None)):
        r = S.score(decision(ev=101), bad, EXPENSIVE, CFG)
        assert r["trend_strength"] == 0 and r["conviction"] <= 3


def test_strength_never_lowers_a_cheap_names_valuation_points():
    cheap = S.score(decision(), trends(), VAL, CFG)
    both = S.score(decision(), with_trend(), VAL, CFG)
    assert both["parts"]["valuation"] == cheap["parts"]["valuation"] >= 3 and both["total"] == cheap["total"]
    assert S.score(decision(), with_trend(roic=5.0), VAL, CFG)["conviction"] <= 3         # the quality gate still holds


def test_no_strength_when_multiples_are_above_their_own_5y_maximum():
    rich = S.score(decision(ev=101), with_trend(pe_pos=120.0), EXPENSIVE, CFG)   # V / AAPL on 2026-11-15
    assert rich["trend_strength"] == 0 and rich["conviction"] <= 3
    assert S.score(decision(ev=101), with_trend(pe_pos=80.0), EXPENSIVE, CFG)["trend_strength"] == 2


def test_no_strength_when_the_value_blend_is_far_below_the_price():
    far = S.score(decision(ev=70), with_trend(), dict(VAL, fair_value={"base": 70}), CFG)      # blend ~ -30%
    assert far["trend_strength"] == 0 and far["conviction"] <= 3
    assert S.score(decision(ev=90), with_trend(), dict(VAL, fair_value={"base": 90}), CFG)["trend_strength"] == 2  # -10%


def test_a_strong_trend_at_or_below_the_value_blend_earns_the_third_point():
    cfg = {"scorecard": {"strength_at_value_points": 3}, "funding_queue": {"fair_value_weight": 0.5}}
    fair = S.score(decision(ev=101, risk="medium"), with_trend(), EXPENSIVE, cfg)            # blend +1.5%
    assert fair["parts"]["valuation"] == 3 and fair["total"] == 9 and fair["conviction"] == 4
    assert S.score(decision(ev=101, risk="medium"), with_trend(), EXPENSIVE, CFG)["conviction"] == 3   # off: stops at 8
    above = S.score(decision(ev=90, risk="medium"), with_trend(), dict(VAL, fair_value={"base": 90}), cfg)   # blend -10%
    assert above["parts"]["valuation"] == 2 and above["conviction"] == 3
    assert S.score(decision(ev=101, risk="medium"), with_trend(ch1y=5.0), EXPENSIVE, cfg)["parts"]["valuation"] == 1  # up, not strong
    tight = {"scorecard": {"strength_at_value_points": 3, "strength_at_value_min_upside_pct": 10},
             "funding_queue": {"fair_value_weight": 0.5}}
    assert S.score(decision(ev=101, risk="medium"), with_trend(), EXPENSIVE, tight)["conviction"] == 3   # +1.5%: too thin


def test_method_change_after_a_scorecard_rule_change(tmp_path, monkeypatch):
    import json
    import check_docs
    (tmp_path / "2026-11-15-evaluation.md").write_text("x\n```json\n" + json.dumps({"decision": "AVOID", "conviction": 3}) + "\n```\n")
    new = {"decision": "BUY", "conviction": 4, "new_evidence": {"type": "method_change", "text": "strength at value"}}
    monkeypatch.setattr(S, "evaluate_file", lambda p, cfg=None: ({"conviction": 4}, []))   # today's rules: that evaluation is a 4
    assert check_docs.consistency_problems(tmp_path / "2026-11-17-evaluation.md", new) == []
    monkeypatch.setattr(S, "evaluate_file", lambda p, cfg=None: ({"conviction": 3}, []))   # still a 3: no method change happened
    assert check_docs.consistency_problems(tmp_path / "2026-11-17-evaluation.md", new)


def test_buy_then_hold_on_a_new_holding_is_not_a_flip(tmp_path):
    import json
    import check_docs
    (tmp_path / "2026-11-16-evaluation.md").write_text("x\n```json\n" + json.dumps({"decision": "BUY", "conviction": 4}) + "\n```\n")
    assert check_docs.consistency_problems(tmp_path / "2026-11-23-evaluation.md", {"decision": "HOLD", "conviction": 4}) == []
    assert check_docs.consistency_problems(tmp_path / "2026-11-23-evaluation.md", {"decision": "HOLD", "conviction": 3})  # crosses the line
    assert check_docs.consistency_problems(tmp_path / "2026-11-23-evaluation.md", {"decision": "TRIM", "conviction": 4})


def test_no_new_evidence_veto_needs_a_recent_below_bar_verdict(tmp_path):
    import json
    from check_docs import consistency_problems, no_new_evidence_veto_problems
    old = {"decision": "AVOID", "conviction": 3, "price_at_decision": 0.2}
    (tmp_path / "2026-12-07-evaluation.md").write_text("x\n```json\n" + json.dumps(old) + "\n```\n")
    veto = {"veto": {"code": "no_new_evidence", "reason": "same price and facts as the 7 Dec AVOID"}}
    p = tmp_path / "2026-12-11-evaluation.md"
    assert no_new_evidence_veto_problems(p, dict(old, scorecard=veto)) == []
    assert "no_new_evidence" in consistency_problems(p, {"decision": "BUY", "conviction": 4})[0]  # the message points to it
    late = tmp_path / "2027-01-20-evaluation.md"  # the 7 Dec verdict is over 30 days old by then
    assert no_new_evidence_veto_problems(late, dict(old, scorecard=veto))
    assert S.score(decision(veto=veto["veto"]), trends(), VAL, CFG)["conviction"] <= 3


def test_scenario_target_may_not_be_an_unreliable_fair_value(tmp_path):
    """FHI 2026-12-12: the bull target was the blended fair value the fact sheet had flagged unreliable."""
    import json
    import check_docs
    (tmp_path / "factsheet-2026-12-13.json").write_text(json.dumps({"fair_value": {
        "fair_value": {"bear": 57.83, "base": 83.44, "bull": 107.89},
        "reliability": {"reliable": False, "reasons": ["methods disagree 2.4x"]}}}))
    p = tmp_path / "2026-12-13-evaluation.md"
    sc = lambda bull: {"scenarios": {"bull": {"target_price_12m": bull}, "base": {"target_price_12m": 69.4},  # noqa: E731
                                     "bear": {"target_price_12m": 50.81}}}
    assert "flagged unreliable" in check_docs.unreliable_fv_target_problems(p, sc(83.44))[0]
    assert check_docs.unreliable_fv_target_problems(p, sc(75.0)) == []
    assert check_docs.unreliable_fv_target_problems(tmp_path / "2026-12-12-evaluation.md", sc(83.44)) == []
