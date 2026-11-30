def pass_rate(results):
    return sum(1 for r in results if r["ok"]) / len(results) if results else 0.0

def group_by(rows, key):
    out = {}
    for r in rows:
        out.setdefault(r[key], []).append(r)
    return out

def retry(fn, n):
    last = None
    for _ in range(n):
        try:
            return fn()
        except Exception as e:
            last = e
    raise last
