from datetime import datetime, timedelta


ACC = "account_id,name,region\n AC-01 ,Acme,UK\nac-02,Beta,IE\nAC-03,Gamma,DE\n"
USE = "account_id,month,tokens\nac-01,2026-10,100\nAC-01 ,2026-11,250\nAC-02,2026-11,abc\nZZ-9,2026-11,5\n"


def test_join_normalises_keys_and_reports(sol):
    rows, rep = sol.join_usage(ACC, USE)
    assert [(r["account_id"], r["tokens"]) for r in rows] == [("AC-01", 100), ("AC-01", 250)]
    assert rep == {"unmatched_usage": ["ZZ-9"], "bad_rows": 1}
    left, _ = sol.join_usage(ACC, USE, how="left")
    assert {r["account_id"] for r in left if r["tokens"] is None} == {"AC-02", "AC-03"}


def test_resample_mean_and_fill_limit(sol):
    s = datetime(2026, 11, 28)
    m = timedelta(minutes=1)
    readings = [(s + 5 * m, 10), (s + 25 * m, 20), (s + 40 * m, 30), (s + 300 * m, 99)]
    out = sol.resample_half_hourly(readings, s, s + timedelta(hours=3), ffill_limit=2)
    vals = [v for _, v in out]
    assert vals == [15, 30, 30, 30, None, None]  # 99 is outside the window


def test_top_k_ties_by_name(sol):
    rows = [{"group": "g", "item": n, "score": s} for n, s in [("b", 5), ("a", 5), ("c", 9), ("d", 1)]]
    rows.append({"group": "h", "item": "x", "score": 0})
    assert sol.top_k_per_group(rows, 2) == {"g": ["c", "a"], "h": ["x"]}
