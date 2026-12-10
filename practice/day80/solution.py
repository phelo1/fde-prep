def last_n_ok(events, n):
    if n <= 0:
        return []
    return [e for e in events if e.get("status") == "ok"][-n:]


def pick_keys_ordered(d, keys):
    return {k: d[k] for k in keys if k in d}


def count_runs(xs):
    runs, prev, first = 0, None, True
    for x in xs:
        if first or x != prev:
            runs += 1
        prev, first = x, False
    return runs
