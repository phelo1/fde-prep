def group_by_len(words):
    out = {}
    for w in words:
        out.setdefault(len(w), []).append(w)
    return out


def first_success(events):
    for e in events:
        if e.get("status") == "ok":
            return e
    return None


def diff_keys(a, b):
    missing = object()
    return sorted(k for k in set(a) | set(b) if a.get(k, missing) != b.get(k, missing))
