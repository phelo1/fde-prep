"""Day 02 solutions. Stdlib only."""
from __future__ import annotations

from collections import defaultdict
from datetime import date, datetime, time, timedelta, timezone
from zoneinfo import ZoneInfo

LONDON = ZoneInfo("Europe/London")


def _parse(ts: str) -> datetime:
    dt = datetime.fromisoformat(ts.replace("Z", "+00:00"))
    return dt if dt.tzinfo else dt.replace(tzinfo=timezone.utc)


# 1. Sessionize --------------------------------------------------------------------------------
def sessionize(events, gap_minutes: int = 30) -> dict:
    by_user: dict[str, list[datetime]] = defaultdict(list)
    for user, ts in events:
        by_user[user].append(_parse(ts))
    gap = timedelta(minutes=gap_minutes)
    out = {}
    for user, times in by_user.items():
        times.sort()
        sessions, longest = 1, timedelta(0)
        start = prev = times[0]
        for t in times[1:]:
            if t - prev > gap:
                longest = max(longest, prev - start)
                sessions += 1
                start = t
            prev = t
        longest = max(longest, prev - start)
        out[user] = {"sessions": sessions, "longest_min": longest.total_seconds() / 60}
    return out


# 2. Settlement periods ------------------------------------------------------------------------
def _local_midnight_utc(d: date) -> datetime:
    return datetime.combine(d, time(0), tzinfo=LONDON).astimezone(timezone.utc)


def periods_in_day(d: date) -> int:
    length = _local_midnight_utc(d + timedelta(days=1)) - _local_midnight_utc(d)
    return int(length / timedelta(minutes=30))


def sp_to_utc(d: date, sp: int) -> datetime:
    if not 1 <= sp <= periods_in_day(d):
        raise ValueError(f"settlement period {sp} does not exist on {d}")
    return _local_midnight_utc(d) + timedelta(minutes=30 * (sp - 1))


# 3. Latest version per id ---------------------------------------------------------------------
def latest_per_id(rows):
    best: dict = {}
    rejects = []
    for i, r in enumerate(rows):
        try:
            key = r["id"]
            ts = _parse(r["updated_at"])
        except (KeyError, TypeError, ValueError):
            rejects.append(r)
            continue
        if key not in best or (ts, i) >= best[key][:2]:
            best[key] = (ts, i, r)
    kept = [best[k][2] for k in sorted(best, key=str)]
    return kept, rejects
