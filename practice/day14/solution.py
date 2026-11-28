"""Day 14 solutions. Stdlib only."""
from __future__ import annotations

import random
import re

_MARK = re.compile(r"\[(\d+)\]")
_SPLIT = re.compile(r"(?<=[.?!])(?:\s*\[\d+\])*\s+")
_QUOTE = re.compile(r'"([^"]{5,})"')
_NUM = re.compile(r"\d+(?:[.,]\d+)*")


def _norm(s: str) -> str:
    return " ".join(s.lower().split())


def split_sentences(text: str) -> list[str]:
    out, last = [], 0
    for m in _SPLIT.finditer(text):
        chunk = text[last:m.end()].strip()
        if chunk:
            out.append(chunk)
        last = m.end()
    tail = text[last:].strip()
    return out + ([tail] if tail else [])


# 1. Citation checker --------------------------------------------------------------------------
def check_citations(answer: str, passages: dict) -> dict:
    sentences = split_sentences(answer)
    issues = []
    faithful = 0
    for i, s in enumerate(sentences):
        marks = [int(m) for m in _MARK.findall(s)]
        plain = _MARK.sub("", s)
        before = len(issues)
        if not marks:
            if len(plain.split()) >= 4:
                issues.append((i, "no_citation", plain.strip()))
        for m in marks:
            if m not in passages:
                issues.append((i, "dangling", f"[{m}]"))
        cited = _norm(" ".join(passages[m] for m in marks if m in passages))
        if marks:
            for q in _QUOTE.findall(plain):
                if _norm(q) not in cited:
                    issues.append((i, "quote_not_found", q))
            for n in _NUM.findall(plain):
                if n not in cited:
                    issues.append((i, "number_not_found", n))
        if len(issues) == before:
            faithful += 1
    n = len(sentences)
    return {"sentences": n, "faithful": faithful, "rate": faithful / n if n else 0.0, "issues": issues}


# 2. Paired bootstrap --------------------------------------------------------------------------
def paired_bootstrap(a_scores, b_scores, n_boot: int = 2000, seed: int = 0) -> dict:
    if len(a_scores) != len(b_scores) or not a_scores:
        raise ValueError("need two equal-length, non-empty score lists")
    diffs = [b - a for a, b in zip(a_scores, b_scores)]
    n = len(diffs)
    rng = random.Random(seed)
    means = sorted(sum(diffs[rng.randrange(n)] for _ in range(n)) / n for _ in range(n_boot))
    lo, hi = means[int(0.025 * n_boot)], means[min(n_boot - 1, int(0.975 * n_boot))]
    return {"mean_diff": sum(diffs) / n, "ci95": (lo, hi),
            "p_b_not_better": sum(m <= 0 for m in means) / n_boot}
