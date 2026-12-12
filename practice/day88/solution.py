def fixed_cases(old, new):
    return sorted(i for i, v in old.items() if not v and new.get(i) is True)


def score_delta(old, new):
    if not old or not new:
        return 0.0
    return sum(new) / len(new) - sum(old) / len(old)


def tag_counts(cases):
    c = {}
    for x in cases:
        c[x["tag"]] = c.get(x["tag"], 0) + 1
    return {t: c[t] for t in sorted(c)}
