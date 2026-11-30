def rolling_sum(xs, k):
    return [sum(xs[i:i+k]) for i in range(len(xs)-k+1)] if k > 0 else []

def invert(d):
    out = {}
    for key, v in d.items():
        out.setdefault(v, []).append(key)
    return {v: sorted(ks) for v, ks in out.items()}

def clamp(x, lo, hi):
    return max(lo, min(hi, x))
