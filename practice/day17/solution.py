from datetime import datetime, timedelta, timezone
from zoneinfo import ZoneInfo

L = ZoneInfo("Europe/London")
U = timezone.utc


def settlement_periods(date_str):
    d = datetime.strptime(date_str, "%Y-%m-%d")
    s = datetime(d.year, d.month, d.day, tzinfo=L).astimezone(U)
    n = d + timedelta(days=1)
    e = datetime(n.year, n.month, n.day, tzinfo=L).astimezone(U)
    return int((e - s).total_seconds() // 1800)


def to_utc(local_str):
    d = datetime.strptime(local_str, "%Y-%m-%d %H:%M")
    a = d.replace(tzinfo=L)
    if a.astimezone(U).astimezone(L).replace(tzinfo=None) != d:
        raise ValueError("nonexistent local time")
    return a.astimezone(U).strftime("%Y-%m-%dT%H:%M:%SZ")


def floor_half_hour(iso_utc):
    d = datetime.strptime(iso_utc, "%Y-%m-%dT%H:%M:%SZ")
    d = d.replace(minute=0 if d.minute < 30 else 30, second=0)
    return d.strftime("%Y-%m-%dT%H:%M:%SZ")
