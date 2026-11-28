"""Day 10 solutions. Stdlib only."""
from __future__ import annotations

import json

_JSON_TYPES = {str: "string", int: "integer", float: "number", bool: "boolean"}


def _type_ok(v, t) -> bool:
    if t is float:
        return isinstance(v, (int, float)) and not isinstance(v, bool)
    if t is int:
        return isinstance(v, int) and not isinstance(v, bool)
    return isinstance(v, t)


# 1. Registry ----------------------------------------------------------------------------------
class ToolRegistry:
    def __init__(self):
        self._tools: dict[str, tuple] = {}

    def tool(self, description: str, params: dict):
        def deco(fn):
            self._tools[fn.__name__] = (fn, description, params)
            return fn
        return deco

    def specs(self) -> list[dict]:
        out = []
        for name, (_, desc, params) in self._tools.items():
            props = {p.rstrip("?"): {"type": _JSON_TYPES[t]} for p, t in params.items()}
            required = [p for p in params if not p.endswith("?")]
            out.append({"name": name, "description": desc,
                        "input_schema": {"type": "object", "properties": props, "required": required}})
        return out

    def _errors(self, params: dict, args: dict) -> list[str]:
        known = {p.rstrip("?"): (t, p.endswith("?")) for p, t in params.items()}
        errs = [f"unknown argument '{a}'" for a in args if a not in known]
        for a, (t, optional) in known.items():
            if a not in args:
                if not optional:
                    errs.append(f"missing required argument '{a}'")
            elif not _type_ok(args[a], t):
                errs.append(f"argument '{a}' must be {_JSON_TYPES[t]}, got {type(args[a]).__name__}")
        return errs

    def execute(self, block: dict) -> dict:
        result = {"type": "tool_result", "tool_use_id": block["id"]}
        if block["name"] not in self._tools:
            return {**result, "content": f"unknown tool '{block['name']}'. Available: {sorted(self._tools)}",
                    "is_error": True}
        fn, _, params = self._tools[block["name"]]
        args = block.get("input") or {}
        errs = self._errors(params, args)
        if errs:
            return {**result, "content": "invalid input: " + "; ".join(errs), "is_error": True}
        try:
            value = fn(**args)
        except Exception as e:  # the model sees the failure and can adapt
            return {**result, "content": f"{type(e).__name__}: {e}", "is_error": True}
        return {**result, "content": value if isinstance(value, str) else json.dumps(value)}


# 2. Loop --------------------------------------------------------------------------------------
def run_agent(model, registry: ToolRegistry, user_text: str, max_turns: int = 8) -> dict:
    messages = [{"role": "user", "content": user_text}]
    for turn in range(1, max_turns + 1):
        reply = model(messages, registry.specs())
        messages.append({"role": "assistant", "content": reply["content"]})
        if reply.get("stop_reason") != "tool_use":
            text = "".join(b["text"] for b in reply["content"] if b["type"] == "text")
            return {"text": text, "messages": messages, "turns": turn, "stopped": "end_turn"}
        results = [registry.execute(b) for b in reply["content"] if b["type"] == "tool_use"]
        messages.append({"role": "user", "content": results})
    return {"text": "", "messages": messages, "turns": max_turns, "stopped": "max_turns"}
