# Day 36 (streams and routing)
1. `sse_events(lines)`: parse Server-Sent-Events lines into a list of dicts {"event","data"}; events end at a blank line; multiple `data:` lines join with "\n"; default event "message"; ignore `:` comments.
2. `route_model(prompt, rules, default)`: rules is a list of (keyword, model); return the model of the first rule whose keyword appears (case-insensitive) in prompt, else default.
3. `rolling_dedupe_ids(ids, window)`: yield-free: return ids list with any id dropped if it already appeared in the previous `window` items kept or dropped (by position).
Retro: note what you looked up.
