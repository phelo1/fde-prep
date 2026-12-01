def total_cost(calls, prices):
    t = 0.0
    for c in calls:
        pi, po = prices[c["model"]]
        t += c["in_tok"] * pi / 1e6 + c["out_tok"] * po / 1e6
    return round(t, 4)


def budget_exceeded_at(costs, budget):
    s = 0.0
    for i, c in enumerate(costs):
        s += c
        if s > budget:
            return i
    return None


def truncate_to_tokens(msgs, limit):
    kept, used = [], 0
    for m in reversed(msgs):
        if used + m[1] > limit:
            break
        kept.append(m)
        used += m[1]
    return kept[::-1]
