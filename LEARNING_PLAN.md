# Learning plan

Course names checked against the Anthropic Academy catalogue (anthropic.skilljar.com, linked from anthropic.com/learn) on 2026-11-28. All free.

## Anthropic Academy, in order

| # | Course | Why it matters for FDE | Target |
|---|---|---|---|
| 1 | Claude Platform 101 | API foundations: messages, models, tokens, the console | Week 1 |
| 2 | Building with the Claude API | The core build course: tool use, RAG, prompt evals, agents and workflows | Weeks 1-3 |
| 3 | Introduction to Model Context Protocol | Build MCP servers and clients in Python (tools, resources, prompts). The flagship's researcher is an MCP server | Week 3 |
| 4 | Model Context Protocol: Advanced Topics | Sampling, notifications, transports: production MCP | Week 4 |
| 5 | Claude Code 101 | Daily workflow with Claude Code | Week 2 |
| 6 | Claude Code in Action | Long, hands-off, verified Claude Code sessions | Week 4 |
| 7 | Introduction to subagents | Delegation and context management: the pattern both portfolio repos use | Week 5 |
| 8 | Introduction to agent skills | Reusable instructions, distributing them across teams (a customer-rollout skill) | Week 5 |
| 9 | Deploying Claude Enterprise with Confidence | The five rollout decisions (identity, access, governance, spend, visibility): the customer conversation an FDE leads | Week 6 |
| 10 | AI Fluency for Builders | Framing problem-to-shipped-solution; useful language for interviews | Week 6 |

Optional if a target customer is on a cloud: Claude with Amazon Bedrock, Claude on Google Cloud.

