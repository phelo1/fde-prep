def regressed_cases(old, new):
    return sorted(i for i, v in old.items() if v and new.get(i) is False)


def pass_rate(results):
    return sum(1 for r in results if r) / len(results) if results else 0.0


def tag_pass_rates(cases):
    t = {}
    for c in cases:
        t.setdefault(c["tag"], []).append(c["ok"])
    return {k: pass_rate(t[k]) for k in sorted(t)}
