def test_max_gap(sol):
    assert sol.max_gap([10, 1, 4]) == 6
    assert sol.max_gap([5]) is None
    assert sol.max_gap([2, 2]) == 0


def test_last_slow(sol):
    ev = [{"latency_ms": 50, "i": 0}, {"latency_ms": 90, "i": 1}, {"latency_ms": 5}]
    assert sol.last_slow(ev, 10)["i"] == 1
    assert sol.last_slow(ev, 100) is None


def test_symmetric_diff_sorted(sol):
    assert sol.symmetric_diff_sorted({"b": 1, "a": 1}, {"a": 2, "c": 3}) == ["b", "c"]
    assert sol.symmetric_diff_sorted({}, {}) == []
