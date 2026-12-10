def test_range_of(sol):
    assert sol.range_of([3, 9, 1]) == 8
    assert sol.range_of([]) is None


def test_last_n_errors(sol):
    ev = [{"status": "error", "i": 0}, {"status": "ok"}, {"status": "error", "i": 2}, {"status": "error", "i": 3}]
    assert [e["i"] for e in sol.last_n_errors(ev, 2)] == [2, 3]
    assert sol.last_n_errors(ev, 0) == []


def test_subset_keys(sol):
    assert sol.subset_keys({"a": 1, "b": 2}, ["a", "z"]) == {"a": 1}
