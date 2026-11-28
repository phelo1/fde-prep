# Day 01 (2026-11-28)

Three short problems, about 15 minutes each.

## 1. Agent trace latency report
An agent writes one JSON object per line: `{"run": "r1", "step": 3, "tool": "search_law", "ms": 412, "ok": true}`. Lines can be malformed or missing fields. Return, per tool: call count, error rate, p50 and p95 latency (nearest-rank), sorted by p95 descending. Skip and count bad lines.

## 2. Retry with exponential backoff
Wrap a callable that raises `TransientError` sometimes. Retry up to `max_tries` with delays `base * 2**attempt`, capped at `cap`, plus full jitter. Don't retry other exceptions. Inject `sleep` and `rand` so it is testable without waiting.

## 3. Cleanest contiguous window
Given half-hourly `(timestamp, gCO2/kWh)` points, possibly with gaps, find the start of the cleanest contiguous block of `k` slots. A block may not span a gap. Return None if no block fits. O(n).

## Retro
- p95 by nearest-rank is fine for small n; with real traffic I'd use a streaming sketch (t-digest) instead of sorting.
- Backoff: in production also respect a server's `Retry-After` header before my own schedule.
- Window: the same sliding sum is what `gb-carbon-forecast`'s recommender does; the gap rule is the part people forget.
