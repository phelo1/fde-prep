import pytest


def test_exact_match_rate(sol):
    assert sol.exact_match_rate([], []) == 0.0
    assert sol.exact_match_rate([" A", "b"], ["a", "c"]) == 0.5
    with pytest.raises(ValueError):
        sol.exact_match_rate(["a"], [])


def test_first_regression(sol):
    assert sol.first_regression([1, 1, 0], [1, 0, 0]) == 1
    assert sol.first_regression([0, 1], [1, 1]) == -1


def test_flaky_cases(sol):
    assert sol.flaky_cases([[1, 0, 1], [1, 1, 1], [1, 0, 1]]) == [1]
    assert sol.flaky_cases([]) == []
