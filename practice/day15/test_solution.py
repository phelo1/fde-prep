import random

import pytest


def test_classification_report(sol):
    y = ["ok", "ok", "advice", "advice", "advice", "fake_cite"]
    p = ["ok", "advice", "advice", "advice", "ok", "ok"]
    r = sol.classification_report(y, p)
    adv = r["labels"]["advice"]
    assert adv["precision"] == pytest.approx(2 / 3) and adv["recall"] == pytest.approx(2 / 3)
    assert r["labels"]["fake_cite"] == {"precision": 0.0, "recall": 0.0, "f1": 0.0, "support": 1}
    assert r["accuracy"] == pytest.approx(0.5)


def test_catch_rate_separates_clean(sol):
    rows = ([{"defect_type": "dangling", "flagged": True}] * 3 + [{"defect_type": "advice", "flagged": False},
            {"defect_type": "advice", "flagged": True}] + [{"defect_type": None, "flagged": False}] * 9 +
            [{"defect_type": None, "flagged": True}])
    c = sol.catch_rate(rows)
    assert c["by_type"] == {"advice": 0.5, "dangling": 1.0}
    assert c["overall"] == 0.8 and c["seeded"] == 5
    assert c["false_positive_rate"] == 0.1 and c["clean"] == 10


def test_gate(sol):
    rules = {"mae": {"direction": "lower", "tolerance": 1.0}, "recall@5": {"direction": "higher", "tolerance": 0.02},
             "coverage": {"direction": "higher", "tolerance": 0.0}}
    ok, lines = sol.gate({"mae": 22.0, "recall@5": 0.70, "coverage": 0.75}, {"mae": 21.5, "recall@5": 0.667, "coverage": 0.753}, rules)
    assert not ok
    assert lines[0] == "mae: 21.5 -> 22.0 (worse by 0.5, tolerance 1.0) ok"
    assert lines[1].startswith("recall@5: 0.667 -> 0.7 (better by") and lines[2].endswith("FAIL")
    ok2, lines2 = sol.gate({"mae": 21.0}, {"mae": 21.5, "x": 1}, {"mae": rules["mae"], "x": rules["coverage"]})
    assert not ok2 and lines2[1] == "x: missing from current run FAIL"


def test_interval_metrics(sol):
    m = sol.interval_metrics([5, 0, 12], [0, 2, 8], [10, 4, 10], alpha=0.2)
    assert m["coverage"] == pytest.approx(1 / 3)
    assert m["mean_width"] == pytest.approx((10 + 2 + 2) / 3)
    assert m["interval_score"] == pytest.approx((10 + (2 + 10 * 2) + (2 + 10 * 2)) / 3)


def test_conformal_lifts_coverage(sol):
    rng = random.Random(0)
    def draw(n):
        y = [rng.gauss(0, 1) for _ in range(n)]
        return y, [-0.5] * n, [0.5] * n          # overconfident raw band
    yc, lc, hc = draw(500)
    q = sol.conformal_margin(yc, lc, hc, alpha=0.2)
    yt, lt, ht = draw(2000)
    raw = sol.interval_metrics(yt, lt, ht)["coverage"]
    cal = sol.interval_metrics(yt, [l - q for l in lt], [h + q for h in ht])["coverage"]
    assert raw < 0.5 and 0.76 < cal < 0.85
    assert sol.conformal_margin([0], [0], [0], alpha=0.2) == float("inf")
