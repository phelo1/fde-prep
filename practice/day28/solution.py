from datetime import datetime, timezone
from zoneinfo import ZoneInfo

def to_utc(iso_local, tz):
    d = datetime.fromisoformat(iso_local).replace(tzinfo=ZoneInfo(tz))
    return d.astimezone(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

def half_hour_bucket(iso_utc):
    d = datetime.fromisoformat(iso_utc.replace("Z", "+00:00"))
    d = d.replace(minute=0 if d.minute < 30 else 30, second=0, microsecond=0)
    return d.strftime("%Y-%m-%dT%H:%M:%SZ")

def cheapest_window(prices, n):
    if n <= 0 or len(prices) < n:
        return None
    sums = [sum(prices[i:i + n]) for i in range(len(prices) - n + 1)]
    return sums.index(min(sums))
