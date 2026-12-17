import pytest

import daily_summary as D


def test_spy_move_includes_dividends_and_needs_both_closes():
    prev = {"spy_close": "100", "spy_div_cum": "1.0"}
    assert D.spy_move(prev, {"spy_close": "102", "spy_div_cum": "1.5"}) == pytest.approx(2.5)
    assert D.spy_move(prev, {"spy_close": "", "spy_div_cum": ""}) is None
    assert D.spy_move(None, prev) is None
