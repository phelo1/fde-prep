import pytest


def test_pack(sol):
    m = [("a", 5), ("b", 3), ("c", 4)]
    assert sol.pack_messages(m, 7) == [("c", 4), ("b", 3)] or sol.pack_messages(m, 7) == [("b", 3), ("c", 4)]
    assert sol.pack_messages(m, 7) == [("b", 3), ("c", 4)]
    assert sol.pack_messages(m, 2) == []


def test_split(sol):
    assert sol.split_sentences("Aa. Bb. Cc", 6) == ["Aa. Bb", "Cc"]
    assert sol.split_sentences("Long sentence here", 5) == ["Long sentence here"]


def test_cost(sol):
    p = {"m": (3.0, 15.0)}
    assert sol.cost_usd([{"model": "m", "in": 1000, "out": 100}], p) == 0.0045
    with pytest.raises(KeyError):
        sol.cost_usd([{"model": "x", "in": 1, "out": 1}], p)
