def window_sums(xs, k):
    if k <= 0 or k > len(xs):
        return []
    s = sum(xs[:k])
    out = [s]
    for i in range(k, len(xs)):
        s += xs[i] - xs[i - k]
        out.append(s)
    return out


def merge_counts(a, b):
    out = dict(a)
    for key, v in b.items():
        out[key] = out.get(key, 0) + v
    return out


def first_over(xs, limit):
    for i, x in enumerate(xs):
        if x > limit:
            return i
    return -1
