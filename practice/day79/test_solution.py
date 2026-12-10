def test_min_of(sol):
    assert sol.min_of([3, 9, 1]) == 1
    assert sol.min_of([]) is None


def test_first_n_errors(sol):
    ev = [{"status": "error", "i": 0}, {"status": "ok"}, {"status": "error", "i": 2}, {"status": "error", "i": 3}]
    assert [e["i"] for e in sol.first_n_errors(ev, 2)] == [0, 2]
    assert sol.first_n_errors(ev, 0) == []


def test_omit_keys(sol):
    assert sol.omit_keys({"a": 1, "b": 2}, ["a", "z"]) == {"b": 2}
