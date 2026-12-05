def running_max(xs):
    out, m = [], None
    for x in xs:
        m = x if m is None or x > m else m
        out.append(m)
    return out


def top_k_frequent(xs, k):
    counts, first = {}, {}
    for i, x in enumerate(xs):
        counts[x] = counts.get(x, 0) + 1
        first.setdefault(x, i)
    return sorted(counts, key=lambda x: (-counts[x], first[x]))[:max(k, 0)]


def clamp_tokens(requested, limit, reserve):
    return max(0, min(requested, limit - reserve))
