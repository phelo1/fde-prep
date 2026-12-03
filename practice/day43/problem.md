# Day 43: agent run bookkeeping

1. `dedupe_tool_calls(calls)`: calls are (name, args_json_str); drop exact repeats, keep first order.
2. `token_bucket(times, rate, cap)`: tokens refill `rate`/sec up to `cap`, start full; each request at times[i] costs 1; return list of allowed bools.
3. `longest_success_run(events)`: longest run of True in a list; 0 if empty.

Retro: note which edge case you missed first.
