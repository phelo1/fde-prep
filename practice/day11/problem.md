# Day 11: agents, tool-call loops (week 5)

Same Messages-API shapes as day 10.

## 1. Execute a turn's tool calls in parallel, with a per-run cache
The model often asks for several tools in one turn. `ToolExecutor(funcs, max_workers=4)` where `funcs` maps tool name → callable taking the input dict. `executor.run_turn(content_blocks) -> list[tool_result]`:
- Run every `tool_use` block concurrently; return results in the **same order as the blocks**.
- Identical calls (same name and input, compared by canonical JSON) within the run are executed once, both in the same turn and across later turns: `executor.calls` counts real executions per tool.
- Only tools listed in `cacheable` (constructor arg) are cached; write tools always execute.
- Exceptions become `is_error` results.

## 2. Trim history to a token budget without breaking tool pairs
`trim_history(messages, budget, count=approx_tokens)` keeps the conversation under `budget` tokens (approximate tokens as `ceil(len(json.dumps(content)) / 4)` per message). Rules: always keep the first user message (the task); drop oldest messages after it first; never keep a `tool_result` whose `tool_use` was dropped, or a `tool_use` whose result was dropped (drop them together); insert a single user note `"[n earlier messages omitted]"` after the first message when anything was dropped, merging adjacent user messages if needed so roles still alternate. Raise `ValueError` if even the first + last exchange can't fit.

## Retro
- Parallel tool calls cut latency roughly to the slowest call; order of results must still match the blocks.
- Caching read tools within a run is free money; caching writes is a bug.
- An orphaned tool_result is a hard API error. Trim in *exchanges*, not messages. For long agent runs, summarising old turns beats dropping them.
