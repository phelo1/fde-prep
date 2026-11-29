# Day 18: resilient tool calls (retry, backoff, idempotency) for customer integrations
1. `retry(fn, attempts, base_delay, sleep)`: call fn(); on exceptions retry with exponential backoff (base_delay*2**i) via injected sleep; re-raise the last error after `attempts`.
2. `dedupe_events(events)`: events are dicts with `id`; keep the first occurrence of each id, preserving order.
3. `redact(d, keys)`: return a deep copy of nested dict/list with values of any key in `keys` replaced by "***".
Retro: why inject `sleep` instead of calling time.sleep, and why must retried writes be idempotent?
