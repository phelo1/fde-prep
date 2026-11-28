# Day 06: calling APIs well (week 3)

## 1. Cursor paginator
`fetch(cursor) -> {"items": [...], "next": cursor_or_None}`. Write a generator `paginate(fetch, max_pages=None)` that yields items across pages. Stop when `next` is `None` or missing, raise `PaginationLoop` if the API returns a cursor it already gave (a real bug in real APIs), and stop after `max_pages` if set.

## 2. Token bucket rate limiter
`TokenBucket(rate, capacity, clock=time.monotonic)`: `try_acquire(n=1) -> bool` and `wait_time(n=1) -> float` (seconds until `n` tokens are available, 0 if now). Starts full. Requests for more than `capacity` raise `ValueError`. Inject the clock so tests don't sleep.

## 3. Offset paginator with a total that changes
`fetch(offset, limit) -> {"items": [...], "total": int}`. Yield every item exactly once by `id` even though new items are inserted at the head between calls (which shifts offsets). Strategy: de-duplicate by id and stop on an empty page or when `offset >= total`.

## Retro
- Prefer cursor pagination when the API offers it; offset pagination under concurrent writes duplicates or skips.
- A limiter you can't test without sleeping is a limiter nobody tests.
