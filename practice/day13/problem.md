# Day 13: eval scorers (week 6)

## 1. Retrieval metrics
Given `results: {query_id: [doc_ids ranked]}` and `gold: {query_id: set(doc_ids)}`, compute mean `recall@k`, `precision@k`, `MRR` (reciprocal rank of the first relevant doc, 0 if none) and `nDCG@k` with binary relevance (`DCG = sum(rel_i / log2(i + 1))` for 1-based rank i; ideal DCG from `min(k, |gold|)` relevant docs). Queries in gold but missing from results count as all-zero. Duplicate doc ids in a ranking count once (first occurrence). Return a dict of the four, rounded to 4 places, plus `n`.

## 2. Exact match and token F1
SQuAD-style answer scoring: normalise by lower-casing, removing punctuation and the articles `a/an/the`, and collapsing whitespace. `exact_match(pred, golds)` and `f1(pred, golds)` take the max over several gold answers. F1 is over token multisets. Both empty after normalisation → 1.0; one empty → 0.0. `score_set(preds, golds)` returns the means as percentages to one decimal.

## Retro
- Report recall@k at the k the product actually shows (the flagship uses @5 because 5 passages go to the drafter).
- Duplicates in a ranking silently inflate recall if you don't dedupe; that's a real bug I've seen.
- Token F1 rewards partial answers, so always show EM next to it.
