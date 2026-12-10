def test_last_n_ok(sol):
    ev = [{"status": "ok", "i": 0}, {"status": "error"}, {"status": "ok", "i": 2}, {"status": "ok", "i": 3}]
    assert [e["i"] for e in sol.last_n_ok(ev, 2)] == [2, 3]
    assert sol.last_n_ok(ev, 0) == []


def test_rename_keys(sol):
    r = sol.rename_keys({"a": 1, "b": 2}, {"a": "x"})
    assert list(r.items()) == [("x", 1), ("b", 2)]


def test_longest_increasing_run(sol):
    assert sol.longest_increasing_run([1, 2, 3, 1, 2]) == 3
    assert sol.longest_increasing_run([]) == 0
    assert sol.longest_increasing_run([2, 2]) == 1
