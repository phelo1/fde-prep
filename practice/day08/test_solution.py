import pytest


def test_ttl_lru_hits_expiry_and_eviction(sol):
    now = [0.0]
    calls = []

    @sol.ttl_lru(maxsize=2, ttl=10, clock=lambda: now[0])
    def f(x, y=0):
        calls.append(x)
        return x + y
    assert f(1) == 1 and f(1) == 1 and f(2) == 2
    f(1)                    # 1 is now most recent
    f(3)                    # evicts 2
    f(2)
    assert calls == [1, 2, 3, 2]
    now[0] = 11
    f(2)                    # expired
    assert calls[-1] == 2 and f(2, y=1) == 3
    s = f.cache_stats()
    assert s["hits"] == 2 and s["evictions"] >= 1 and s["size"] == 2


def test_ttl_lru_does_not_cache_exceptions(sol):
    n = []

    @sol.ttl_lru()
    def g():
        n.append(1)
        raise ValueError
    for _ in range(2):
        with pytest.raises(ValueError):
            g()
    assert len(n) == 2


def test_idempotent_store(sol):
    now = [0.0]
    store = sol.IdempotentStore(ttl=100, clock=lambda: now[0])
    refunds = []

    def refund(p):
        refunds.append(p["amount"])
        return {"refund_id": len(refunds)}
    assert store.run("k1", {"amount": 10, "cur": "EUR"}, refund) == {"refund_id": 1}
    assert store.run("k1", {"cur": "EUR", "amount": 10}, refund) == {"refund_id": 1}  # key order irrelevant
    with pytest.raises(sol.IdempotencyConflict):
        store.run("k1", {"amount": 99, "cur": "EUR"}, refund)
    assert refunds == [10]
    now[0] = 101
    store.run("k1", {"amount": 99, "cur": "EUR"}, refund)
    assert refunds == [10, 99]


def test_failed_call_is_not_stored(sol):
    store = sol.IdempotentStore()
    attempts = []

    def flaky(p):
        attempts.append(1)
        if len(attempts) == 1:
            raise TimeoutError
        return "ok"
    with pytest.raises(TimeoutError):
        store.run("k", {}, flaky)
    assert store.run("k", {}, flaky) == "ok" and len(attempts) == 2
