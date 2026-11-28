"""Day 03 solutions. Stdlib only."""
from __future__ import annotations

import csv
import heapq
import io
from collections import defaultdict
from datetime import datetime, timedelta

HALF = timedelta(minutes=30)


# 1. Join --------------------------------------------------------------------------------------
def _key(v: str) -> str:
    return (v or "").strip().upper()


def join_usage(accounts_csv: str, usage_csv: str, how: str = "inner"):
    if how not in ("inner", "left"):
        raise ValueError(how)
    accounts = {_key(r["account_id"]): r for r in csv.DictReader(io.StringIO(accounts_csv))}
    usage: dict[str, list] = defaultdict(list)
    bad = 0
    for r in csv.DictReader(io.StringIO(usage_csv)):
        try:
            usage[_key(r["account_id"])].append((r["month"].strip(), int(r["tokens"])))
        except (ValueError, TypeError, AttributeError):
            bad += 1
    rows = []
    for k, acc in accounts.items():
        base = {"account_id": k, "name": acc["name"].strip(), "region": acc["region"].strip()}
        if usage.get(k):
            rows += [{**base, "month": m, "tokens": t} for m, t in usage[k]]
        elif how == "left":
            rows.append({**base, "month": None, "tokens": None})
    unmatched = sorted(k for k in usage if k not in accounts)
    return rows, {"unmatched_usage": unmatched, "bad_rows": bad}


# 2. Resample ----------------------------------------------------------------------------------
def resample_half_hourly(readings, start: datetime, end: datetime, ffill_limit: int = 2):
    buckets: dict[datetime, list[float]] = defaultdict(list)
    for t, v in readings:
        if start <= t < end:
            slot = start + ((t - start) // HALF) * HALF
            buckets[slot].append(v)
    out, last, since = [], None, 0
    t = start
    while t < end:
        if buckets.get(t):
            last, since = sum(buckets[t]) / len(buckets[t]), 0
            out.append((t, last))
        else:
            since += 1
            out.append((t, last if last is not None and since <= ffill_limit else None))
        t += HALF
    return out


# 3. Top-k per group ---------------------------------------------------------------------------
def top_k_per_group(rows, k: int) -> dict:
    groups: dict[str, list] = defaultdict(list)
    for r in rows:
        groups[r["group"]].append(r)
    return {g: [r["item"] for r in heapq.nsmallest(k, rs, key=lambda r: (-r["score"], r["item"]))]
            for g, rs in groups.items()}
