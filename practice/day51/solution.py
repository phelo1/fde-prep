def count_tokens_by_role(messages):
    out = {}
    for m in messages:
        out[m["role"]] = out.get(m["role"], 0) + m["tokens"]
    return out


def next_backoff(attempt, base=1.0, cap=30.0):
    if attempt < 0:
        raise ValueError("attempt < 0")
    return min(base * 2 ** attempt, cap)


def earliest_breach(values, limit):
    for i, v in enumerate(values):
        if v > limit:
            return i
    return -1
