def safe_get(d, path, default=None):
    cur = d
    for k in path:
        if not isinstance(cur, dict) or k not in cur:
            return default
        cur = cur[k]
    return cur


def chunk_pairs(xs):
    return [(xs[i], xs[i + 1]) for i in range(len(xs) - 1)]


def slowest_tool(calls):
    tot = {}
    for t, ms in calls:
        s = tot.setdefault(t, [0, 0])
        s[0] += ms
        s[1] += 1
    best, bm = None, None
    for t, (s, n) in tot.items():
        m = s / n
        if bm is None or m > bm:
            best, bm = t, m
    return best
