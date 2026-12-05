def dedupe_ids(events):
    seen = set()
    out = []
    for e in events:
        if e["id"] not in seen:
            seen.add(e["id"])
            out.append(e)
    return out


def p_over(xs, limit):
    if not xs:
        return 0.0
    return sum(1 for x in xs if x > limit) / len(xs)


def backoff_total(n, base, cap):
    return sum(min(cap, base * 2 ** i) for i in range(max(n, 0)))
