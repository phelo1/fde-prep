def min_gap(xs):
    s = sorted(xs)
    if len(s) < 2:
        return None
    return min(b - a for a, b in zip(s, s[1:]))


def first_slow(events, ms):
    for e in events:
        if e.get("latency_ms", 0) > ms:
            return e
    return None


def intersect_sorted(a, b):
    return sorted(set(a) & set(b))
