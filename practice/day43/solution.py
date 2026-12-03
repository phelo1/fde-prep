def dedupe_tool_calls(calls):
    seen, out = set(), []
    for c in calls:
        if c not in seen:
            seen.add(c)
            out.append(c)
    return out


def token_bucket(times, rate, cap):
    tokens, last, out = float(cap), None, []
    for t in times:
        if last is not None:
            tokens = min(cap, tokens + (t - last) * rate)
        last = t
        if tokens >= 1:
            tokens -= 1
            out.append(True)
        else:
            out.append(False)
    return out


def longest_success_run(events):
    best = cur = 0
    for e in events:
        cur = cur + 1 if e else 0
        best = max(best, cur)
    return best
