# Day 61
1. `dedupe_ids(events)`: events are dicts with "id"; keep the first event per id, preserve order.
2. `p_over(xs, limit)`: fraction of values strictly above limit; 0.0 for empty.
3. `backoff_total(n, base, cap)`: total wait for n retries with delays min(cap, base*2**i), i=0..n-1.

Retro: note which you needed hints for.
