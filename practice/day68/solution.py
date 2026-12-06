def dedupe_by_key(items, key):
    seen, out = set(), []
    for it in items:
        k = it[key]
        if k not in seen:
            seen.add(k)
            out.append(it)
    return out


def paginate_all(fetch):
    out, cursor = [], None
    while True:
        items, cursor = fetch(cursor)
        out.extend(items)
        if cursor is None:
            return out


def p_success(results):
    return sum(1 for r in results if r) / len(results) if results else 0.0
