def test_count_status_codes(sol):
    r = sol.count_status_codes([500, 200, 200, 429])
    assert r == {200: 2, 429: 1, 500: 1}
    assert list(r) == [200, 429, 500]
    assert sol.count_status_codes([]) == {}


def test_last_success_index(sol):
    assert sol.last_success_index([True, False, True, False]) == 2
    assert sol.last_success_index([False]) == -1
    assert sol.last_success_index([]) == -1


def test_merge_usage(sol):
    assert sol.merge_usage({"a": 1}, {"a": 2, "b": 3}) == {"a": 3, "b": 3}
    assert sol.merge_usage({}, {}) == {}
