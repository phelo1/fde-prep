import json
from datetime import datetime, timedelta

import pytest



def test_latency_report_skips_bad_lines_and_sorts_by_p95(sol):
    lines = [json.dumps({"tool": "a", "ms": m, "ok": True}) for m in (10, 20, 30, 40)]
    lines += [json.dumps({"tool": "b", "ms": 500, "ok": False}), "not json", json.dumps({"tool": "c"})]
    rep, bad = sol.latency_report(lines)
    assert bad == 2
    assert [r["tool"] for r in rep] == ["b", "a"]
    a = rep[1]
    assert (a["p50"], a["p95"], a["error_rate"]) == (20, 40, 0)
    assert rep[0]["error_rate"] == 1


def test_retry_backs_off_then_succeeds(sol):
    calls, sleeps = [], []

    def flaky():
        calls.append(1)
        if len(calls) < 3:
            raise sol.TransientError
        return "ok"
    assert sol.retry(flaky, base=1, sleep=sleeps.append, rand=lambda: 1.0) == "ok"
    assert sleeps == [1, 2]


def test_retry_gives_up_and_does_not_retry_other_errors(sol):
    with pytest.raises(sol.TransientError):
        sol.retry(lambda: (_ for _ in ()).throw(sol.TransientError()), max_tries=2, sleep=lambda s: None)
    n = []
    with pytest.raises(ValueError):
        sol.retry(lambda: n.append(1) or (_ for _ in ()).throw(ValueError()), sleep=lambda s: None)
    assert len(n) == 1


def test_cleanest_window_respects_gaps(sol):
    t0 = datetime(2026, 11, 28)
    h = timedelta(minutes=30)
    pts = [(t0, 100), (t0 + h, 10), (t0 + 3 * h, 12), (t0 + 4 * h, 14), (t0 + 5 * h, 200)]
    start, avg = sol.cleanest_window(pts, 2)
    assert start == t0 + 3 * h and avg == 13  # (10, 12) would span the gap
    assert sol.cleanest_window(pts, 4) is None
