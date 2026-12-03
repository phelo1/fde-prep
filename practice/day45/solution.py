def group_runs(xs):
    out = []
    for x in xs:
        if out and out[-1][0] == x:
            out[-1][1] += 1
        else:
            out.append([x, 1])
    return out


def redact_keys(d, keys):
    def walk(v):
        if isinstance(v, dict):
            return {k: "***" if k in keys else walk(x) for k, x in v.items()}
        if isinstance(v, list):
            return [walk(x) for x in v]
        return v
    return walk(d)


def top_n_latency(calls, n):
    mx = {}
    for t, ms in calls:
        mx[t] = max(ms, mx.get(t, ms))
    return sorted(mx.items(), key=lambda kv: (-kv[1], kv[0]))[:n]
