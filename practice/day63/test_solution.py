def test_first_n(sol):
    assert sol.first_n([1, 2, 3], 2) == [1, 2]
    assert sol.first_n([1], 0) == []
    assert sol.first_n([1], 5) == [1]


def test_mean_or_zero(sol):
    assert sol.mean_or_zero([1, 2, 3]) == 2
    assert sol.mean_or_zero([]) == 0.0


def test_tally_status(sol):
    assert sol.tally_status([200, 404, 500, 503, 301]) == {"2xx": 1, "4xx": 1, "5xx": 2, "other": 1}
    assert sol.tally_status([]) == {"2xx": 0, "4xx": 0, "5xx": 0, "other": 0}
