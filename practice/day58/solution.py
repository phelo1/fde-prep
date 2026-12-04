def count_distinct_window(xs, k):
    if k <= 0 or k > len(xs):
        return []
    return [len(set(xs[i:i + k])) for i in range(len(xs) - k + 1)]


def merge_sorted_unique(a, b):
    out, i, j = [], 0, 0
    while i < len(a) or j < len(b):
        if j >= len(b) or (i < len(a) and a[i] <= b[j]):
            v = a[i]; i += 1
        else:
            v = b[j]; j += 1
        if not out or out[-1] != v:
            out.append(v)
    return out


def retry_after_seconds(headers, default):
    for key, val in headers.items():
        if key.lower() == "retry-after":
            try:
                return max(0.0, float(val))
            except (TypeError, ValueError):
                return default
    return default
