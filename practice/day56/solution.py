def zip_longest_merge(a, b, fill=None):
    n = max(len(a), len(b))
    return [(a[i] if i < len(a) else fill, b[i] if i < len(b) else fill) for i in range(n)]


def rolling_error_rate(flags, k):
    out = []
    for i in range(len(flags)):
        w = flags[max(0, i - k + 1): i + 1]
        out.append(sum(w) / len(w))
    return out


def pick_model(prompt_tokens, tiers):
    for name, mx in tiers:
        if mx >= prompt_tokens:
            return name
    raise ValueError("too long")
