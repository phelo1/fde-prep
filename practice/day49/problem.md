# Day 49
1. `rank_by_cost(calls)`: calls are (name, in_tokens, out_tokens); cost = in*3+out*15 per million; return names sorted by cost desc, ties by name.
2. `batch_retry_plan(statuses)`: list of HTTP codes; return indices to retry (429, 500-599), in order.
3. `window_hit_rate(flags, k)`: flags list of bools; return list of hit-rate over each trailing window of size k (full windows only).

Retro: note which you needed >10 min for.
