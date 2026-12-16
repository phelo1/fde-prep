def best_case(scores):
    if not scores:
        return None
    return min(scores, key=lambda k: (-scores[k], k))


def fail_count(results):
    return sum(1 for r in results if not r)


def tag_pass_counts(cases):
    out = {}
    for c in cases:
        if c["ok"]:
            out[c["tag"]] = out.get(c["tag"], 0) + 1
    return out
