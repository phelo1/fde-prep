from collections import deque


def sliding_window_max(xs, k):
    if k <= 0 or k > len(xs):
        return []
    dq, out = deque(), []
    for i, x in enumerate(xs):
        while dq and xs[dq[-1]] <= x:
            dq.pop()
        dq.append(i)
        if dq[0] <= i - k:
            dq.popleft()
        if i >= k - 1:
            out.append(xs[dq[0]])
    return out


def flatten_keys(d, sep="."):
    out = {}

    def go(prefix, v):
        if isinstance(v, dict) and v:
            for k, val in v.items():
                go(f"{prefix}{sep}{k}" if prefix else str(k), val)
        else:
            out[prefix] = v

    go("", d)
    return out


def retry_budget(attempts, budget_s):
    used = n = 0
    for dur, ok in attempts:
        if used + dur > budget_s:
            break
        used += dur
        n += 1
        if ok:
            return n, True
    return n, False
