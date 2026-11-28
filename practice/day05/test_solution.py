from decimal import Decimal

import pytest


def test_diff_snapshots(sol):
    old = [{"id": 1, "a": 1, "b": 2}, {"id": 2, "a": 1}, {"id": 3}]
    new = [{"id": 1, "a": 1, "b": 3, "c": 0}, {"id": 2, "a": 1}, {"id": 4}]
    assert sol.diff_snapshots(old, new) == {
        "added": [4], "removed": [3], "changed": {1: {"b": (2, 3), "c": (None, 0)}}}


@pytest.mark.parametrize("text,expected", [
    ("€1,234.50", "1234.50"), ("1.234,50 EUR", "1234.50"), ("EUR 80", "80"), ("(200)", "-200"),
    ("-12.5", "-12.5"), ("1 200", "1200"), ("1,234,567", "1234567"), ("12,5", "12.5"), ("1.234", "1234"),
])
def test_parse_amount(sol, text, expected):
    assert sol.parse_amount(text) == Decimal(expected)


def test_parse_amount_rejects(sol):
    for bad in ("none", "1,234,5"):
        with pytest.raises(ValueError):
            sol.parse_amount(bad)


def test_to_weekly(sol):
    assert sol.to_weekly(Decimal("1300"), "month") == Decimal("300.00")
    assert sol.to_weekly(Decimal("100"), "fortnight") == Decimal("50.00")
    assert sol.to_weekly(Decimal("1000"), "year") == Decimal("19.23")


def test_pivot(sol):
    rows = [{"region": "UK", "month": "10", "tokens": 5}, {"region": "UK", "month": "11", "tokens": 7},
            {"region": "IE", "month": "11", "tokens": 3}, {"region": "UK", "month": "11", "tokens": 1}]
    p = sol.pivot(rows)
    assert p["table"] == {"IE": {"10": 0, "11": 3}, "UK": {"10": 5, "11": 8}}
    assert p["col_totals"] == {"10": 5, "11": 11} and p["grand_total"] == 16
