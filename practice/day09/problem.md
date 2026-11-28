# Day 09: calling APIs well (week 4)

## 1. Validate a response against a tiny schema
Schemas are plain Python: a type (`int`, `str`, `float`, `bool`), a dict of `field -> schema` (a field name ending in `?` is optional), or a one-element list `[schema]` for "list of". Write `validate(value, schema) -> list[str]` returning every error with a JSON-path-like location, e.g. `"$.items[2].price: expected float, got str"` and `"$.id: missing"`. `bool` is not an `int` here, and an `int` is accepted where `float` is expected. Unknown fields are allowed.

## 2. Bounded fan-out with partial results
`fan_out(fn, inputs, max_workers=4, timeout=None)` runs `fn` over inputs with a thread pool and returns a list in **input order** of `{"ok": True, "value": ...}` or `{"ok": False, "error": "ExcType: msg"}`. One failure must not lose the other results. Never run more than `max_workers` at once.

## Retro
- Validation errors with paths are what let an agent repair its own tool call: return all of them, not the first.
- In production I'd reach for Pydantic or JSON Schema; this is the interview-sized version.
- Partial results beat all-or-nothing for agents: the model can reason about what failed.
- `ThreadPoolExecutor` cannot kill a running thread: on timeout I report the slot as failed, but leaving the `with` block still waits for it. For hard timeouts on I/O, set the timeout on the socket/HTTP call itself.
