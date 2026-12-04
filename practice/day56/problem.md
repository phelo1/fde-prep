# Day 56
1. `zip_longest_merge(a, b, fill=None)`: pair items of two lists by index, padding the shorter with `fill`.
2. `rolling_error_rate(flags, k)`: for a list of 0/1 error flags, return the error rate over the trailing window of up to k items at each position.
3. `pick_model(prompt_tokens, tiers)`: tiers is a list of (name, max_tokens) sorted ascending; return the first name whose max_tokens >= prompt_tokens; ValueError if none fits.

Retro: note which you needed >10 min for.
