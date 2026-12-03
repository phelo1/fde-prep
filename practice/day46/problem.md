# Day 46

1. `sliding_window_max(xs, k)`: max of every window of k consecutive items (monotonic deque, O(n)); k > len gives [].
2. `flatten_keys(d, sep=".")`: flatten nested dict to {"a.b": 1}; lists are left as values.
3. `retry_budget(attempts, budget_s)`: attempts are (duration_s, ok); run in order, stop at first ok or when the next attempt would exceed budget_s; return (number_run, succeeded).

Retro: note what you got wrong on first attempt.
