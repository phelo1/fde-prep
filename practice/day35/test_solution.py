from datetime import datetime, timezone


def test_trim(sol):
    m = ["sys", "aa", "bbbb", "c"]
    assert sol.trim_history(m, 8, len) == ["sys", "bbbb", "c"]
    assert sol.trim_history([], 5, len) == []


def test_diff(sol):
    d = sol.diff_dicts({"a": 1, "b": 2}, {"b": 3, "c": 4})
    assert d == {"added": {"c": 4}, "removed": {"a": 1}, "changed": {"b": (2, 3)}}


def test_retry(sol):
    now = datetime(2026, 12, 2, 0, 0, 0, tzinfo=timezone.utc)
    assert sol.retry_after_seconds("30", now) == 30.0
    assert sol.retry_after_seconds("Wed, 02 Dec 2026 00:01:00 GMT", now) == 60.0
    assert sol.retry_after_seconds("Wed, 02 Dec 2026 00:00:00 GMT", now.replace(hour=5)) == 0.0
    assert sol.retry_after_seconds("junk", now) is None
