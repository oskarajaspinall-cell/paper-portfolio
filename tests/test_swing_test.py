import pandas as pd
import pytest

from swing_test import COST, simulate


def bars(rows):
    """rows: (open, high, low, close); ATR fixed at 1.0."""
    d = pd.DataFrame(rows, columns=["Open", "High", "Low", "Close"])
    d["atr"] = 1.0
    return d


def test_long_hits_target_and_short_hits_stop():
    # signal bar 0, entry at bar 1 open 100, stop 98, target 104 (2:1)
    d = bars([(100, 100, 100, 100), (100, 101, 99.5, 100.5), (101, 104.5, 100.5, 104)])
    r = simulate(d, 0, 1, 98, 104, "2 channel breakout")
    assert r["fixed"] == pytest.approx(2 - COST * 100 / 2)
    assert r["3R"] == pytest.approx(0.0 + (104 - 100) / 2 - COST * 100 / 2)  # time exit at the last close
    # short from 100, stop 102: bar 2 trades through it
    r = simulate(d.assign(High=[100, 101, 102.5]), 0, -1, 102, 96, "4 backside short")
    assert r["fixed"] == pytest.approx(-1 - COST * 100 / 2)


def test_rejects_tiny_stop_and_poor_plan():
    d = bars([(100, 100, 100, 100), (100, 101, 99.5, 100.5)])
    assert simulate(d, 0, 1, 99.8, 110, "1 range bounce") == "tiny"  # stop 0.2 ATR away
    assert simulate(d, 0, 1, 98, 103, "1 range bounce") == "rr"     # 1.5:1


def test_day2_dip_needs_the_limit_to_fill():
    d = bars([(95, 100, 95, 100), (101, 103, 100.5, 102)])  # day 2 never trades back to day 1's close
    assert simulate(d, 0, 1, 95, None, "5 day-2 continuation (dip)") is None
    assert isinstance(simulate(d, 0, 1, 95, None, "5b day-2 continuation (open)"), dict)
