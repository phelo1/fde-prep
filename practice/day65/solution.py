def count_status_codes(codes):
    out = {}
    for c in codes:
        out[c] = out.get(c, 0) + 1
    return dict(sorted(out.items()))


def last_success_index(results):
    for i in range(len(results) - 1, -1, -1):
        if results[i]:
            return i
    return -1


def merge_usage(a, b):
    out = dict(a)
    for k, v in b.items():
        out[k] = out.get(k, 0) + v
    return out
