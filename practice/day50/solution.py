def dedupe_preserve(items, key=None):
    seen, out = set(), []
    for x in items:
        k = key(x) if key else x
        if k not in seen:
            seen.add(k)
            out.append(x)
    return out


def clip_scores(scores, lo, hi):
    if lo > hi:
        raise ValueError("lo > hi")
    return [min(max(s, lo), hi) for s in scores]


def first_n_unique_errors(logs, n):
    return dedupe_preserve([m for lvl, m in logs if lvl == "ERROR"])[:max(n, 0)]
