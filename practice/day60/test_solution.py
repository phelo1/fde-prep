def test_window_sums(sol):
    assert sol.window_sums([1, 2, 3, 4], 2) == [3, 5, 7]
    assert sol.window_sums([1], 2) == []
    assert sol.window_sums([1, 2], 0) == []


def test_merge_counts(sol):
    a = {"x": 1}
    assert sol.merge_counts(a, {"x": 2, "y": 1}) == {"x": 3, "y": 1}
    assert a == {"x": 1}


def test_first_over(sol):
    assert sol.first_over([1, 5, 9], 5) == 2
    assert sol.first_over([1], 5) == -1
