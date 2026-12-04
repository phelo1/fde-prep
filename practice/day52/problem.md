# Day 52
1. `group_by_key(items, key)`: items are dicts; return {value of key: list of items}, preserving order; items missing the key go under None.
2. `jitter_bounds(delay, frac=0.25)`: return (delay*(1-frac), delay*(1+frac)); raise ValueError if frac not in [0,1].
3. `longest_gap(timestamps)`: largest difference between consecutive sorted timestamps; 0 if fewer than 2.

Retro: note which you needed >10 min for.
