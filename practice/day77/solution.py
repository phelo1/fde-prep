def max_gap(xs):
    s = sorted(xs)
    if len(s) < 2:
        return None
    return max(b - a for a, b in zip(s, s[1:]))


def last_slow(events, ms):
    for e in reversed(events):
        if e.get("latency_ms", 0) > ms:
            return e
    return None


def symmetric_diff_sorted(a, b):
    return sorted(set(a) ^ set(b))
