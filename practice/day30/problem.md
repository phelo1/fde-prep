# Day 30 (agent trace analysis, FDE style)
1. `tool_error_rate(events)`: events are dicts with `tool` and `ok`; return {tool: failures/calls} rounded to 3 dp.
2. `first_failure(events)`: index of first event with ok False, else None.
3. `redact(text, keys)`: replace values in `key=value` tokens for listed keys with `***`.
Retro: note what you looked up.
