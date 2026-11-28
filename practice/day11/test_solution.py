import time

import pytest


def tu(i, name, inp):
    return {"type": "tool_use", "id": i, "name": name, "input": inp}


def test_parallel_order_cache_and_writes(sol):
    def search(inp):
        time.sleep(0.05 if inp["q"] == "slow" else 0)
        return f"results for {inp['q']}"

    def refund(inp):
        return {"refunded": inp["amount"]}

    def boom(inp):
        raise RuntimeError("upstream 500")
    ex = sol.ToolExecutor({"search": search, "refund": refund, "boom": boom}, cacheable={"search"})
    t0 = time.perf_counter()
    res = ex.run_turn([tu("1", "search", {"q": "slow"}), {"type": "text", "text": "hi"},
                       tu("2", "search", {"q": "fast"}), tu("3", "search", {"q": "slow"}),
                       tu("4", "refund", {"amount": 5}), tu("5", "refund", {"amount": 5}), tu("6", "boom", {})])
    assert time.perf_counter() - t0 < 0.15
    assert [r["tool_use_id"] for r in res] == ["1", "2", "3", "4", "5", "6"]
    assert res[0]["content"] == res[2]["content"] == "results for slow"
    assert res[5]["is_error"] and "upstream 500" in res[5]["content"]
    ex.run_turn([tu("7", "search", {"q": "fast"})])
    assert ex.calls == {"search": 2, "refund": 2, "boom": 1}


def history():
    big = "x" * 400  # ~100 tokens
    return [
        {"role": "user", "content": "task"},
        {"role": "assistant", "content": [tu("a", "search", {"q": big})]},
        {"role": "user", "content": [{"type": "tool_result", "tool_use_id": "a", "content": big}]},
        {"role": "assistant", "content": [tu("b", "search", {"q": "y"})]},
        {"role": "user", "content": [{"type": "tool_result", "tool_use_id": "b", "content": "short"}]},
        {"role": "assistant", "content": [{"type": "text", "text": "done"}]},
    ]


def test_trim_keeps_pairs_and_task(sol):
    h = history()
    assert sol.trim_history(h, 10_000) == h
    out = sol.trim_history(h, 80)
    ids_used = {b["id"] for m in out if isinstance(m["content"], list) for b in m["content"] if b.get("type") == "tool_use"}
    ids_res = {b["tool_use_id"] for m in out if isinstance(m["content"], list) for b in m["content"] if b.get("type") == "tool_result"}
    assert ids_used == ids_res == {"b"}
    assert out[0]["role"] == "user" and out[0]["content"][0]["text"] == "task"
    assert "2 earlier messages omitted" in out[0]["content"][1]["text"]
    roles = [m["role"] for m in out]
    assert all(r1 != r2 for r1, r2 in zip(roles, roles[1:]))
    with pytest.raises(ValueError):
        sol.trim_history(h, 5)
