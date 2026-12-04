import pytest


def test_group(sol):
    r = sol.group_by_key([{"k": 1, "i": 0}, {"i": 1}, {"k": 1, "i": 2}], "k")
    assert r == {1: [{"k": 1, "i": 0}, {"k": 1, "i": 2}], None: [{"i": 1}]}


def test_jitter(sol):
    assert sol.jitter_bounds(10) == (7.5, 12.5)
    with pytest.raises(ValueError):
        sol.jitter_bounds(1, 1.5)


def test_gap(sol):
    assert sol.longest_gap([10, 1, 4]) == 6
    assert sol.longest_gap([5]) == 0
