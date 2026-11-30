def test_rs(sol):
    assert sol.rolling_sum([1, 2, 3, 4], 2) == [3, 5, 7]

def test_inv(sol):
    assert sol.invert({"a": 1, "b": 1, "c": 2}) == {1: ["a", "b"], 2: ["c"]}

def test_clamp(sol):
    assert sol.clamp(5, 0, 3) == 3
