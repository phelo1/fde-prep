# Practice index

One folder per session: `problem.md` (the brief and a retro), `solution.py` (stdlib only), `test_solution.py`. Run everything with `python -m pytest practice` from the repo root.

| Day | Week focus | Problems |
|---|---|---|
| [01](day01) | Mixed warm-up | Agent trace latency report (p50/p95), retry with full-jitter backoff, gap-aware cleanest window |
| [02](day02) | Data wrangling | Sessionize events, GB settlement period → UTC across DST, latest version per id |
| [03](day03) | Data wrangling | Join messy CSV exports with a match report, resample to half-hours with a fill limit, top-k per group |
| [04](day04) | Data wrangling | Flatten/unflatten JSON, point-in-time (as-of) lookup with bisect, merge maintenance windows |
| [05](day05) | Data wrangling | Snapshot diff, messy money → Decimal → per week (Form 37A style), pivot with totals |
| [06](day06) | API clients | Cursor paginator with loop detection, token-bucket limiter with a fake clock, offset paging under inserts |
| [07](day07) | API clients | Retry-After + deadline aware client, circuit breaker |
| [08](day08) | API clients | TTL + LRU cache decorator, idempotency keys for write calls |
| [09](day09) | API clients | Typed response validation with error paths, bounded fan-out with partial results |
| [10](day10) | Agent tool loops | Tool registry → API tool specs + validated execution, agent loop with a scripted model and max-turns guard |
| [11](day11) | Agent tool loops | Parallel tool calls with a per-run read cache, trimming history without orphaning tool results |
| [12](day12) | Agents: structure + guardrails | Extract/validate JSON with a repair prompt, PII redaction then keyword routing with human fallback |
| [13](day13) | Eval scorers | recall@k / precision@k / MRR / nDCG, SQuAD-style EM and token F1 |
| [14](day14) | Eval scorers | Citation faithfulness checker (mini reviewer), paired bootstrap CI |
| [15](day15) | Eval scorers | Classifier report and seeded-defect catch rate, CI regression gate, interval score + split conformal margin |

Message shapes in days 10-12 follow the Anthropic Messages API (`tool_use` / `tool_result` blocks, `stop_reason`); the model is a scripted fake so tests run offline.
| [38](day38) | Prompt templates, eval stats | render with missing-var errors, confusion matrix, macro F1 |
| [39](day39) | Context windows, token budgets | newest-first message packing, sentence chunking, usage cost |
| [40](day40) | Tool-call hygiene | arg validation, dependency batching, latency summary |
| [41](day41) | Eval aggregation | bootstrap CI, paired wins, stratified mean |
| [42](day42) | Eval and agent hygiene | nDCG, circuit breaker, min-max normalize |
| [43](day43) | Run bookkeeping | tool-call dedupe, token bucket, longest success run |
| [45](day45) | Run hygiene | run-length groups, nested redaction, top-n latency |
| [46](day46) | Sliding windows and budgets | monotonic-deque max, key flattening, retry budget |
| [47](day47) | Orchestration basics | dependency ordering, SSE parsing, EMA |
| [50](day50) | Hygiene | order-preserving dedupe, clamping, unique errors |
| [51](day51) | Budgets and backoff | token totals by role, capped backoff, first breach |
| [52](day52) | Grouping and jitter | group by key, jitter bounds, longest gap |
| [53](day53) | Streams | moving median, partition, tokens/sec |
| [54](day54) | RAG and rates | overlapping chunks, count_by, windowed error rate |
| [55](day55) | Dedupe and splits | consecutive dedupe, p50/p90, largest-remainder split |
| [56](day56) | Merge and routing | zip-longest merge, rolling error rate, model tier pick |
| [57](day57) | Batching and alerts | size-bound batching, first duplicate, EWMA alert |
| [58](day58) | Windows and headers | distinct-in-window, sorted unique merge, Retry-After parse |
| [62](day62) | Counts and costs | group counts, last n, cost per 1k tokens |
| [63](day63) | Basics and status codes | first n, mean or zero, status tally |
| [64](day64) | Nested access | safe_get, consecutive pairs, slowest tool |
| [65](day65) | Counting and merging | status counts, last success, merge usage |
| [67](day67) | Counting and scanning | word count, first error index, sum tokens |
| [72](day72) | Grouping and diffing | group by length, first success, diff keys |
| [76](day76) | Gaps and sets | min gap, first slow, intersect sorted |
| [84](day84) | Timed mock | agent tool loop with retries, unknown tools, step cap |
