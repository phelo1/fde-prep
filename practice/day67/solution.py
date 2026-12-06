def count_words(text):
    out = {}
    for w in text.lower().split():
        out[w] = out.get(w, 0) + 1
    return out


def first_error_index(statuses):
    for i, s in enumerate(statuses):
        if s >= 400:
            return i
    return -1


def sum_tokens(calls):
    return sum(c.get("tokens", 0) for c in calls)
