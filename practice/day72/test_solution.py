def test_group_by_len(sol):
    assert sol.group_by_len(["a", "bb", "c"]) == {1: ["a", "c"], 2: ["bb"]}
    assert sol.group_by_len([]) == {}


def test_first_success(sol):
    ev = [{"status": "err"}, {"status": "ok", "i": 1}, {"status": "ok", "i": 2}]
    assert sol.first_success(ev)["i"] == 1
    assert sol.first_success([]) is None


def test_diff_keys(sol):
    assert sol.diff_keys({"a": 1, "b": 2}, {"a": 1, "b": 3, "c": 4}) == ["b", "c"]
    assert sol.diff_keys({"a": None}, {}) == ["a"]
