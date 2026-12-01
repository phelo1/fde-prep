def test_utc(sol):
    assert sol.to_utc("2026-07-01T12:00:00", "Europe/London") == "2026-07-01T11:00:00Z"
    assert sol.to_utc("2026-12-01T12:00:00", "Europe/London") == "2026-12-01T12:00:00Z"

def test_bucket(sol):
    assert sol.half_hour_bucket("2026-12-01T10:47:12Z") == "2026-12-01T10:30:00Z"
    assert sol.half_hour_bucket("2026-12-01T10:05:00Z") == "2026-12-01T10:00:00Z"

def test_window(sol):
    assert sol.cheapest_window([5, 1, 1, 9, 0, 0], 2) == 4
    assert sol.cheapest_window([3, 3], 2) == 0
    assert sol.cheapest_window([1], 2) is None
