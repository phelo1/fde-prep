def test_unique_sorted(sol):
    assert sol.unique_sorted([3, 1, 3, 2]) == [1, 2, 3]
    assert sol.unique_sorted([]) == []


def test_retry_delays(sol):
    assert sol.retry_delays(5, 1, 6) == [1, 2, 4, 6, 6]
    assert sol.retry_delays(0, 1, 6) == []


def test_error_ratio(sol):
    assert sol.error_ratio([200, 500, 503, 404]) == 0.5
    assert sol.error_ratio([]) == 0.0
