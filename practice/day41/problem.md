# Day 41: eval aggregation

1. `bootstrap_ci(values, n=200, seed=0)`: percentile 95% CI of the mean using random.Random(seed); return (lo, hi) rounded to 3 dp. Empty list raises ValueError.
2. `paired_wins(a, b)`: a, b equal-length score lists. Return (wins, losses, ties) for a versus b; ValueError on length mismatch.
3. `stratified_mean(rows)`: rows (stratum, score). Return {stratum: mean} rounded to 3 dp, plus key "macro" = mean of stratum means.

Retro: what edge cases did you miss first time?
