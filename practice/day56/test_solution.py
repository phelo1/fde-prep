import pytest


def test_zip(sol):
    assert sol.zip_longest_merge([1, 2, 3], ["a"], 0) == [(1, "a"), (2, 0), (3, 0)]
    assert sol.zip_longest_merge([], []) == []


def test_rate(sol):
    assert sol.rolling_error_rate([1, 0, 0, 1], 2) == [1.0, 0.5, 0.0, 0.5]


def test_pick(sol):
    t = [("small", 100), ("big", 1000)]
    assert sol.pick_model(100, t) == "small"
    assert sol.pick_model(101, t) == "big"
    with pytest.raises(ValueError):
        sol.pick_model(2000, t)
