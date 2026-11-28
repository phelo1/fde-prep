"""Day 15 solutions. Stdlib only."""
from __future__ import annotations

import math
from collections import Counter, defaultdict


# 1. Classifier report and catch rate ----------------------------------------------------------
def _div(a, b):
    return a / b if b else 0.0


def classification_report(y_true, y_pred) -> dict:
    labels = sorted(set(y_true) | set(y_pred))
    pairs = Counter(zip(y_true, y_pred))
    report = {}
    for lab in labels:
        tp = pairs[(lab, lab)]
        fp = sum(c for (t, p), c in pairs.items() if p == lab and t != lab)
        fn = sum(c for (t, p), c in pairs.items() if t == lab and p != lab)
        prec, rec = _div(tp, tp + fp), _div(tp, tp + fn)
        report[lab] = {"precision": prec, "recall": rec, "f1": _div(2 * prec * rec, prec + rec),
                       "support": tp + fn}
    accuracy = _div(sum(pairs[(l, l)] for l in labels), len(y_true))
    macro = _div(sum(r["f1"] for r in report.values()), len(labels))
    return {"labels": report, "accuracy": accuracy, "macro_f1": macro}


def catch_rate(rows) -> dict:
    by_type = defaultdict(lambda: [0, 0])
    clean = [0, 0]
    for r in rows:
        bucket = clean if r["defect_type"] is None else by_type[r["defect_type"]]
        bucket[0] += bool(r["flagged"])
        bucket[1] += 1
    caught = sum(v[0] for v in by_type.values())
    total = sum(v[1] for v in by_type.values())
    return {"by_type": {t: _div(c, n) for t, (c, n) in sorted(by_type.items())},
            "overall": _div(caught, total), "seeded": total,
            "false_positive_rate": _div(clean[0], clean[1]), "clean": clean[1]}


# 2. Regression gate ---------------------------------------------------------------------------
def gate(current: dict, baseline: dict, rules: dict):
    ok, lines = True, []
    for metric, rule in rules.items():
        if metric not in current:
            ok = False
            lines.append(f"{metric}: missing from current run FAIL")
            continue
        cur, base, tol = current[metric], baseline[metric], rule["tolerance"]
        worse = (base - cur) if rule["direction"] == "higher" else (cur - base)
        failed = worse > tol
        ok &= not failed
        verdict = "FAIL" if failed else "ok"
        change = f"worse by {round(worse, 4)}" if worse > 0 else f"better by {round(-worse, 4)}" if worse < 0 else "unchanged"
        lines.append(f"{metric}: {base} -> {cur} ({change}, tolerance {tol}) {verdict}")
    return ok, lines


# 3. Intervals ---------------------------------------------------------------------------------
def interval_metrics(y, lo, hi, alpha: float = 0.2) -> dict:
    n = len(y)
    covered = sum(l <= v <= h for v, l, h in zip(y, lo, hi))
    scores = []
    for v, l, h in zip(y, lo, hi):
        s = h - l
        if v < l:
            s += 2 / alpha * (l - v)
        elif v > h:
            s += 2 / alpha * (v - h)
        scores.append(s)
    return {"coverage": covered / n, "mean_width": sum(h - l for l, h in zip(lo, hi)) / n,
            "interval_score": sum(scores) / n}


def conformal_margin(y_cal, lo_cal, hi_cal, alpha: float = 0.2) -> float:
    e = sorted(max(l - v, v - h) for v, l, h in zip(y_cal, lo_cal, hi_cal))
    n = len(e)
    k = math.ceil((n + 1) * (1 - alpha))
    return math.inf if k > n else e[k - 1]
