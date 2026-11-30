def test_lru(sol):
    c = sol.LRU(2); c.put("a", 1); c.put("b", 2); c.get("a"); c.put("c", 3)
    assert c.get("b") is None and c.get("a") == 1 and c.get("c") == 3


def test_merge(sol):
    assert sol.merge_intervals([(5, 6), (1, 3), (2, 4)]) == [(1, 4), (5, 6)]
    assert sol.merge_intervals([]) == []


def test_path(sol):
    o = {"a": {"b": [{"c": 7}]}}
    assert sol.get_path(o, "a.b.0.c") == 7
    assert sol.get_path(o, "a.x.0", 9) == 9
    assert sol.get_path(o, "a.b.5", "d") == "d"
