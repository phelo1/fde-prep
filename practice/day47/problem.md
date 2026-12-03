# Day 47

1. `topo_order(deps)`: deps is {task: [prerequisites]}; return a valid execution order (ties alphabetical), or raise ValueError on a cycle.
2. `parse_sse_data(lines)`: from SSE lines, join consecutive `data:` lines with "\n" per event; events separated by blank lines; return list of strings.
3. `exp_moving_avg(xs, alpha)`: EMA with first value seeded as xs[0]; return list.

Retro: note what you got wrong on first attempt.
