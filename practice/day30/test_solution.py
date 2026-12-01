EV = [{"tool": "a", "ok": True}, {"tool": "b", "ok": False}, {"tool": "a", "ok": False}, {"tool": "a", "ok": True}]

def test_rate(sol):
    assert sol.tool_error_rate(EV) == {"a": 0.333, "b": 1.0}

def test_first(sol):
    assert sol.first_failure(EV) == 1
    assert sol.first_failure([]) is None

def test_redact(sol):
    assert sol.redact("user=bob token=abc x=1", ["token"]) == "user=bob token=*** x=1"
