def rank_by_cost(calls):
    return [n for n, i, o in sorted(calls, key=lambda c: (-(c[1] * 3 + c[2] * 15), c[0]))]


def batch_retry_plan(statuses):
    return [i for i, s in enumerate(statuses) if s == 429 or 500 <= s <= 599]


def window_hit_rate(flags, k):
    return [sum(flags[i:i + k]) / k for i in range(len(flags) - k + 1)] if k > 0 else []
