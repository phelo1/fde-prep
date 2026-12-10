def last_n_ok(events, n):
    if n <= 0:
        return []
    return [e for e in events if e.get("status") == "ok"][-n:]


def rename_keys(d, mapping):
    return {mapping.get(k, k): v for k, v in d.items()}


def longest_increasing_run(xs):
    best = cur = 0
    prev = None
    for i, x in enumerate(xs):
        cur = cur + 1 if i and x > prev else 1
        prev = x
        best = max(best, cur)
    return best
