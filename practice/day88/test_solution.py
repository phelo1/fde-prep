def test_fixed_cases(sol):
    assert sol.fixed_cases({"a": False, "b": False, "c": True}, {"a": True, "c": True}) == ["a"]


def test_score_delta(sol):
    assert sol.score_delta([], []) == 0.0
    assert abs(sol.score_delta([0.5, 0.5], [1.0, 0.0]) - 0.0) < 1e-9
    assert abs(sol.score_delta([0.0, 0.0], [1.0, 0.0]) - 0.5) < 1e-9


def test_tag_counts(sol):
    r = sol.tag_counts([{"tag": "b"}, {"tag": "a"}, {"tag": "b"}])
    assert list(r) == ["a", "b"] and r == {"a": 1, "b": 2}
