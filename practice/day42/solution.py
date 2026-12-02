import math


def ndcg_at_k(rels, k):
    def dcg(r):
        return sum(x / math.log2(i + 2) for i, x in enumerate(r[:k]))
    ideal = dcg(sorted(rels, reverse=True))
    return round(dcg(rels) / ideal, 3) if ideal else 0.0


def circuit_breaker(events, threshold):
    run = 0
    for i, ok in enumerate(events):
        run = 0 if ok else run + 1
        if run >= threshold:
            return i
    return None


def normalize_scores(d):
    if not d:
        return {}
    lo, hi = min(d.values()), max(d.values())
    if hi == lo:
        return {k: 0.0 for k in d}
    return {k: round((v - lo) / (hi - lo), 3) for k, v in d.items()}
