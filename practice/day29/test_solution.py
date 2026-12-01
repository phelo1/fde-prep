def test_validate(sol):
    g, b = sol.validate_rows([{"a": 1, "b": 2}, {"a": 1, "b": ""}, {"b": 1}], ["a", "b"])
    assert len(g) == 1 and b == [(1, ["b"]), (2, ["a"])]

def test_merge(sol):
    base = {"x": {"y": 1, "z": [1]}, "k": 1}
    out = sol.merge_configs(base, {"x": {"z": [2, 3]}, "k": 2})
    assert out == {"x": {"y": 1, "z": [2, 3]}, "k": 2}
    assert base == {"x": {"y": 1, "z": [1]}, "k": 1}

def test_p95(sol):
    assert sol.p95([]) is None
    assert sol.p95(list(range(1, 101))) == 95
    assert sol.p95([7]) == 7
