def ok_rate(events):
    if not events:
        return 0.0
    return sum(1 for e in events if e.get("status") == "ok") / len(events)


def merge_prefer_new(old, new):
    out = dict(old)
    for k, v in new.items():
        if v is not None or k not in out:
            out[k] = v
    return out


def longest_decreasing_run(xs):
    best = cur = 0
    for i, x in enumerate(xs):
        cur = cur + 1 if i and x < xs[i - 1] else 1
        best = max(best, cur)
    return best
