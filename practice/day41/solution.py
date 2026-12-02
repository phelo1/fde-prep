import random


def bootstrap_ci(values, n=200, seed=0):
    if not values:
        raise ValueError("empty")
    rng = random.Random(seed)
    k = len(values)
    means = sorted(sum(rng.choice(values) for _ in range(k)) / k for _ in range(n))
    return (round(means[int(0.025 * n)], 3), round(means[int(0.975 * n) - 1], 3))


def paired_wins(a, b):
    if len(a) != len(b):
        raise ValueError("length")
    w = sum(x > y for x, y in zip(a, b))
    l = sum(x < y for x, y in zip(a, b))
    return (w, l, len(a) - w - l)


def stratified_mean(rows):
    g = {}
    for s, v in rows:
        g.setdefault(s, []).append(v)
    out = {s: round(sum(v) / len(v), 3) for s, v in g.items()}
    if out:
        out["macro"] = round(sum(out.values()) / len(out), 3)
    return out
