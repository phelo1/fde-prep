def test_cov(sol):
    assert sol.coverage([1, 5], [0, 0], [2, 2]) == 0.5
    assert sol.coverage([], [], []) == 0.0

def test_score(sol):
    assert sol.interval_score([1], [0], [2]) == 2
    assert sol.interval_score([3], [0], [2]) == 2 + 10

def test_adapt(sol):
    assert sol.adapt(0, 0.4) == 10
    assert sol.adapt(0, 1.0) == 40
    assert sol.adapt(-29, 0.0) == -30
