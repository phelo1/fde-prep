def test_group_counts(sol):
    assert sol.group_counts([{"t": "a"}, {"t": "b"}, {"t": "a"}, {}], "t") == {"a": 2, "b": 1}


def test_last_n(sol):
    assert sol.last_n([1, 2, 3, 4], 2) == [3, 4]
    assert sol.last_n([1, 2], 0) == []
    assert sol.last_n([1, 2], 5) == [1, 2]


def test_cost_per_1k(sol):
    assert sol.cost_per_1k(3.0, 2000) == 1.5
    assert sol.cost_per_1k(1.0, 0) == 0.0
