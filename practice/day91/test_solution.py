def test_worst_case(sol):
    assert sol.worst_case({}) is None
    assert sol.worst_case({"b": 0.2, "a": 0.2, "c": 0.9}) == "a"


def test_pass_count(sol):
    assert sol.pass_count([]) == 0
    assert sol.pass_count([True, False, True]) == 2


def test_tag_fail_counts(sol):
    cs = [{"tag": "x", "ok": False}, {"tag": "x", "ok": False}, {"tag": "y", "ok": True}]
    assert sol.tag_fail_counts(cs) == {"x": 2}
