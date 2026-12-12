# Day 86: eval scorers

1. `exact_match_rate(preds, golds)`: fraction equal after strip+lowercase; 0.0 if empty; raise ValueError on length mismatch.
2. `first_regression(old, new)`: old/new are lists of 0/1 per case; index of first case that passed before and fails now, else -1.
3. `flaky_cases(runs)`: runs is a list of lists of 0/1 (one per run); return sorted case indexes whose results differ between runs.

Retro: did you handle the length mismatch before dividing?
