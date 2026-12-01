# Day 29 (customer data triage, FDE style)
1. `validate_rows(rows, required)`: return (good, bad) where bad rows lack any required key or have empty/None value; bad entries are (index, missing_keys).
2. `merge_configs(base, override)`: deep-merge dicts; override wins; lists replaced; inputs not mutated.
3. `p95(values)`: nearest-rank 95th percentile; None for empty.
Retro: note what you looked up.
