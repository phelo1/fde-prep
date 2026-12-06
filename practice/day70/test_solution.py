def test_zip_dicts(sol):
    assert sol.zip_dicts(["a", "b", "c"], [1, 2]) == {"a": 1, "b": 2, "c": None}
    assert sol.zip_dicts(["a"], [1, 2]) == {"a": 1}


def test_first_n_errors(sol):
    ev = [{"level": "error", "i": 1}, {"level": "info"}, {"level": "error", "i": 2}, {"level": "error", "i": 3}]
    assert [e["i"] for e in sol.first_n_errors(ev, 2)] == [1, 2]
    assert sol.first_n_errors(ev, 0) == []


def test_mode(sol):
    assert sol.mode([1, 2, 2, 3]) == 2
    assert sol.mode(["b", "a", "a", "b"]) == "b"
    assert sol.mode([]) is None
