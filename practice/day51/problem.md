# Day 51
1. `count_tokens_by_role(messages)`: messages are dicts with `role` and `tokens`; return {role: total tokens}.
2. `next_backoff(attempt, base=1.0, cap=30.0)`: exponential delay base*2**attempt, capped; raise ValueError if attempt < 0.
3. `earliest_breach(values, limit)`: index of the first value above limit, or -1.

Retro: note which you needed >10 min for.
