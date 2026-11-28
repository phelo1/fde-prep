"""Day 13 solutions. Stdlib only."""
from __future__ import annotations

import math
import re
import string
from collections import Counter


# 1. Retrieval metrics -------------------------------------------------------------------------
def _dedupe(seq):
    seen, out = set(), []
    for x in seq:
        if x not in seen:
            seen.add(x)
            out.append(x)
    return out


def retrieval_metrics(results: dict, gold: dict, k: int = 5) -> dict:
    tot = Counter()
    for q, rel in gold.items():
        ranked = _dedupe(results.get(q, []))
        top = ranked[:k]
        hits = [1 if d in rel else 0 for d in top]
        tot["recall"] += sum(hits) / len(rel) if rel else 0
        tot["precision"] += sum(hits) / k
        first = next((i for i, d in enumerate(ranked, 1) if d in rel), None)
        tot["mrr"] += 1 / first if first else 0
        dcg = sum(h / math.log2(i + 1) for i, h in enumerate(hits, 1))
        idcg = sum(1 / math.log2(i + 1) for i in range(1, min(k, len(rel)) + 1))
        tot["ndcg"] += dcg / idcg if idcg else 0
    n = len(gold)
    return {f"{m}@{k}" if m != "mrr" else m: round(tot[m] / n, 4) if n else 0.0
            for m in ("recall", "precision", "mrr", "ndcg")} | {"n": n}


# 2. EM and F1 ---------------------------------------------------------------------------------
_PUNCT = str.maketrans("", "", string.punctuation)


def normalize(s: str) -> str:
    s = s.lower().translate(_PUNCT)
    s = re.sub(r"\b(a|an|the)\b", " ", s)
    return " ".join(s.split())


def _f1_one(pred: str, gold: str) -> float:
    p, g = normalize(pred).split(), normalize(gold).split()
    if not p and not g:
        return 1.0
    if not p or not g:
        return 0.0
    common = sum((Counter(p) & Counter(g)).values())
    if common == 0:
        return 0.0
    prec, rec = common / len(p), common / len(g)
    return 2 * prec * rec / (prec + rec)


def exact_match(pred: str, golds: list[str]) -> float:
    return max(float(normalize(pred) == normalize(g)) for g in golds)


def f1(pred: str, golds: list[str]) -> float:
    return max(_f1_one(pred, g) for g in golds)


def score_set(preds: dict, golds: dict) -> dict:
    ems = [exact_match(preds.get(q, ""), g) for q, g in golds.items()]
    f1s = [f1(preds.get(q, ""), g) for q, g in golds.items()]
    return {"em": round(100 * sum(ems) / len(ems), 1), "f1": round(100 * sum(f1s) / len(f1s), 1)}
