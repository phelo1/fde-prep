def invert_counts(d):
    out = {}
    for k, v in d.items():
        out.setdefault(v, []).append(k)
    return {v: sorted(ks) for v, ks in out.items()}


def last_error(events):
    for e in reversed(list(events)):
        if e.get("level") == "error":
            return e
    return None


def cumulative(xs):
    out, t = [], 0
    for x in xs:
        t += x
        out.append(t)
    return out
