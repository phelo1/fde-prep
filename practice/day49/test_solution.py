def test_rank(sol):
    assert sol.rank_by_cost([("b", 10, 1), ("a", 10, 1), ("c", 100, 100)]) == ["c", "a", "b"]


def test_retry(sol):
    assert sol.batch_retry_plan([200, 429, 404, 503]) == [1, 3]


def test_window(sol):
    assert sol.window_hit_rate([True, False, True, True], 2) == [0.5, 0.5, 1.0]
    assert sol.window_hit_rate([True], 2) == []
