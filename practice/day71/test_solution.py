def test_invert_counts(sol):
    assert sol.invert_counts({"a": 1, "b": 2, "c": 1}) == {1: ["a", "c"], 2: ["b"]}
    assert sol.invert_counts({}) == {}


def test_last_error(sol):
    ev = [{"level": "error", "i": 1}, {"level": "error", "i": 2}, {"level": "info"}]
    assert sol.last_error(ev)["i"] == 2
    assert sol.last_error([{"level": "info"}]) is None


def test_cumulative(sol):
    assert sol.cumulative([1, 2, 3]) == [1, 3, 6]
    assert sol.cumulative([]) == []
