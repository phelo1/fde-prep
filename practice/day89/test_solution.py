def test_regressed_cases(sol):
    assert sol.regressed_cases({"a": True, "b": True, "c": False}, {"a": False, "c": False}) == ["a"]


def test_pass_rate(sol):
    assert sol.pass_rate([]) == 0.0
    assert sol.pass_rate([True, False, True, True]) == 0.75


def test_tag_pass_rates(sol):
    r = sol.tag_pass_rates([{"tag": "b", "ok": True}, {"tag": "a", "ok": False}, {"tag": "b", "ok": False}])
    assert list(r) == ["a", "b"] and r == {"a": 0.0, "b": 0.5}
