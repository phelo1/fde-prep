def first_n_ok(events, n):
    if n <= 0:
        return []
    return [e for e in events if e.get("status") == "ok"][:n]


def drop_keys_ordered(d, keys):
    drop = set(keys)
    return {k: v for k, v in d.items() if k not in drop}


def longest_run(xs):
    best = cur = 0
    prev = object()
    for x in xs:
        cur = cur + 1 if x == prev else 1
        prev = x
        best = max(best, cur)
    return best
