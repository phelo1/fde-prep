def test_best_case(sol):
    assert sol.best_case({}) is None
    assert sol.best_case({"b": 0.9, "a": 0.9, "c": 0.1}) == "a"


def test_fail_count(sol):
    assert sol.fail_count([]) == 0
    assert sol.fail_count([True, False, False]) == 2


def test_tag_pass_counts(sol):
    cs = [{"tag": "x", "ok": True}, {"tag": "x", "ok": True}, {"tag": "y", "ok": False}]
    assert sol.tag_pass_counts(cs) == {"x": 2}
