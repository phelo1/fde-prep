def test_min_gap(sol):
    assert sol.min_gap([10, 1, 4]) == 3
    assert sol.min_gap([5]) is None
    assert sol.min_gap([2, 2]) == 0


def test_first_slow(sol):
    ev = [{"latency_ms": 5}, {"latency_ms": 50, "i": 1}, {"latency_ms": 90}]
    assert sol.first_slow(ev, 10)["i"] == 1
    assert sol.first_slow(ev, 100) is None


def test_intersect_sorted(sol):
    assert sol.intersect_sorted({"b": 1, "a": 1}, {"a": 2, "c": 3}) == ["a"]
    assert sol.intersect_sorted({}, {"a": 1}) == []
