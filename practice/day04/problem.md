# Day 04: data wrangling (week 2)

## 1. Flatten and unflatten JSON
`flatten({"a": {"b": 1, "c": [10, {"d": 2}]}})` → `{"a.b": 1, "a.c.0": 10, "a.c.1.d": 2}`. Empty dicts and lists are kept as leaves. `unflatten` reverses it, rebuilding lists where every key at a level is a contiguous integer from 0.

## 2. Point-in-time (as-of) lookup
A forecast is revised many times: rows `(target_ts, published_at, value)`. Build `Vintages(rows)` with `as_of(target_ts, issued_at)` returning the latest value published **at or before** `issued_at`, else `None`. Use `bisect`; lookups must be O(log n). This is the leakage guard behind gb-carbon-forecast's feature table.

## 3. Merge maintenance windows
Given `(start, end)` windows (possibly overlapping, touching or unsorted), merge them and return the merged list plus the total free time inside `[day_start, day_end)`.

## Retro
- Flattening keys with dots breaks if a key already contains a dot; with a customer's data I'd pick a separator that can't appear, or escape it.
- As-of joins are the single most common leakage bug in forecasting work. Test the "published exactly at issue time" edge.
- Interval merging: sort by start, then one pass. Decide whether touching intervals merge (here: yes).
