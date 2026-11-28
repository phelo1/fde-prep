from datetime import datetime, timezone

import pytest


def make(sol, statuses_headers):
    seq = iter(statuses_headers)
    return lambda req: sol.Response(*next(seq))


def test_backoff_then_success(sol):
    sleeps = []
    send = make(sol, [(503, {}), (500, {}), (200, {}, "ok")])
    r = sol.call(send, "req", sleep=sleeps.append, clock=lambda: 0)
    assert r.body == "ok" and sleeps == [0.5, 1.0]


def test_retry_after_seconds_and_http_date(sol):
    sleeps = []
    wall = datetime(2026, 11, 28, 12, 0, 0, tzinfo=timezone.utc)
    send = make(sol, [(429, {"Retry-After": "3"}), (429, {"retry-after": "Sat, 28 Nov 2026 12:00:07 GMT"}), (200, {})])
    sol.call(send, "req", sleep=sleeps.append, clock=lambda: 0, clock_wall=lambda: wall)
    assert sleeps == [3.0, 7.0]


def test_client_error_not_retried(sol):
    calls = []

    def send(req):
        calls.append(1)
        return sol.Response(404)
    with pytest.raises(sol.ClientError):
        sol.call(send, "req", sleep=lambda s: None)
    assert len(calls) == 1


def test_deadline_and_exhaustion(sol):
    with pytest.raises(sol.DeadlineExceeded):
        sol.call(make(sol, [(429, {"Retry-After": "60"})]), "r", deadline=10, sleep=lambda s: None, clock=lambda: 0)
    with pytest.raises(sol.RetriesExhausted) as e:
        sol.call(make(sol, [(502, {})] * 3), "r", max_tries=3, sleep=lambda s: None, clock=lambda: 0)
    assert e.value.response.status == 502


def test_circuit_breaker_cycle(sol):
    now = [0.0]
    cb = sol.CircuitBreaker(failure_threshold=2, reset_after=30, clock=lambda: now[0])

    def boom():
        raise IOError("down")
    for _ in range(2):
        with pytest.raises(IOError):
            cb.call(boom)
    assert cb.state == "open"
    with pytest.raises(sol.CircuitOpen):
        cb.call(lambda: "never called")
    now[0] = 31
    with pytest.raises(IOError):
        cb.call(boom)                 # half-open trial fails
    assert cb.state == "open"
    now[0] = 62
    assert cb.call(lambda: "up") == "up" and cb.state == "closed"
