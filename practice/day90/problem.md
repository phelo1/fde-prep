# Day 90: eval summaries

1. `unchanged_cases(old, new)`: old/new are dicts id -> bool; return sorted ids present in both with the same value.
2. `fail_rate(results)`: results is a list of bools; return fraction False, 0.0 if empty.
3. `best_tag(cases)`: cases are dicts {"tag": str, "ok": bool}; return the tag with the highest pass fraction (ties: alphabetical first), None if empty.

Retro: did you handle ties and the empty list explicitly?
