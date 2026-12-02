def test_ndcg(sol):
    assert sol.ndcg_at_k([3, 2, 1], 3) == 1.0
    assert sol.ndcg_at_k([0, 0], 2) == 0.0
    assert 0 < sol.ndcg_at_k([1, 3, 2], 3) < 1


def test_breaker(sol):
    assert sol.circuit_breaker([True, False, False, True, False, False, False], 3) == 6
    assert sol.circuit_breaker([True, False], 2) is None


def test_norm(sol):
    assert sol.normalize_scores({"a": 1, "b": 3}) == {"a": 0.0, "b": 1.0}
    assert sol.normalize_scores({"a": 2, "b": 2}) == {"a": 0.0, "b": 0.0}
