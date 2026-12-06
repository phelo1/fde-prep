def unique_sorted(xs):
    return sorted(set(xs))


def retry_delays(n, base, cap):
    return [min(base * 2**i, cap) for i in range(n)]


def error_ratio(statuses):
    if not statuses:
        return 0.0
    return sum(1 for s in statuses if s >= 500) / len(statuses)
