def test_ok_rate(sol):
    assert sol.ok_rate([]) == 0.0
    assert sol.ok_rate([{"status": "ok"}, {"status": "error"}]) == 0.5


def test_merge_prefer_new(sol):
    r = sol.merge_prefer_new({"a": 1, "b": 2}, {"a": None, "b": 3, "c": None})
    assert r == {"a": 1, "b": 3, "c": None}


def test_longest_decreasing_run(sol):
    assert sol.longest_decreasing_run([5, 4, 3, 4, 3]) == 3
    assert sol.longest_decreasing_run([]) == 0
    assert sol.longest_decreasing_run([2, 2]) == 1
