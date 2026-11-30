def test_group(sol):
    g = sol.group_by([{"a": 1, "i": 0}, {"a": 2, "i": 1}, {"a": 1, "i": 2}], "a")
    assert [r["i"] for r in g[1]] == [0, 2]

def test_topk(sol):
    assert sol.top_k(list("bbaac"), 2) == ["a", "b"]

def test_flatten(sol):
    assert sol.flatten({"a": {"b": 1, "c": {"d": 2}}, "e": 3}) == {"a.b": 1, "a.c.d": 2, "e": 3}
