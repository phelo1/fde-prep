def running_total(xs):
    out, t = [], 0
    for x in xs:
        t += x
        out.append(t)
    return out


def first_failure(events):
    for e in events:
        if e.get("status") != "ok":
            return e
    return None


def only_in_first(a, b):
    return sorted(k for k in a if k not in b)
