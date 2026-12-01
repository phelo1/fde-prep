import pytest

def test_ttl(sol):
    c = {"a": (1, 100)}
    assert sol.ttl_cache_get(c, "a", 105, 10) == 1
    assert sol.ttl_cache_get(c, "a", 111, 10) is None
    assert sol.ttl_cache_get(c, "b", 105, 10) is None

def test_idem(sol):
    calls = []
    seen = {}
    f = lambda: calls.append(1) or len(calls)
    assert sol.idempotent_apply(seen, "r", f) == 1
    assert sol.idempotent_apply(seen, "r", f) == 1
    assert len(calls) == 1

def test_batch(sol):
    assert list(sol.batch(range(5), 2)) == [[0, 1], [2, 3], [4]]
    with pytest.raises(ValueError):
        list(sol.batch([1], 0))
