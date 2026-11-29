import pytest


def test_periods(sol):
    assert sol.settlement_periods("2026-06-10") == 48
    assert sol.settlement_periods("2026-03-29") == 46
    assert sol.settlement_periods("2026-10-25") == 50


def test_to_utc(sol):
    assert sol.to_utc("2026-07-01 12:00") == "2026-07-01T11:00:00Z"
    assert sol.to_utc("2026-12-01 12:00") == "2026-12-01T12:00:00Z"
    with pytest.raises(ValueError):
        sol.to_utc("2026-03-29 01:30")


def test_floor(sol):
    assert sol.floor_half_hour("2026-01-01T10:47:12Z") == "2026-01-01T10:30:00Z"
    assert sol.floor_half_hour("2026-01-01T10:29:59Z") == "2026-01-01T10:00:00Z"
