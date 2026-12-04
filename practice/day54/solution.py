def chunk_text(s, size, overlap):
    if size < 1 or overlap >= size:
        raise ValueError("bad size/overlap")
    out, step, i = [], size - overlap, 0
    while True:
        out.append(s[i:i + size])
        if i + size >= len(s):
            return out
        i += step


def count_by(items, key):
    d = {}
    for it in items:
        k = key(it)
        d[k] = d.get(k, 0) + 1
    return d


def error_rate_window(flags, k):
    w = flags[-k:] if k > 0 else []
    return sum(w) / len(w) if w else 0.0
