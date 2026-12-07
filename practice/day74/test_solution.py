def test_running_total(sol):
    assert sol.running_total([1, 2, 3]) == [1, 3, 6]
    assert sol.running_total([]) == []


def test_first_failure(sol):
    ev = [{"status": "ok"}, {"status": "err", "i": 2}, {"status": "err", "i": 3}]
    assert sol.first_failure(ev)["i"] == 2
    assert sol.first_failure([{"status": "ok"}]) is None


def test_only_in_first(sol):
    assert sol.only_in_first({"a": 1, "b": 2}, {"b": 9}) == ["a"]
    assert sol.only_in_first({}, {"a": 1}) == []
