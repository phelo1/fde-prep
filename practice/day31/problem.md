# Day 31 (cost and token accounting)
1. `total_cost(calls, prices)`: calls are dicts with `model`, `in_tok`, `out_tok`; prices maps model to (in, out) USD per million tokens; return total rounded to 4 dp. Unknown model raises KeyError.
2. `budget_exceeded_at(costs, budget)`: index where cumulative cost first exceeds budget, else None.
3. `truncate_to_tokens(msgs, limit)`: msgs are (text, tokens); keep newest messages whose total tokens <= limit, preserving order.
Retro: note what you looked up.
