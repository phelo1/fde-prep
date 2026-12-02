import pytest


def test_ci(sol):
    lo, hi = sol.bootstrap_ci([1, 2, 3, 4, 5])
    assert lo <= 3 <= hi
    assert sol.bootstrap_ci([2, 2, 2]) == (2.0, 2.0)
    with pytest.raises(ValueError):
        sol.bootstrap_ci([])


def test_wins(sol):
    assert sol.paired_wins([1, 2, 3], [0, 2, 4]) == (1, 1, 1)
    with pytest.raises(ValueError):
        sol.paired_wins([1], [])


def test_strat(sol):
    assert sol.stratified_mean([("a", 1), ("a", 3), ("b", 4)]) == {"a": 2.0, "b": 4.0, "macro": 3.0}
