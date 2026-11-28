# Day 08: calling APIs well (week 4)

## 1. TTL + LRU cache decorator
`@ttl_lru(maxsize=128, ttl=60, clock=time.monotonic)` caches results by positional and keyword args. Entries expire after `ttl` seconds; when full, evict the least recently *used*. Expose `fn.cache_stats() -> {"hits", "misses", "evictions", "size"}` and `fn.cache_clear()`. Exceptions are not cached.

## 2. Idempotency keys for write calls
Agents retry. A retried "create refund" must not refund twice. `IdempotentStore(ttl=86400, clock=...)` with `run(key, payload, fn)`:
- First time: call `fn(payload)`, store and return the result.
- Same key + same payload: return the stored result without calling `fn`.
- Same key + different payload: raise `IdempotencyConflict`.
- If `fn` raises, store nothing (the caller may retry).
- Keys expire after `ttl`.
Compare payloads by a stable hash (sorted-key JSON, SHA-256).

## Retro
- `functools.lru_cache` has no TTL; for API responses staleness matters more than size.
- Idempotency belongs at the tool boundary (the MCP server), not in the prompt: the model can't be trusted to not retry.
