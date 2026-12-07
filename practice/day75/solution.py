def max_streak(xs, target):
    best = cur = 0
    for x in xs:
        cur = cur + 1 if x == target else 0
        best = max(best, cur)
    return best


def last_failure(events):
    for e in reversed(events):
        if e.get("status") != "ok":
            return e
    return None


def union_sorted(a, b):
    return sorted(set(a) | set(b))
