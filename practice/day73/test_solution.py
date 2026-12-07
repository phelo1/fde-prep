def test_rolling_mean(sol):
    assert sol.rolling_mean([1, 2, 3, 4], 2) == [1.5, 2.5, 3.5]
    assert sol.rolling_mean([1], 2) == []


def test_last_success(sol):
    ev = [{"status": "ok", "i": 1}, {"status": "ok", "i": 2}, {"status": "err"}]
    assert sol.last_success(ev)["i"] == 2
    assert sol.last_success([]) is None


def test_common_keys(sol):
    assert sol.common_keys({"a": 1, "b": 2}, {"a": 1, "b": 3}) == ["a"]
    assert sol.common_keys({}, {"a": 1}) == []
