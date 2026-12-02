def test_parse(sol):
    r = sol.parse_log_line("2026-12-01T10:00:00Z ERROR tool=search latency=120ms timed out")
    assert r["level"] == "ERROR" and r["fields"]["tool"] == "search" and r["msg"] == "timed out"
    assert sol.parse_log_line("garbage") is None

def test_pct(sol):
    rows = [{"tool": "a", "latency_ms": x} for x in (10, 20, 30, 40)]
    assert sol.percentile_by_tool(rows, 50) == {"a": 20}
    assert sol.percentile_by_tool(rows, 95) == {"a": 40}

def test_burst(sol):
    assert sol.error_burst(["ERROR", "INFO", "ERROR", "ERROR"], 2)
    assert not sol.error_burst(["ERROR", "INFO", "ERROR"], 2)
