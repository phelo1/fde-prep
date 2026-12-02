def test_sse(sol):
    lines = [": hi", "event: tick", "data: a", "data: b", "", "data: x", ""]
    assert sol.sse_events(lines) == [
        {"event": "tick", "data": "a\nb"},
        {"event": "message", "data": "x"},
    ]
    assert sol.sse_events(["data: tail"]) == [{"event": "message", "data": "tail"}]


def test_route(sol):
    r = [("code", "big"), ("hi", "small")]
    assert sol.route_model("Write CODE", r, "mid") == "big"
    assert sol.route_model("zzz", r, "mid") == "mid"


def test_dedupe(sol):
    assert sol.rolling_dedupe_ids([1, 1, 2, 1, 3, 1], 2) == [1, 2, 3]
    assert sol.rolling_dedupe_ids([], 3) == []
