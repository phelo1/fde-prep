# Day 88: eval diffing

1. `fixed_cases(old, new)`: old/new are dicts id -> bool; return sorted ids False in old and True in new (ids missing from either are ignored).
2. `score_delta(old, new)`: old/new are lists of floats of equal length; return mean(new) - mean(old); 0.0 if empty.
3. `tag_counts(cases)`: cases are dicts {"tag": str}; return {tag: count}, tags sorted.

Retro: did you handle the empty list before dividing?
