def test_window(sol):
    assert sol.count_distinct_window([1, 1, 2, 3, 3], 3) == [2, 3, 2]
    assert sol.count_distinct_window([1], 2) == []


def test_merge(sol):
    assert sol.merge_sorted_unique([1, 3, 3, 5], [2, 3, 6]) == [1, 2, 3, 5, 6]
    assert sol.merge_sorted_unique([], []) == []


def test_retry(sol):
    assert sol.retry_after_seconds({"Retry-After": "2.5"}, 1) == 2.5
    assert sol.retry_after_seconds({"Retry-After": "-3"}, 1) == 0.0
    assert sol.retry_after_seconds({"Retry-After": "soon"}, 1) == 1
    assert sol.retry_after_seconds({}, 1) == 1
