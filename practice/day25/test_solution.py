def test_ts(sol):
    assert sol.parse_ts("2026-01-01T02:00:00+02:00").hour == 0

def test_dedupe(sol):
    rows = [{"id": 2, "ts": "2026-01-01T00:00:00Z"}, {"id": 1, "ts": "2026-01-01T00:00:00Z"},
            {"id": 1, "ts": "2026-01-01T01:00:00Z"}]
    assert sol.dedupe_latest(rows)[0]["ts"].startswith("2026-01-01T01")

def test_bucket(sol):
    assert sol.token_bucket([0, 0, 0, 2], 0.5, 2) == [True, True, False, True]
