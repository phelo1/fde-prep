# Day 92: eval summaries

1. `best_case(scores)`: scores is dict id -> float; return the id with the highest score (ties: alphabetical first), None if empty.
2. `fail_count(results)`: results is a list of bools; return the number of False.
3. `tag_pass_counts(cases)`: cases are dicts {"tag": str, "ok": bool}; return dict tag -> number of passes (only tags with at least one pass).

Retro: did you handle ties and the empty input explicitly?
