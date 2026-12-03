# Day 44

1. `chunk_by_tokens(words, max_tokens)`: split a word list into consecutive chunks, each with at most max_tokens words; empty input gives [].
2. `merge_streams(a, b)`: merge two lists of (timestamp, event) sorted by timestamp into one sorted list; ties keep a first.
3. `success_rate_by_tool(calls)`: calls are (tool, ok) pairs; return {tool: ok_fraction} rounded to 2 dp.

Retro: note what you got wrong on first attempt.
