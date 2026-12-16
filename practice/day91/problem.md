# Day 91: eval triage

1. `worst_case(scores)`: scores is dict id -> float; return the id with the lowest score (ties: alphabetical first), None if empty.
2. `pass_count(results)`: results is a list of bools; return the number of True.
3. `tag_fail_counts(cases)`: cases are dicts {"tag": str, "ok": bool}; return dict tag -> number of failures (only tags with at least one failure).

Retro: did you handle ties and the empty input explicitly?
