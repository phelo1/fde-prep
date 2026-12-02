# Day 40: tool-call hygiene

1. `validate_args(schema, args)`: schema maps name -> type (int/str/float/bool) with `?` suffix on the name for optional. Return list of error strings (missing, wrong type, unexpected), sorted. bool is not an int.
2. `parallel_batches(calls, max_parallel)`: calls are (id, depends_on_list). Return list of batches; each batch holds ids whose deps are done, at most max_parallel, ids sorted. Raise ValueError on a cycle.
3. `summarize_latency(samples)`: samples list of (tool, ms). Return {tool: (count, mean, max)} with mean rounded to 1 dp.

Retro: what edge cases did you miss first time?
