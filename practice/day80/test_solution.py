def test_last_n_ok(sol):
    ev = [{"status": "ok", "i": 0}, {"status": "error"}, {"status": "ok", "i": 2}, {"status": "ok", "i": 3}]
    assert [e["i"] for e in sol.last_n_ok(ev, 2)] == [2, 3]
    assert sol.last_n_ok(ev, 0) == []


def test_pick_keys_ordered(sol):
    r = sol.pick_keys_ordered({"a": 1, "b": 2, "c": 3}, ["c", "z", "a"])
    assert list(r.items()) == [("c", 3), ("a", 1)]


def test_count_runs(sol):
    assert sol.count_runs([1, 1, 2, 2, 1]) == 3
    assert sol.count_runs([]) == 0
    assert sol.count_runs([None, None]) == 1
