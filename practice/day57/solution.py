def batch_by_size(items, max_items, max_chars):
    out, cur, size = [], [], 0
    for s in items:
        if cur and (len(cur) >= max_items or size + len(s) > max_chars):
            out.append(cur)
            cur, size = [], 0
        cur.append(s)
        size += len(s)
    if cur:
        out.append(cur)
    return out


def first_duplicate(xs):
    seen = set()
    for x in xs:
        if x in seen:
            return x
        seen.add(x)
    return None


def ewma_alert(values, alpha, threshold):
    avg = None
    for i, v in enumerate(values):
        avg = v if avg is None else alpha * v + (1 - alpha) * avg
        if avg > threshold:
            return i
    return -1
