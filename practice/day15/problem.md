# Day 15: eval scorers (week 7 warm-up)

## 1. Classifier report and catch rate
`classification_report(y_true, y_pred)` returns per-label precision, recall, F1 and support, plus `accuracy` and `macro_f1` (labels from the union of both lists, sorted; a metric with a zero denominator is 0.0). `catch_rate(seeded)` takes reviewer results on seeded defects, `[{"defect_type", "flagged": bool}]`, and returns per-type and overall catch rate. Clean drafts are rows with `defect_type None`: report their flag rate as `false_positive_rate`, not as a catch.

## 2. Regression gate for CI
`gate(current, baseline, rules)`: `rules = {metric: {"direction": "higher"|"lower", "tolerance": float}}`. A metric regresses if it is worse than baseline by more than `tolerance` (absolute). Missing metric in `current` is a failure. Return `(passed: bool, lines: list[str])` with one human-readable line per metric, e.g. `"mae: 21.5 -> 23.0 (worse by 1.5, tolerance 1.0) FAIL"`.

## 3. Interval coverage and split conformal
`interval_metrics(y, lo, hi, alpha=0.2)` returns coverage, mean width and the interval (Winkler) score: `width + (2/alpha)*(lo - y) if y < lo`, `+ (2/alpha)*(y - hi) if y > hi`, averaged. `conformal_margin(y_cal, lo_cal, hi_cal, alpha=0.2)` computes the CQR margin `q`: the `ceil((n+1)(1-alpha))`-th smallest of `max(lo - y, y - hi)`; widen future bands to `[lo - q, hi + q]`. (This is ADR-0004 in gb-carbon-forecast, where it lifted 80%-band coverage from 51% to 75%.)

## Retro
- Report recall on the dangerous class (missed red flags), not just accuracy.
- A gate turns "the eval says we're fine" into something CI enforces; keep tolerances explicit and reviewed.
- Coverage alone rewards infinitely wide bands; the interval score is the honest single number.
