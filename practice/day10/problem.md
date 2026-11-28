# Day 10: agents, tool-call loops (week 5)

Message shapes follow the Anthropic Messages API: the assistant returns `content` blocks (`{"type": "text", "text": ...}` and `{"type": "tool_use", "id", "name", "input"}`) and a `stop_reason` (`"tool_use"` or `"end_turn"`); tool results go back in a **user** message as `{"type": "tool_result", "tool_use_id", "content", "is_error"?}` blocks. No network here: the model is a scripted fake.

## 1. Tool registry
`ToolRegistry` with a `@registry.tool(description, params)` decorator, where `params` maps argument name to a Python type (name ending in `?` = optional). `registry.specs()` returns API-style tool definitions `{"name", "description", "input_schema": {"type": "object", "properties": {...}, "required": [...]}}` (map `str→string`, `int→integer`, `float→number`, `bool→boolean`). `registry.execute(tool_use_block)` validates the input (missing/unknown args, wrong types), runs the function, and returns a `tool_result` block. Any validation error or exception becomes `is_error: True` with a message the model can act on; unknown tool names too. Results that aren't strings are JSON-encoded.

## 2. The agent loop
`run_agent(model, registry, user_text, max_turns=8) -> {"text", "messages", "turns", "stopped"}`. `model(messages, tools)` returns `{"content": [...], "stop_reason": ...}`. Loop: append the assistant message; if `stop_reason == "tool_use"`, execute every `tool_use` block and append one user message with all results (same order); else finish with the concatenated text. If `max_turns` is reached, stop with `stopped = "max_turns"`. Normal finish is `stopped = "end_turn"`.

## Retro
- Errors go back to the model as tool results, not exceptions: the model can fix a bad argument; a crash can't.
- `max_turns` is the cheapest guard against a looping agent and a runaway bill.
- The real API call replaces `model` with `client.messages.create(model=..., tools=registry.specs(), messages=...)`; everything else stays.
