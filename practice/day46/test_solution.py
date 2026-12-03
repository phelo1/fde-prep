def test_swm(sol):
    assert sol.sliding_window_max([1, 3, -1, -3, 5, 3, 6, 7], 3) == [3, 3, 5, 5, 6, 7]
    assert sol.sliding_window_max([1], 2) == []


def test_flat(sol):
    assert sol.flatten_keys({"a": {"b": 1, "c": {"d": [2]}}, "e": 3}) == {"a.b": 1, "a.c.d": [2], "e": 3}


def test_retry(sol):
    assert sol.retry_budget([(2, False), (2, False), (2, True)], 10) == (3, True)
    assert sol.retry_budget([(2, False), (2, False), (2, True)], 5) == (2, False)
