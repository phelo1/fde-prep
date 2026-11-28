import math

import pytest


def test_retrieval_metrics(sol):
    gold = {"q1": {"a", "b"}, "q2": {"z"}, "q3": {"m"}}
    results = {"q1": ["x", "a", "a", "y", "b"], "q2": ["z"]}  # q3 missing; 'a' duplicated
    m = sol.retrieval_metrics(results, gold, k=3)
    # q1 top3 after dedupe: x, a, y -> recall 0.5; q2: 1.0; q3: 0
    assert m["recall@3"] == pytest.approx((0.5 + 1 + 0) / 3, abs=1e-4)
    assert m["mrr"] == pytest.approx((0.5 + 1 + 0) / 3, abs=1e-4)
    ndcg_q1 = (1 / math.log2(3)) / (1 + 1 / math.log2(3))
    assert m["ndcg@3"] == pytest.approx((ndcg_q1 + 1 + 0) / 3, abs=1e-4)
    assert m["precision@3"] == pytest.approx((1 / 3 + 1 / 3 + 0) / 3, abs=1e-4)
    assert m["n"] == 3


def test_em_f1(sol):
    assert sol.normalize("The  Family-Home, Act!") == "familyhome act"
    assert sol.exact_match("two years", ["Two years.", "24 months"]) == 1.0
    assert sol.f1("at least two years apart", ["two years"]) == pytest.approx(2 * 0.4 * 1 / 1.4)
    assert sol.f1("", ["the"]) == 1.0 and sol.f1("x", ["the"]) == 0.0
    s = sol.score_set({"q1": "two years", "q2": "five"}, {"q1": ["two years"], "q2": ["three years"], "q3": ["x"]})
    assert s == {"em": 33.3, "f1": 33.3}
