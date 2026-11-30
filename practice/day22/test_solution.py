def test_dedupe(sol):
    assert sol.dedupe([(1, "a"), (2, "b"), (1, "c")], lambda t: t[0]) == [(1, "a"), (2, "b")]

def test_ma(sol):
    assert sol.moving_avg([1, 2, 3, 4], 2) == [1, 1.5, 2.5, 3.5]

def test_kv(sol):
    assert sol.parse_kv("a=1;b=two;c=") == {"a": "1", "b": "two", "c": ""}
