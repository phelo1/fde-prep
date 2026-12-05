def group_counts(rows, key):
    out = {}
    for r in rows:
        if key in r:
            out[r[key]] = out.get(r[key], 0) + 1
    return out


def last_n(xs, n):
    return list(xs[-n:]) if n > 0 else []


def cost_per_1k(total_cost, tokens):
    return total_cost / tokens * 1000 if tokens else 0.0
