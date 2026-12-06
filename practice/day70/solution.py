def zip_dicts(keys, values):
    vals = list(values)
    return {k: (vals[i] if i < len(vals) else None) for i, k in enumerate(keys)}


def first_n_errors(events, n):
    out = []
    for e in events:
        if len(out) >= n:
            break
        if e.get("level") == "error":
            out.append(e)
    return out


def mode(xs):
    if not xs:
        return None
    counts = {}
    for x in xs:
        counts[x] = counts.get(x, 0) + 1
    best = max(counts.values())
    for x in counts:
        if counts[x] == best:
            return x
