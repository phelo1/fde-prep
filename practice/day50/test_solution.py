import pytest


def test_dedupe(sol):
    assert sol.dedupe_preserve([3, 1, 3, 2, 1]) == [3, 1, 2]
    assert sol.dedupe_preserve(["a", "A", "b"], key=str.lower) == ["a", "b"]


def test_clip(sol):
    assert sol.clip_scores([-1, 0.5, 2], 0, 1) == [0, 0.5, 1]
    with pytest.raises(ValueError):
        sol.clip_scores([1], 2, 1)


def test_errors(sol):
    logs = [("INFO", "x"), ("ERROR", "a"), ("ERROR", "a"), ("ERROR", "b"), ("ERROR", "c")]
    assert sol.first_n_unique_errors(logs, 2) == ["a", "b"]
