import json

import pytest


@pytest.fixture
def reg(sol):
    r = sol.ToolRegistry()

    @r.tool("Look up an order", {"order_id": str, "verbose?": bool})
    def get_order(order_id, verbose=False):
        if order_id == "missing":
            raise KeyError("no such order")
        return {"id": order_id, "status": "shipped"}
    return r


def tu(i, name, inp):
    return {"type": "tool_use", "id": i, "name": name, "input": inp}


def test_specs(reg):
    assert reg.specs() == [{"name": "get_order", "description": "Look up an order", "input_schema": {
        "type": "object", "properties": {"order_id": {"type": "string"}, "verbose": {"type": "boolean"}},
        "required": ["order_id"]}}]


def test_execute_success_and_errors(reg):
    ok = reg.execute(tu("t1", "get_order", {"order_id": "A1"}))
    assert ok == {"type": "tool_result", "tool_use_id": "t1", "content": json.dumps({"id": "A1", "status": "shipped"})}
    bad = reg.execute(tu("t2", "get_order", {"order_id": 5, "foo": 1}))
    assert bad["is_error"] and "unknown argument 'foo'" in bad["content"] and "must be string" in bad["content"]
    assert reg.execute(tu("t3", "get_order", {}))["content"] == "invalid input: missing required argument 'order_id'"
    assert "KeyError" in reg.execute(tu("t4", "get_order", {"order_id": "missing"}))["content"]
    assert reg.execute(tu("t5", "refund", {}))["is_error"]


def scripted(*replies):
    seen = []

    def model(messages, tools):
        seen.append([m["role"] for m in messages])
        return replies[len(seen) - 1]
    return model, seen


def test_agent_loop_recovers_from_tool_error(sol, reg):
    model, seen = scripted(
        {"stop_reason": "tool_use", "content": [{"type": "text", "text": "Checking."}, tu("a", "get_order", {"id": "A1"})]},
        {"stop_reason": "tool_use", "content": [tu("b", "get_order", {"order_id": "A1"})]},
        {"stop_reason": "end_turn", "content": [{"type": "text", "text": "Your order shipped."}]},
    )
    out = sol.run_agent(model, reg, "Where is A1?")
    assert out["stopped"] == "end_turn" and out["turns"] == 3 and out["text"] == "Your order shipped."
    first_result = out["messages"][2]["content"][0]
    assert first_result["tool_use_id"] == "a" and first_result["is_error"]
    assert seen[-1] == ["user", "assistant", "user", "assistant", "user"]


def test_agent_loop_max_turns(sol, reg):
    looping = {"stop_reason": "tool_use", "content": [tu("x", "get_order", {"order_id": "A1"})]}
    out = sol.run_agent(lambda m, t: looping, reg, "loop", max_turns=3)
    assert out["stopped"] == "max_turns" and len(out["messages"]) == 7
