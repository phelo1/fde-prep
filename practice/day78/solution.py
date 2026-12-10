def range_of(xs):
    xs = list(xs)
    if not xs:
        return None
    return max(xs) - min(xs)


def last_n_errors(events, n):
    if n <= 0:
        return []
    errs = [e for e in events if e.get("status") == "error"]
    return errs[-n:]


def subset_keys(d, keys):
    return {k: d[k] for k in keys if k in d}
