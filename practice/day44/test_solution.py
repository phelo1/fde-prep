def test_chunk(sol):
    assert sol.chunk_by_tokens(list("abcde"), 2) == [["a", "b"], ["c", "d"], ["e"]]
    assert sol.chunk_by_tokens([], 3) == []


def test_merge(sol):
    assert sol.merge_streams([(1, "a"), (3, "c")], [(1, "x"), (2, "b")]) == [(1, "a"), (1, "x"), (2, "b"), (3, "c")]
    assert sol.merge_streams([], [(1, "x")]) == [(1, "x")]


def test_rate(sol):
    assert sol.success_rate_by_tool([("s", True), ("s", False), ("s", False), ("f", True)]) == {"s": 0.33, "f": 1.0}
