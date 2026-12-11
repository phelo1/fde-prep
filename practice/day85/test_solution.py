def test_run_batches(sol):
    r, w = sol.run_batches([1, 2, 3, 4, 5], lambda x: x * 2, 2, 10, lambda: 0)
    assert r == [2, 4, 6, 8, 10]
    assert w == [10, 10]
    assert sol.run_batches([], lambda x: x, 2, 10, lambda: 0) == ([], [])


def test_retry_failed(sol):
    calls = {"n": 0}

    def call(x):
        calls["n"] += 1
        return ("ok", x) if calls["n"] > 1 else ("err", x)

    res = sol.retry_failed([("ok", 1), ("err", 2), ("err", 3)], call, 3)
    assert res == [("ok", 1), ("ok", 2), ("ok", 3)]


def test_summarize(sol):
    assert sol.summarize([]) == {"ok": 0, "err": 0, "ok_rate": 0.0}
    assert sol.summarize([("ok", 1), ("err", 2)])["ok_rate"] == 0.5
