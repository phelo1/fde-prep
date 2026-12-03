import pytest


def test_topo(sol):
    assert sol.topo_order({"c": ["a", "b"], "b": ["a"]}) == ["a", "b", "c"]
    with pytest.raises(ValueError):
        sol.topo_order({"a": ["b"], "b": ["a"]})


def test_sse(sol):
    assert sol.parse_sse_data(["data: a", "data: b", "", "event: x", "data: c"]) == ["a\nb", "c"]


def test_ema(sol):
    assert sol.exp_moving_avg([10, 20], 0.5) == [10, 15]
    assert sol.exp_moving_avg([], 0.5) == []
