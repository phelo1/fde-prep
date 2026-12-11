# Day 85: timed mock (30 min): rate-limited batch caller

1. `run_batches(items, call, max_per_window, window_s, now)`: process items in order; never more than `max_per_window` calls per window; `now()` is a clock callable; return results in order and the waits list (seconds the caller would sleep, not actually sleeping).
2. `retry_failed(results, call, max_tries)`: results are ("ok", v) / ("err", item); retry only the errs up to max_tries total, return merged results in original order.
3. `summarize(results)`: dict with ok count, err count, ok_rate.

Retro: what edge case did you miss first (empty input, window boundary)?
