# Day 39 (context windows and token budgets)
1. `pack_messages(msgs, budget)`: msgs is a list of (text, tokens); keep the newest messages that fit in budget, return them in original order.
2. `split_sentences(text, max_chars)`: split on ". " into chunks no longer than max_chars, never breaking a sentence (a single longer sentence is its own chunk).
3. `cost_usd(usage, prices)`: usage list of {"model","in","out"} tokens; prices {model: (in_per_M, out_per_M)}; return total rounded to 6 dp; raise KeyError on unknown model.
Retro: note what you looked up.
