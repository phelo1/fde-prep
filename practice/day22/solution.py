def dedupe(items, key):
    seen, out = set(), []
    for it in items:
        k = key(it)
        if k not in seen:
            seen.add(k)
            out.append(it)
    return out

def moving_avg(xs, n):
    out = []
    for i in range(len(xs)):
        w = xs[max(0, i - n + 1): i + 1]
        out.append(sum(w) / len(w))
    return out

def parse_kv(s):
    d = {}
    for part in s.split(";"):
        if not part:
            continue
        k, _, v = part.partition("=")
        d[k] = v
    return d
