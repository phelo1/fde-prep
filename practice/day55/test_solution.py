import pytest


def test_dedupe(sol):
    assert sol.dedupe_consecutive([1, 1, 2, 1, 1]) == [1, 2, 1]
    assert sol.dedupe_consecutive([]) == []


def test_p(sol):
    assert sol.p50_p90(list(range(1, 11))) == (5.5, 9)
    with pytest.raises(ValueError):
        sol.p50_p90([])


def test_split(sol):
    r = sol.budget_split(10, [1, 1, 1])
    assert sum(r) == 10 and sorted(r) == [3, 3, 4]
    assert sol.budget_split(100, [1, 3]) == [25, 75]
    with pytest.raises(ValueError):
        sol.budget_split(5, [0, 0])
