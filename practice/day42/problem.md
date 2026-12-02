# Day 42: eval and agent hygiene

1. `ndcg_at_k(rels, k)`: nDCG with gain=rel/log2(i+2); 0.0 if ideal DCG is 0; round 3.
2. `circuit_breaker(events, threshold)`: events are True(success)/False(fail); return index at which the breaker opens after `threshold` consecutive failures, else None.
3. `normalize_scores(d)`: min-max scale dict values to 0-1 (round 3); all-equal -> all 0.0.

Retro: note which edge case you missed first.
