# Day 19: rate limiting and pagination for customer API integrations
1. `TokenBucket(rate, capacity, now)`: `allow(t)` returns True and consumes a token if available at time t (tokens refill at `rate`/sec up to capacity); else False.
2. `paginate(fetch)`: `fetch(cursor)` returns `(items, next_cursor)`; yield all items until next_cursor is None.
3. `chunk(seq, n)`: yield lists of at most n items.
Retro: why pass time in rather than reading the clock? What breaks if a paginator trusts a cursor forever?
