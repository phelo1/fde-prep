from datetime import date, datetime, timezone

import pytest


def test_sessionize_splits_on_gap_and_handles_unsorted_offsets(sol):
    ev = [("a", "2026-11-28T10:00:00Z"), ("a", "2026-11-28T10:20:00+00:00"),
          ("b", "2026-11-28T09:00:00Z"), ("a", "2026-11-28T11:30:00Z"),
          ("a", "2026-11-28T13:15:00+03:00")]  # 10:15Z, out of order
    out = sol.sessionize(ev)
    assert out["a"] == {"sessions": 2, "longest_min": 20.0}
    assert out["b"] == {"sessions": 1, "longest_min": 0.0}


def test_settlement_periods_across_dst(sol):
    assert sol.periods_in_day(date(2026, 11, 28)) == 48
    assert sol.periods_in_day(date(2026, 3, 29)) == 46   # spring forward
    assert sol.periods_in_day(date(2026, 10, 25)) == 50  # clocks back
    assert sol.sp_to_utc(date(2026, 7, 1), 1) == datetime(2026, 6, 30, 23, 0, tzinfo=timezone.utc)
    assert sol.sp_to_utc(date(2026, 10, 25), 50) == datetime(2026, 10, 25, 23, 30, tzinfo=timezone.utc)
    with pytest.raises(ValueError):
        sol.sp_to_utc(date(2026, 3, 29), 47)


def test_latest_per_id_tie_break_and_rejects(sol):
    rows = [{"id": 2, "updated_at": "2026-01-01T00:00:00Z", "v": "old"},
            {"id": 1, "updated_at": "2026-01-02T00:00:00Z", "v": "x"},
            {"id": 2, "updated_at": "2026-01-03T00:00:00Z", "v": "new"},
            {"id": 1, "updated_at": "2026-01-02T00:00:00Z", "v": "y"},  # tie: last wins
            {"updated_at": "2026-01-01"}, {"id": 3, "updated_at": "yesterday"}]
    kept, rejects = sol.latest_per_id(rows)
    assert [(r["id"], r["v"]) for r in kept] == [(1, "y"), (2, "new")]
    assert len(rejects) == 2
