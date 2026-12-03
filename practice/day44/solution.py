def chunk_by_tokens(words, max_tokens):
    return [words[i:i + max_tokens] for i in range(0, len(words), max_tokens)]


def merge_streams(a, b):
    out, i, j = [], 0, 0
    while i < len(a) and j < len(b):
        if a[i][0] <= b[j][0]:
            out.append(a[i]); i += 1
        else:
            out.append(b[j]); j += 1
    return out + a[i:] + b[j:]


def success_rate_by_tool(calls):
    tot, ok = {}, {}
    for t, o in calls:
        tot[t] = tot.get(t, 0) + 1
        ok[t] = ok.get(t, 0) + (1 if o else 0)
    return {t: round(ok[t] / tot[t], 2) for t in tot}
