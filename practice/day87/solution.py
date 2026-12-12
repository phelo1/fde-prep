def pass_rate_by_tag(cases):
    tot, ok = {}, {}
    for c in cases:
        t = c["tag"]
        tot[t] = tot.get(t, 0) + 1
        ok[t] = ok.get(t, 0) + (1 if c["ok"] else 0)
    return {t: ok[t] / tot[t] for t in sorted(tot)}


def worst_tag(rates):
    if not rates:
        return None
    return min(sorted(rates), key=lambda t: rates[t])


def newly_failing(old, new):
    return sorted(i for i, v in old.items() if v and i in new and not new[i])
