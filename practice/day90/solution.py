def unchanged_cases(old, new):
    return sorted(i for i, v in old.items() if i in new and new[i] == v)


def fail_rate(results):
    return sum(1 for r in results if not r) / len(results) if results else 0.0


def best_tag(cases):
    t = {}
    for c in cases:
        t.setdefault(c["tag"], []).append(c["ok"])
    if not t:
        return None
    return min(t, key=lambda k: (-sum(t[k]) / len(t[k]), k))
