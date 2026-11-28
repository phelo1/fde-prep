# Day 07: calling APIs well (week 3)

## 1. A client that respects Retry-After and a deadline
`send(request) -> Response(status, headers, body)` is the transport (inject a fake). Write `call(send, request, max_tries=4, base=0.5, deadline=10.0, sleep=..., clock=...)`:
- 2xx: return the response.
- 429 and 5xx: retry. If `Retry-After` is present use it (seconds, or an HTTP-date relative to `clock_wall()`), else exponential backoff `base * 2**attempt` (no jitter here, to keep tests exact).
- Other 4xx: raise `ClientError` immediately (don't retry a bad request).
- Never sleep past the overall `deadline` (seconds since the first attempt): raise `DeadlineExceeded` instead of starting a sleep that would cross it.
- After `max_tries`, raise `RetriesExhausted` carrying the last response.

## 2. Circuit breaker
`CircuitBreaker(failure_threshold=3, reset_after=30, clock=...)` wrapping calls: closed → open after N consecutive failures; while open, calls raise `CircuitOpen` without calling through; after `reset_after` seconds one trial call is allowed (half-open): success closes it, failure re-opens it and restarts the timer.

## Retro
- The server's `Retry-After` beats my schedule: it knows its own load.
- A deadline is what the caller actually cares about; retries are an implementation detail.
- Circuit breakers protect the *upstream* during an outage, and give fast failures to the caller so an agent can fall back.
