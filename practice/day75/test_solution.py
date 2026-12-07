def test_max_streak(sol):
    assert sol.max_streak([1, 1, 0, 1, 1, 1], 1) == 3
    assert sol.max_streak([], 1) == 0


def test_last_failure(sol):
    ev = [{"status": "err", "i": 1}, {"status": "err", "i": 2}, {"status": "ok"}]
    assert sol.last_failure(ev)["i"] == 2
    assert sol.last_failure([{"status": "ok"}]) is None


def test_union_sorted(sol):
    assert sol.union_sorted({"b": 1}, {"a": 2, "b": 3}) == ["a", "b"]
    assert sol.union_sorted({}, {}) == []
