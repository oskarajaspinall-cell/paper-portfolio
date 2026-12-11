import fcntl

import pytest

import decision_log as DL


def test_commands_hold_an_exclusive_lock(tmp_path, monkeypatch):
    """2026-12-11: two parallel `record` runs each rewrote the CSV and HOMB's row was lost."""
    monkeypatch.setattr(DL, "LOG", tmp_path / "decisions.csv")
    seen = {}

    def inner(argv):
        with open(tmp_path / ".decisions.lock", "w") as other:  # a second process would open it the same way
            with pytest.raises(BlockingIOError):
                fcntl.flock(other, fcntl.LOCK_EX | fcntl.LOCK_NB)
        seen["ran"] = argv
        return 0

    monkeypatch.setattr(DL, "_main", inner)
    assert DL.main(["table"]) == 0 and seen["ran"] == ["table"]
    with open(tmp_path / ".decisions.lock", "w") as after:  # released afterwards
        fcntl.flock(after, fcntl.LOCK_EX | fcntl.LOCK_NB)
