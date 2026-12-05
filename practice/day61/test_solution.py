def test_dedupe_ids(sol):
    ev = [{"id": 1, "v": "a"}, {"id": 2}, {"id": 1, "v": "b"}]
    assert sol.dedupe_ids(ev) == [{"id": 1, "v": "a"}, {"id": 2}]
    assert sol.dedupe_ids([]) == []


def test_p_over(sol):
    assert sol.p_over([1, 5, 9, 10], 5) == 0.5
    assert sol.p_over([], 1) == 0.0


def test_backoff_total(sol):
    assert sol.backoff_total(4, 1, 5) == 1 + 2 + 4 + 5
    assert sol.backoff_total(0, 1, 5) == 0
