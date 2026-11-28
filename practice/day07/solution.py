"""Day 07 solutions. Stdlib only."""
from __future__ import annotations

import time
from dataclasses import dataclass, field
from datetime import datetime, timezone
from email.utils import parsedate_to_datetime


@dataclass
class Response:
    status: int
    headers: dict = field(default_factory=dict)
    body: object = None


class ClientError(Exception):
    def __init__(self, response):
        super().__init__(f"HTTP {response.status}")
        self.response = response


class RetriesExhausted(Exception):
    def __init__(self, response):
        super().__init__(f"gave up after HTTP {response.status}")
        self.response = response


class DeadlineExceeded(Exception):
    pass


def _retry_after(headers: dict, now_wall: datetime) -> float | None:
    value = {k.lower(): v for k, v in headers.items()}.get("retry-after")
    if value is None:
        return None
    try:
        return max(0.0, float(value))
    except ValueError:
        try:
            return max(0.0, (parsedate_to_datetime(value) - now_wall).total_seconds())
        except (TypeError, ValueError):
            return None


# 1. Client ------------------------------------------------------------------------------------
def call(send, request, max_tries=4, base=0.5, deadline=10.0, sleep=time.sleep, clock=time.monotonic,
         clock_wall=lambda: datetime.now(timezone.utc)):
    t0 = clock()
    resp = None
    for attempt in range(max_tries):
        resp = send(request)
        if 200 <= resp.status < 300:
            return resp
        if resp.status != 429 and resp.status < 500:
            raise ClientError(resp)
        if attempt == max_tries - 1:
            break
        delay = _retry_after(resp.headers, clock_wall())
        if delay is None:
            delay = base * 2 ** attempt
        if clock() - t0 + delay > deadline:
            raise DeadlineExceeded(f"next retry in {delay:.1f}s would pass the {deadline}s deadline")
        sleep(delay)
    raise RetriesExhausted(resp)


# 2. Circuit breaker ---------------------------------------------------------------------------
class CircuitOpen(Exception):
    pass


class CircuitBreaker:
    def __init__(self, failure_threshold=3, reset_after=30.0, clock=time.monotonic):
        self.threshold, self.reset_after, self.clock = failure_threshold, reset_after, clock
        self.state, self.failures, self.opened_at = "closed", 0, None

    def call(self, fn, *args, **kwargs):
        if self.state == "open":
            if self.clock() - self.opened_at < self.reset_after:
                raise CircuitOpen("circuit open")
            self.state = "half_open"
        try:
            result = fn(*args, **kwargs)
        except Exception:
            self.failures += 1
            if self.state == "half_open" or self.failures >= self.threshold:
                self.state, self.opened_at = "open", self.clock()
            raise
        self.state, self.failures = "closed", 0
        return result
