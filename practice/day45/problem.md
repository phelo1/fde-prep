# Day 45

1. `group_runs(xs)`: group consecutive equal items into [item, count] pairs; [] gives [].
2. `redact_keys(d, keys)`: return a copy of nested dict d with values for any key in keys replaced by "***", recursing into dicts and lists.
3. `top_n_latency(calls, n)`: calls are (tool, ms); return the n slowest tools by their max ms as [(tool, max_ms)], slowest first, ties by tool name.

Retro: note what you got wrong on first attempt.
