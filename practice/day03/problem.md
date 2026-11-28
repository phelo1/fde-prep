# Day 03: data wrangling (week 1)

## 1. Join two CSV exports
A customer sends `accounts.csv` (`account_id,name,region`) and `usage.csv` (`account_id,month,tokens`). IDs come with stray whitespace and mixed case (`" AC-01"`, `"ac-01"`). Write `join_usage(accounts_csv, usage_csv, how="inner"|"left")` returning rows `{"account_id", "name", "region", "month", "tokens"}` (tokens as int, `None` for left-join misses) plus a report `{"unmatched_usage": [...ids], "bad_rows": n}`. A usage row with non-integer tokens counts as bad.

## 2. Resample to half-hours with a fill limit
Irregular readings `(datetime, value)` go onto a half-hourly UTC grid between `start` (inclusive) and `end` (exclusive). Each slot's value is the mean of readings in `[slot, slot+30min)`. Empty slots are forward-filled from the last non-empty slot for at most `ffill_limit` slots, then `None`.

## 3. Top-k per group
From rows `{"group", "item", "score"}`, return the `k` highest-scoring items per group, ties broken by item name ascending. Use `heapq` so it is O(n log k) per group.

## Retro
- Normalise join keys once, at the boundary, and report what didn't match: the unmatched list is what you show the customer in week one.
- A forward-fill limit stops one dead sensor from silently flattening a whole day.
- `heapq.nlargest` with a key is fine; know when sorting everything is simpler.
