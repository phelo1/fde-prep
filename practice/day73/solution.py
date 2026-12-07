def rolling_mean(xs, k):
    return [sum(xs[i:i + k]) / k for i in range(len(xs) - k + 1)] if k > 0 else []


def last_success(events):
    for e in reversed(events):
        if e.get("status") == "ok":
            return e
    return None


def common_keys(a, b):
    return sorted(k for k in a if k in b and a[k] == b[k])
