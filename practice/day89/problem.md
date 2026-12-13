# Day 89: eval summaries

1. `regressed_cases(old, new)`: old/new are dicts id -> bool; return sorted ids True in old and False in new (ids missing from either are ignored).
2. `pass_rate(results)`: results is a list of bools; return fraction True, 0.0 if empty.
3. `tag_pass_rates(cases)`: cases are dicts {"tag": str, "ok": bool}; return {tag: pass fraction}, tags sorted.

Retro: did you guard the empty case before dividing?
