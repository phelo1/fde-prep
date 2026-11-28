# Day 14: eval scorers (week 7 warm-up)

## 1. Citation faithfulness checker
An answer is text with `[n]` markers; `passages` maps `n` (int) to passage text. Split the answer into sentences (on `.`, `?`, `!` followed by whitespace; ignore the markers when splitting). For each sentence report issues:
- `no_citation`: sentence has no marker (sentences shorter than 4 words are exempt, e.g. "Not legal advice.").
- `dangling`: a marker whose number isn't in `passages`.
- `quote_not_found`: a `"double-quoted"` span (5+ chars) that doesn't appear verbatim (case-insensitive, whitespace-collapsed) in any passage the sentence cites.
- `number_not_found`: a number in the sentence (ignoring the marker digits) that doesn't appear in any cited passage.
Return `{"sentences": n, "faithful": k, "rate": k/n, "issues": [(sentence_index, type, detail)]}`. This is a mini version of the flagship reviewer.

## 2. Paired bootstrap for "is B really better than A?"
`paired_bootstrap(a_scores, b_scores, n_boot=2000, seed=0)`: per-item scores for the same items. Return `{"mean_diff": mean(b - a), "ci95": (lo, hi), "p_b_not_better": share of resamples where mean diff <= 0}` using `random.Random(seed)` and percentile intervals (2.5th and 97.5th). Raise `ValueError` if lengths differ or are empty.

## Retro
- Rule checks catch structure (missing, dangling, invented numbers) cheaply and explainably; they miss paraphrased claims. That's where an LLM judge is worth evaluating.
- With 60 questions, a 3-point difference is often noise: always show the interval before saying "B wins".
