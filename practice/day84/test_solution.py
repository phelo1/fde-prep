def scripted(*outs):
    it = iter(outs)
    return lambda messages: next(it)


def test_happy_path(sol):
    m = scripted({"tool": "add", "args": {"a": 1, "b": 2}}, {"final": "3"})
    r = sol.run_agent(m, {"add": lambda a, b: a + b}, "sum")
    assert r["answer"] == "3" and r["steps"] == 2
    assert r["messages"][-1]["content"] == 3


def test_retry_then_success(sol):
    calls = []

    def flaky():
        calls.append(1)
        if len(calls) == 1:
            raise RuntimeError("boom")
        return "ok"

    m = scripted({"tool": "f"}, {"final": "done"})
    r = sol.run_agent(m, {"f": flaky}, "t")
    assert len(calls) == 2 and r["messages"][-1]["content"] == "ok"


def test_persistent_error_fed_back(sol):
    def bad():
        raise ValueError("nope")

    m = scripted({"tool": "bad"}, {"final": "gave up"})
    r = sol.run_agent(m, {"bad": bad}, "t")
    assert r["messages"][-1]["content"] == "ERROR: nope"


def test_unknown_tool_and_max_steps(sol):
    m = lambda messages: {"tool": "ghost"}
    r = sol.run_agent(m, {}, "t", max_steps=3)
    assert r["answer"] is None and r["steps"] == 3
    assert r["messages"][-1]["content"] == "ERROR: unknown tool"
