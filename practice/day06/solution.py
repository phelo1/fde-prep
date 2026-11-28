"""Day 06 solutions. Stdlib only."""
from __future__ import annotations

import time


# 1. Cursor paginator --------------------------------------------------------------------------
class PaginationLoop(RuntimeError):
    pass


def paginate(fetch, max_pages: int | None = None):
    cursor, seen, pages = None, set(), 0
    while True:
        page = fetch(cursor)
        pages += 1
        yield from page.get("items", [])
        cursor = page.get("next")
        if cursor is None or (max_pages is not None and pages >= max_pages):
            return
        if cursor in seen:
            raise PaginationLoop(f"cursor {cursor!r} repeated")
        seen.add(cursor)


# 2. Token bucket ------------------------------------------------------------------------------
class TokenBucket:
    def __init__(self, rate: float, capacity: float, clock=time.monotonic):
        self.rate, self.capacity, self.clock = rate, capacity, clock
        self.tokens, self.last = capacity, clock()

    def _refill(self):
        now = self.clock()
        self.tokens = min(self.capacity, self.tokens + (now - self.last) * self.rate)
        self.last = now

    def _check(self, n):
        if n > self.capacity:
            raise ValueError("request larger than bucket capacity")

    def try_acquire(self, n: float = 1) -> bool:
        self._check(n)
        self._refill()
        if self.tokens >= n:
            self.tokens -= n
            return True
        return False

    def wait_time(self, n: float = 1) -> float:
        self._check(n)
        self._refill()
        return max(0.0, (n - self.tokens) / self.rate)


# 3. Offset paginator under inserts ------------------------------------------------------------
def paginate_offset(fetch, limit: int = 100):
    seen, offset = set(), 0
    while True:
        page = fetch(offset, limit)
        items = page.get("items", [])
        if not items:
            return
        for it in items:
            if it["id"] not in seen:
                seen.add(it["id"])
                yield it
        offset += len(items)
        if offset >= page.get("total", 0):
            return
