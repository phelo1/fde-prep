def group_by_key(items, key):
    out = {}
    for it in items:
        out.setdefault(it.get(key), []).append(it)
    return out


def jitter_bounds(delay, frac=0.25):
    if not 0 <= frac <= 1:
        raise ValueError("frac must be in [0,1]")
    return (delay * (1 - frac), delay * (1 + frac))


def longest_gap(timestamps):
    ts = sorted(timestamps)
    return max((b - a for a, b in zip(ts, ts[1:])), default=0)
