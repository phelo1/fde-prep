def test_first_n_ok(sol):
    ev = [{"status": "ok", "i": 0}, {"status": "error"}, {"status": "ok", "i": 2}, {"status": "ok", "i": 3}]
    assert [e["i"] for e in sol.first_n_ok(ev, 2)] == [0, 2]
    assert sol.first_n_ok(ev, 0) == []


def test_drop_keys_ordered(sol):
    r = sol.drop_keys_ordered({"a": 1, "b": 2, "c": 3}, ["b", "z"])
    assert list(r.items()) == [("a", 1), ("c", 3)]


def test_longest_run(sol):
    assert sol.longest_run([1, 1, 2, 2, 2, 1]) == 3
    assert sol.longest_run([]) == 0
    assert sol.longest_run([None, None]) == 2
