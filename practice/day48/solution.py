from datetime import datetime, timezone
from email.utils import parsedate_to_datetime


def merge_intervals_count(intervals):
    ev = []
    for s, e in intervals:
        ev.append((s, 1))
        ev.append((e, -1))
    ev.sort()  # ends (-1) sort before starts at same time
    cur = best = 0
    for _, d in ev:
        cur += d
        best = max(best, cur)
    return best


def parse_retry_header(value, now):
    v = str(value).strip()
    if v.isdigit():
        return float(v)
    dt = parsedate_to_datetime(v)
    if dt.tzinfo is None:
        dt = dt.replace(tzinfo=timezone.utc)
    return max(0.0, (dt - now).total_seconds())


def fan_in(results):
    ok = {n: v for n, good, v in results if good}
    bad = sorted(n for n, good, _ in results if not good)
    return ok, bad
