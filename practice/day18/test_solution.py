import pytest


def test_retry(sol):
    calls, delays = [], []
    def f():
        calls.append(1)
        if len(calls) < 3:
            raise RuntimeError("x")
        return "ok"
    assert sol.retry(f, 5, 1, delays.append) == "ok"
    assert delays == [1, 2]


def test_retry_fails(sol):
    delays = []
    def f():
        raise ValueError("boom")
    with pytest.raises(ValueError):
        sol.retry(f, 3, 0.5, delays.append)
    assert delays == [0.5, 1.0]


def test_dedupe(sol):
    ev = [{"id": 1, "v": "a"}, {"id": 2}, {"id": 1, "v": "b"}]
    assert sol.dedupe_events(ev) == [{"id": 1, "v": "a"}, {"id": 2}]


def test_redact(sol):
    d = {"a": {"token": "t", "n": 1}, "l": [{"token": "z"}]}
    r = sol.redact(d, {"token"})
    assert r == {"a": {"token": "***", "n": 1}, "l": [{"token": "***"}]}
    assert d["a"]["token"] == "t"
