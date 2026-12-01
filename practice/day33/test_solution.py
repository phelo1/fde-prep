import pytest

def test_money(sol):
    assert sol.parse_money("£1,234.50") == 1234.5
    assert sol.parse_money("1.5k") == 1500
    with pytest.raises(ValueError):
        sol.parse_money("abc")

def test_json(sol):
    assert sol.extract_json('Sure: {"a": {"b": "}"}} done') == {"a": {"b": "}"}}
    assert sol.extract_json("none") is None

def test_wm(sol):
    assert sol.weighted_mean([(1, 1), (3, 3)]) == 2.5
    assert sol.weighted_mean([]) is None
