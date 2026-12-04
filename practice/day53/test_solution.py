import pytest


def test_median(sol):
    assert sol.moving_median([1, 3, 2, 5], 3) == [2, 3]
    assert sol.moving_median([1], 2) == []
    with pytest.raises(ValueError):
        sol.moving_median([1], 0)


def test_partition(sol):
    assert sol.partition_by([1, 2, 3, 4], lambda x: x % 2 == 0) == ([2, 4], [1, 3])


def test_tps(sol):
    assert sol.tokens_per_second([(0, 2, 100), (2, 4, 100)]) == 50
    assert sol.tokens_per_second([]) == 0.0
