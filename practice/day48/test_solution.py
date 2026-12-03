from datetime import datetime, timezone


def test_overlap(sol):
    assert sol.merge_intervals_count([(1, 3), (2, 4), (3, 5)]) == 2
    assert sol.merge_intervals_count([]) == 0


def test_retry(sol):
    now = datetime(2026, 12, 3, 12, 0, 0, tzinfo=timezone.utc)
    assert sol.parse_retry_header("30", now) == 30.0
    assert sol.parse_retry_header("Thu, 03 Dec 2026 12:01:00 GMT", now) == 60.0
    assert sol.parse_retry_header("Thu, 03 Dec 2026 11:00:00 GMT", now) == 0.0


def test_fan_in(sol):
    assert sol.fan_in([("a", True, 1), ("c", False, None), ("b", False, None)]) == ({"a": 1}, ["b", "c"])
