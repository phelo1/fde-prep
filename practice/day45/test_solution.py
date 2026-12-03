def test_runs(sol):
    assert sol.group_runs("aabccc") == [["a", 2], ["b", 1], ["c", 3]]
    assert sol.group_runs([]) == []


def test_redact(sol):
    d = {"key": "x", "a": [{"key": 1, "b": 2}], "c": {"key": 3}}
    assert sol.redact_keys(d, {"key"}) == {"key": "***", "a": [{"key": "***", "b": 2}], "c": {"key": "***"}}
    assert d["key"] == "x"


def test_top(sol):
    assert sol.top_n_latency([("a", 5), ("b", 9), ("a", 9), ("c", 1)], 2) == [("a", 9), ("b", 9)]
