import pytest

P = {"m": (3.0, 15.0)}

def test_cost(sol):
    assert sol.total_cost([{"model": "m", "in_tok": 1000, "out_tok": 200}], P) == 0.006
    with pytest.raises(KeyError):
        sol.total_cost([{"model": "x", "in_tok": 1, "out_tok": 1}], P)

def test_budget(sol):
    assert sol.budget_exceeded_at([1, 2, 3], 4) == 2
    assert sol.budget_exceeded_at([1], 4) is None

def test_trunc(sol):
    assert sol.truncate_to_tokens([("a", 5), ("b", 3), ("c", 4)], 8) == [("b", 3), ("c", 4)]
