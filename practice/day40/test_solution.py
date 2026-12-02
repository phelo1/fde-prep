import pytest


def test_validate(sol):
    s = {"q": str, "n?": int}
    assert sol.validate_args(s, {"q": "x"}) == []
    assert sol.validate_args(s, {"n": True, "z": 1}) == ["missing: q", "unexpected: z", "wrong type: n"]


def test_batches(sol):
    calls = [("a", []), ("b", []), ("c", ["a"]), ("d", ["a", "b"])]
    assert sol.parallel_batches(calls, 2) == [["a", "b"], ["c", "d"]]
    assert sol.parallel_batches(calls, 1) == [["a"], ["b"], ["c"], ["d"]]
    with pytest.raises(ValueError):
        sol.parallel_batches([("a", ["b"]), ("b", ["a"])], 2)


def test_latency(sol):
    assert sol.summarize_latency([("s", 10), ("s", 15), ("t", 3)]) == {"s": (2, 12.5, 15), "t": (1, 3.0, 3)}
