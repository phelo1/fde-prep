def test_unchanged_cases(sol):
    assert sol.unchanged_cases({"b": True, "a": False, "c": True}, {"a": False, "b": False, "d": True}) == ["a"]


def test_fail_rate(sol):
    assert sol.fail_rate([]) == 0.0
    assert sol.fail_rate([True, False, False, True]) == 0.5


def test_best_tag(sol):
    assert sol.best_tag([]) is None
    cs = [{"tag": "b", "ok": True}, {"tag": "a", "ok": True}, {"tag": "c", "ok": False}]
    assert sol.best_tag(cs) == "a"
