def test_running_max(sol):
    assert sol.running_max([1, 3, 2, 5, 4]) == [1, 3, 3, 5, 5]
    assert sol.running_max([]) == []


def test_top_k(sol):
    assert sol.top_k_frequent(["a", "b", "b", "c", "c", "a"], 2) == ["a", "b"]
    assert sol.top_k_frequent([1], 0) == []


def test_clamp(sol):
    assert sol.clamp_tokens(1000, 4096, 200) == 1000
    assert sol.clamp_tokens(5000, 4096, 200) == 3896
    assert sol.clamp_tokens(10, 100, 200) == 0
