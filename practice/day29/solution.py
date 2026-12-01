import copy, math

def validate_rows(rows, required):
    good, bad = [], []
    for i, r in enumerate(rows):
        missing = [k for k in required if r.get(k) in (None, "")]
        if missing:
            bad.append((i, missing))
        else:
            good.append(r)
    return good, bad

def merge_configs(base, override):
    out = copy.deepcopy(base)
    for k, v in override.items():
        if isinstance(v, dict) and isinstance(out.get(k), dict):
            out[k] = merge_configs(out[k], v)
        else:
            out[k] = copy.deepcopy(v)
    return out

def p95(values):
    if not values:
        return None
    s = sorted(values)
    return s[math.ceil(0.95 * len(s)) - 1]
