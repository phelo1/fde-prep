import math


def dedupe_consecutive(items):
    out = []
    for it in items:
        if not out or out[-1] != it:
            out.append(it)
    return out


def p50_p90(values):
    if not values:
        raise ValueError("empty")
    s = sorted(values)
    n = len(s)
    med = s[n // 2] if n % 2 else (s[n // 2 - 1] + s[n // 2]) / 2
    return med, s[math.ceil(0.9 * n) - 1]


def budget_split(total, weights):
    w = sum(weights)
    if w <= 0:
        raise ValueError("zero weights")
    raw = [total * x / w for x in weights]
    out = [int(r) for r in raw]
    rem = total - sum(out)
    order = sorted(range(len(raw)), key=lambda i: (-(raw[i] - out[i]), i))
    for i in order[:rem]:
        out[i] += 1
    return out
