# Day 34 (log analysis for customer debugging)
1. `parse_log_line(line)`: parse "2026-12-01T10:00:00Z ERROR tool=search latency=120ms msg" into dict(ts, level, fields dict, msg); malformed returns None.
2. `percentile_by_tool(rows, q)`: rows are dicts with tool and latency_ms; return {tool: nearest-rank percentile q}.
3. `error_burst(levels, n)`: True if n consecutive "ERROR" appear in the list of levels.
Retro: note what you looked up.
