"""Day 01 solutions. Stdlib only."""
from __future__ import annotations

import json
import math
import random
import time
from collections import defaultdict
from datetime import datetime, timedelta


# 1. Agent trace latency report -------------------------------------------------------------
def nearest_rank(sorted_vals: list[float], p: float) -> float:
    k = max(1, math.ceil(p / 100 * len(sorted_vals)))
    return sorted_vals[k - 1]


def latency_report(lines) -> tuple[list[dict], int]:
    by_tool: dict[str, list] = defaultdict(list)
    bad = 0
    for line in lines:
        try:
            r = json.loads(line)
            tool, ms, ok = r["tool"], float(r["ms"]), bool(r["ok"])
        except (ValueError, KeyError, TypeError):
            bad += 1
            continue
        by_tool[tool].append((ms, ok))
    out = []
    for tool, calls in by_tool.items():
        ms = sorted(c[0] for c in calls)
        out.append({"tool": tool, "calls": len(calls),
                    "error_rate": round(sum(not c[1] for c in calls) / len(calls), 3),
                    "p50": nearest_rank(ms, 50), "p95": nearest_rank(ms, 95)})
    out.sort(key=lambda d: (-d["p95"], d["tool"]))
    return out, bad


# 2. Retry with exponential backoff --------------------------------------------------------
class TransientError(Exception):
    pass


def retry(fn, max_tries=5, base=0.5, cap=8.0, sleep=time.sleep, rand=random.random):
    for attempt in range(max_tries):
        try:
            return fn()
        except TransientError:
            if attempt == max_tries - 1:
                raise
            sleep(rand() * min(cap, base * 2 ** attempt))  # full jitter


# 3. Cleanest contiguous window ------------------------------------------------------------
def cleanest_window(points: list[tuple[datetime, float]], k: int,
                    step: timedelta = timedelta(minutes=30)):
    pts = sorted(points)
    best, best_start = None, None
    run_start, total = 0, 0.0
    for i, (t, v) in enumerate(pts):
        if i and t - pts[i - 1][0] != step:  # gap: restart the run
            run_start, total = i, 0.0
        total += v
        if i - run_start + 1 > k:
            total -= pts[i - k][1]
        if i - run_start + 1 >= k and (best is None or total < best):
            best, best_start = total, pts[i - k + 1][0]
    return None if best is None else (best_start, best / k)
