def worst_case(scores):
    if not scores:
        return None
    return min(scores, key=lambda k: (scores[k], k))


def pass_count(results):
    return sum(1 for r in results if r)


def tag_fail_counts(cases):
    out = {}
    for c in cases:
        if not c["ok"]:
            out[c["tag"]] = out.get(c["tag"], 0) + 1
    return out
