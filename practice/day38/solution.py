import re


def render(template, vars):
    names = re.findall(r"\{\{\s*(\w+)\s*\}\}", template)
    missing = sorted({n for n in names if n not in vars})
    if missing:
        raise KeyError(", ".join(missing))
    return re.sub(r"\{\{\s*(\w+)\s*\}\}", lambda m: str(vars[m.group(1)]), template)


def confusion(y_true, y_pred):
    c = {"tp": 0, "fp": 0, "fn": 0, "tn": 0}
    for t, p in zip(y_true, y_pred):
        if t and p: c["tp"] += 1
        elif p: c["fp"] += 1
        elif t: c["fn"] += 1
        else: c["tn"] += 1
    return c


def macro_f1(y_true, y_pred):
    labels = sorted(set(y_true))
    if not labels:
        return 0.0
    total = 0.0
    for l in labels:
        tp = sum(t == l and p == l for t, p in zip(y_true, y_pred))
        fp = sum(t != l and p == l for t, p in zip(y_true, y_pred))
        fn = sum(t == l and p != l for t, p in zip(y_true, y_pred))
        pr = tp / (tp + fp) if tp + fp else 0.0
        rc = tp / (tp + fn) if tp + fn else 0.0
        total += 2 * pr * rc / (pr + rc) if pr + rc else 0.0
    return total / len(labels)