Each finished course gets one line in the log below plus one thing applied to a portfolio repo (e.g. after #3, the flagship researcher ships as an MCP server).

## Python, 45 min a day

| Weeks | Focus | Practice in `practice/` |
|---|---|---|
| 1-2 | Data wrangling with stdlib + pandas: dicts, sorting, groupby, datetimes and time zones, JSON/CSV | log parsing, time windows, joins |
| 3-4 | Calling APIs well: retries, backoff, rate limits, pagination, timeouts, typed results | flaky client, paginator, cache |
| 5-6 | Agents and evals: tool-call loops, structured output validation, scoring against gold labels | tool router, eval scorer, citation checker |
| 7-8 | Timed mock interviews: 45 min problem + 15 min explaining tradeoffs out loud | mixed, from past days, no notes |

## Log

| Date | Done |
|---|---|
| 2026-11-28 | Plan written; practice day 01 (3 problems) |
| 2026-11-28 | Practice days 02-15 drafted (data wrangling, API clients, agent tool loops, eval scorers; 64 tests green); interview pack: system design x3, STAR templates, 12 customer scenarios, requirement checklist |
| 2026-11-29 | Practice day 16 (conformal / coverage / adaptive alpha) |
| 2026-11-29 | Practice day 17 (London DST settlement periods, UTC conversion) |
| 2026-11-30 | Practice day 18 (retry/backoff, idempotent dedupe, redaction) |
| 2026-11-30 | Practice day 19 (token bucket, pagination, chunking) |
| 2026-11-30 | Practice day 20 (LRU, merge intervals, JSON path) |
| 2026-11-30 | Practice day 21 (group_by, top_k, flatten) |
| 2026-11-30 | Practice day 22 (dedupe, moving average, parse_kv) |
| 2026-11-30 | Practice day 23 (chunk, word_freq, backoff_delays) |
| 2026-11-30 | Practice day 24 (rolling_sum, invert, clamp) |
| 2026-11-30 | Practice day 25 (parse_ts, dedupe_latest, token_bucket) |
| 2026-12-01 | Practice day 26 (pass_rate, group_by, retry) |
| 2026-12-01 | Practice day 27 (coverage, interval_score, adapt) |
| 2026-12-01 | Practice day 29 (validate_rows, merge_configs, p95) |
| 2026-12-01 | Practice day 30 (tool_error_rate, first_failure, redact) |
| 2026-12-01 | Practice day 33 (parse_money, extract_json, weighted_mean) |
| 2026-12-02 | Practice day 34 (parse_log_line, percentile_by_tool, error_burst) |
| 2026-12-02 | Practice day 36 (sse_events, route_model, rolling_dedupe_ids) |
| 2026-12-02 | Practice day 37 (dispatch, pass_at_k, flaky_tasks) |
| 2026-12-02 | Practice day 38 (render, confusion, macro_f1) |
| 2026-12-02 | Practice day 39 (pack_messages, split_sentences, cost_usd) |
| 2026-12-02 | Practice day 40 (validate_args, parallel_batches, summarize_latency) |
| 2026-12-02 | Practice day 41 (bootstrap_ci, paired_wins, stratified_mean) |
| 2026-12-03 | Practice day 42 (ndcg_at_k, circuit_breaker, normalize_scores) |
| 2026-12-03 | Practice day 43 (dedupe_tool_calls, token_bucket, longest_success_run) |
| 2026-12-03 | Practice day 44 (chunk_by_tokens, merge_streams, success_rate_by_tool) |
| 2026-12-03 | Practice day 45 (group_runs, redact_keys, top_n_latency) |
| 2026-12-03 | Practice day 46 (sliding_window_max, flatten_keys, retry_budget) |
| 2026-12-03 | Practice day 47 (topo_order, parse_sse_data, exp_moving_avg) |
| 2026-12-03 | Practice day 48 (merge_intervals_count, parse_retry_header, fan_in) |
| 2026-12-03 | Practice day 49 (rank_by_cost, batch_retry_plan, window_hit_rate) |
| 2026-12-04 | Practice day 50 (dedupe_preserve, clip_scores, first_n_unique_errors) |
| 2026-12-04 | Practice day 51 (count_tokens_by_role, next_backoff, earliest_breach) |
| 2026-12-04 | Practice day 52 (group_by_key, jitter_bounds, longest_gap) |
| 2026-12-04 | Practice day 53 (moving_median, partition_by, tokens_per_second) |
| 2026-12-04 | Practice day 54 (chunk_text, count_by, error_rate_window) |
| 2026-12-04 | Practice day 55 (dedupe_consecutive, p50_p90, budget_split) |
| 2026-12-04 | Practice day 56 (zip_longest_merge, rolling_error_rate, pick_model) |
| 2026-12-04 | Practice day 57 (batch_by_size, first_duplicate, ewma_alert) |
| 2026-12-05 | Practice day 58 (count_distinct_window, merge_sorted_unique, retry_after_seconds) |
| 2026-12-05 | Practice day 59 (running_max, top_k_frequent, clamp_tokens) |
| 2026-12-05 | Practice day 60 (window_sums, merge_counts, first_over) |
| 2026-12-05 | Practice day 61 (dedupe_ids, p_over, backoff_total) |
| 2026-12-05 | Practice day 62 (group_counts, last_n, cost_per_1k) |
| 2026-12-05 | Practice day 63 (first_n, mean_or_zero, tally_status) |
| 2026-12-05 | Practice day 64 (safe_get, chunk_pairs, slowest_tool) |
| 2026-12-05 | Practice day 65 (count_status_codes, last_success_index, merge_usage) |
| 2026-12-06 | Practice day 66 (unique_sorted, retry_delays, error_ratio) |
| 2026-12-06 | Practice day 67 (count_words, first_error_index, sum_tokens) |
| 2026-12-06 | Practice day 69 (flatten_once, retry_until, median) |
| 2026-12-06 | Practice day 70 (zip_dicts, first_n_errors, mode) |
| 2026-12-06 | Practice day 71 (invert_counts, last_error, cumulative) |
| 2026-12-06 | Practice day 72 (group_by_len, first_success, diff_keys) |
| 2026-12-07 | Practice day 73 (rolling_mean, last_success, common_keys) |
| 2026-12-07 | Practice day 74 (running_total, first_failure, only_in_first) |
| 2026-12-07 | Practice day 75 (max_streak, last_failure, union_sorted) |
| 2026-12-07 | Practice day 76 (min_gap, first_slow, intersect_sorted) |
| 2026-12-07 | Practice day 77 (max_gap, last_slow, symmetric_diff_sorted) |
| 2026-12-07 | Practice day 78 (range_of, last_n_errors, subset_keys) |
| 2026-12-10 | Practice day 81 (first_n_ok, drop_keys_ordered, longest_run) |
| 2026-12-10 | Practice day 82 (last_n_ok, rename_keys, longest_increasing_run) |
| 2026-12-11 | Practice day 83 (ok_rate, merge_prefer_new, longest_decreasing_run) |
| 2026-12-11 | Practice day 84: 45-min timed mock (agent tool loop) |
| 2026-12-12 | Practice day 85: 30-min timed mock (rate-limited batch caller) |
| 2026-12-12 | Practice day 86 (exact_match_rate, first_regression, flaky_cases) |
| 2026-12-12 | Practice day 87 (pass_rate_by_tag, worst_tag, newly_failing) |
| 2026-12-13 | Practice day 88 (fixed_cases, score_delta, tag_counts) |
| 2026-12-13 | Practice day 89 (regressed_cases, pass_rate, tag_pass_rates) |
| 2026-12-13 | Practice day 90 (unchanged_cases, fail_rate, best_tag) |
| 2026-12-15 | Practice day 91 (worst_case, pass_count, tag_fail_counts) |
| 2026-12-16 | Practice day 92 (best_case, fail_count, tag_pass_counts) |
