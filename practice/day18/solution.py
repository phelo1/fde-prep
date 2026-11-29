import copy


def retry(fn, attempts, base_delay, sleep):
    last = None
    for i in range(attempts):
        try:
            return fn()
        except Exception as e:
            last = e
            if i < attempts - 1:
                sleep(base_delay * 2 ** i)
    raise last


def dedupe_events(events):
    seen, out = set(), []
    for e in events:
        if e["id"] not in seen:
            seen.add(e["id"])
            out.append(e)
    return out


def redact(d, keys):
    if isinstance(d, dict):
        return {k: "***" if k in keys else redact(v, keys) for k, v in d.items()}
    if isinstance(d, list):
        return [redact(v, keys) for v in d]
    return copy.deepcopy(d)
