def test_flatten_once(sol):
    assert sol.flatten_once([[1, 2], [], [3, [4]]]) == [1, 2, 3, [4]]


def test_retry_until(sol):
    calls = iter([0, 0, "ok"])
    assert sol.retry_until(lambda: next(calls), 5) == ("ok", 3)
    assert sol.retry_until(lambda: 0, 2) == (None, 2)


def test_median(sol):
    assert sol.median([3, 1, 2]) == 2
    assert sol.median([1, 2, 3, 4]) == 2.5
    assert sol.median([]) is None
