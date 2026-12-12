def test_pass_rate_by_tag(sol):
    cases = [{"tag": "b", "ok": True}, {"tag": "a", "ok": False}, {"tag": "b", "ok": False}]
    r = sol.pass_rate_by_tag(cases)
    assert list(r) == ["a", "b"] and r == {"a": 0.0, "b": 0.5}
    assert sol.pass_rate_by_tag([]) == {}


def test_worst_tag(sol):
    assert sol.worst_tag({}) is None
    assert sol.worst_tag({"b": 0.2, "a": 0.2, "c": 0.9}) == "a"


def test_newly_failing(sol):
    assert sol.newly_failing({"x": True, "y": True, "z": False}, {"x": False, "z": False}) == ["x"]
