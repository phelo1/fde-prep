# Day 02: data wrangling (week 1)

Three problems, about 15 minutes each. Stdlib only.

## 1. Sessionize agent events
Events are `(user, iso_timestamp)` pairs in any order. A session is a run of one user's events with no gap longer than `gap_minutes` (default 30). Return `{user: {"sessions": n, "longest_min": float}}`. Timestamps may carry offsets (`+00:00`, `Z`); compare them as aware datetimes.

## 2. GB settlement period to UTC
GB electricity uses 30-minute settlement periods numbered from 1 at local midnight (Europe/London). A normal day has 48, the spring-forward day 46, the autumn-back day 50. Write `sp_to_utc(date, sp)` returning the UTC start of that period, and raise `ValueError` for a period that does not exist that day. Also `periods_in_day(date)`.

## 3. Keep the latest version of each record
Records `{"id", "updated_at", ...}` arrive from several exports with duplicates. Keep one per id: the latest `updated_at`; on a tie, the one that appeared last. Return them sorted by id. Rows missing `id` or with an unparseable `updated_at` are returned separately as rejects.

## Retro
- Sessionizing is a sort plus one pass; the bug people write is forgetting to sort per user.
- Settlement periods: do arithmetic in UTC from local midnight, never add 30 minutes to local wall-clock time. This is the DST bug gb-carbon-forecast avoids by storing UTC only.
- Dedup tie-break rules should be written down with the customer; "last wins" is a decision, not a fact.
