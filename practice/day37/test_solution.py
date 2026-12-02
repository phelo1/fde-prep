def test_dispatch(sol):
    tools = {"add": lambda a, b: a + b}
    out = sol.dispatch([{"name": "add", "input": {"a": 1, "b": 2}}, {"name": "x", "input": {}}, {"name": "add", "input": {"a": 1}}], tools)
    assert out[0] == {"ok": True, "result": 3}
    assert not out[1]["ok"] and "unknown" in out[1]["error"]
    assert not out[2]["ok"]


def test_pass_at_k(sol):
    r = [[False, True], [False, False], [True]]
    assert sol.pass_at_k(r, 1) == 1 / 3
    assert sol.pass_at_k(r, 2) == 2 / 3
    assert sol.pass_at_k([], 1) == 0.0


def test_flaky(sol):
    assert sol.flaky_tasks([[True, False], [True], [False], [False, True]]) == [0, 3]
