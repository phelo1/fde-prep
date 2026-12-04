import pytest


def test_tokens(sol):
    ms = [{"role": "user", "tokens": 3}, {"role": "assistant", "tokens": 5}, {"role": "user", "tokens": 2}]
    assert sol.count_tokens_by_role(ms) == {"user": 5, "assistant": 5}


def test_backoff(sol):
    assert [sol.next_backoff(a) for a in (0, 1, 5, 10)] == [1.0, 2.0, 30.0, 30.0]
    with pytest.raises(ValueError):
        sol.next_backoff(-1)


def test_breach(sol):
    assert sol.earliest_breach([1, 2, 9, 10], 5) == 2
    assert sol.earliest_breach([1], 5) == -1
