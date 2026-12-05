def test_safe_get(sol):
    assert sol.safe_get({"a": {"b": 1}}, ["a", "b"]) == 1
    assert sol.safe_get({"a": 1}, ["a", "b"], "x") == "x"
    assert sol.safe_get({}, ["a"]) is None


def test_chunk_pairs(sol):
    assert sol.chunk_pairs([1, 2, 3]) == [(1, 2), (2, 3)]
    assert sol.chunk_pairs([1]) == []


def test_slowest_tool(sol):
    assert sol.slowest_tool([("a", 10), ("b", 30), ("a", 40)]) == "b"
    assert sol.slowest_tool([("a", 10), ("b", 20), ("a", 40)]) == "a"
    assert sol.slowest_tool([]) is None
