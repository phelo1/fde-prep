def min_of(xs):
    xs = list(xs)
    return min(xs) if xs else None


def first_n_errors(events, n):
    if n <= 0:
        return []
    return [e for e in events if e.get("status") == "error"][:n]


def omit_keys(d, keys):
    ks = set(keys)
    return {k: v for k, v in d.items() if k not in ks}
