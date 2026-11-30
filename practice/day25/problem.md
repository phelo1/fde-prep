# Day 25 (customer-data triage)
1. `parse_ts(s)`: parse ISO-8601 with offset to UTC-aware datetime.
2. `dedupe_latest(rows)`: rows are dicts with id, ts; keep latest per id, sorted by id.
3. `token_bucket(events, rate, cap)`: given sorted event times (s), return list of bool allowed.
Retro: note what you looked up.
