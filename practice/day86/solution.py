def exact_match_rate(preds, golds):
    if len(preds) != len(golds):
        raise ValueError("length mismatch")
    if not preds:
        return 0.0
    n = sum(p.strip().lower() == g.strip().lower() for p, g in zip(preds, golds))
    return n / len(preds)


def first_regression(old, new):
    for i, (o, n) in enumerate(zip(old, new)):
        if o == 1 and n == 0:
            return i
    return -1


def flaky_cases(runs):
    if not runs:
        return []
    return sorted(i for i, col in enumerate(zip(*runs)) if len(set(col)) > 1)
