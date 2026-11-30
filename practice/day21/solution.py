from collections import Counter

def group_by(rows, key):
    out = {}
    for r in rows:
        out.setdefault(r[key], []).append(r)
    return out

def top_k(items, k):
    c = Counter(items)
    return [x for x, _ in sorted(c.items(), key=lambda t: (-t[1], t[0]))[:k]]

def flatten(d, sep="."):
    out = {}
    for k, v in d.items():
        if isinstance(v, dict) and v:
            for k2, v2 in flatten(v, sep).items():
                out[f"{k}{sep}{k2}"] = v2
        else:
            out[k] = v
    return out
