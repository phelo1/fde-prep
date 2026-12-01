# Day 32 (caching and idempotency)
1. `ttl_cache_get(cache, key, now, ttl)`: cache maps key to (value, stored_at); return value if now - stored_at <= ttl else None.
2. `idempotent_apply(seen, request_id, fn)`: call fn() once per request_id; repeats return the stored result. seen is a dict.
3. `batch(items, size)`: yield lists of at most size items; size < 1 raises ValueError.
Retro: note what you looked up.
