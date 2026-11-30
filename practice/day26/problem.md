# Day 26 (agent eval helpers)
1. `pass_rate(results)`: results list of dicts with `ok` bool; return fraction passing (0.0 if empty).
2. `group_by(rows, key)`: dict of key value -> list of rows.
3. `retry(fn, n)`: call fn up to n times until it doesn't raise; return result, re-raise last error.
Retro: note what you looked up.
