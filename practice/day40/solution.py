def validate_args(schema, args):
    errs = []
    names = set()
    for key, typ in schema.items():
        opt = key.endswith("?")
        name = key.rstrip("?")
        names.add(name)
        if name not in args:
            if not opt:
                errs.append(f"missing: {name}")
            continue
        v = args[name]
        if typ is int and isinstance(v, bool) or not isinstance(v, typ):
            errs.append(f"wrong type: {name}")
    for k in args:
        if k not in names:
            errs.append(f"unexpected: {k}")
    return sorted(errs)


def parallel_batches(calls, max_parallel):
    deps = {i: set(d) for i, d in calls}
    done, out = set(), []
    while deps:
        ready = sorted(i for i, d in deps.items() if d <= done)
        if not ready:
            raise ValueError("cycle")
        batch = ready[:max_parallel]
        out.append(batch)
        done.update(batch)
        for i in batch:
            del deps[i]
    return out


def summarize_latency(samples):
    acc = {}
    for t, ms in samples:
        acc.setdefault(t, []).append(ms)
    return {t: (len(v), round(sum(v) / len(v), 1), max(v)) for t, v in acc.items()}
