import pytest


def test_conformal(sol):
    assert sol.conformal_interval([1, -2, 3, -4, 5, 6, 7, 8, 9], 0.2) == 8
    assert sol.conformal_interval([1, 2], 0.01) == float("inf")


def test_coverage(sol):
    assert sol.coverage([1, 5, 9], [0, 0, 0], [2, 4, 10]) == pytest.approx(2 / 3)
    assert sol.coverage([], [], []) == 0.0


def test_adaptive(sol):
    assert sol.adaptive_alpha(0.2, 0.8, True, 0.05) == pytest.approx(0.21)
    assert sol.adaptive_alpha(0.2, 0.8, False, 0.05) == pytest.approx(0.16)
