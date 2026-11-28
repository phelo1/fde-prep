from datetime import datetime, timedelta


def test_flatten_roundtrip_keeps_empty_leaves(sol):
    obj = {"a": {"b": 1, "c": [10, {"d": 2}]}, "e": {}, "f": []}
    flat = sol.flatten(obj)
    assert flat == {"a.b": 1, "a.c.0": 10, "a.c.1.d": 2, "e": {}, "f": []}
    assert sol.unflatten(flat) == obj


def test_unflatten_non_contiguous_ints_stay_dict(sol):
    assert sol.unflatten({"x.0": "a", "x.2": "b"}) == {"x": {"0": "a", "2": "b"}}


def test_as_of_never_leaks_future(sol):
    t = datetime(2026, 11, 28, 12)
    h = timedelta(hours=1)
    v = sol.Vintages([(t, t - 3 * h, 100), (t, t - h, 120), (t, t - 2 * h, 110)])
    assert v.as_of(t, t - 4 * h) is None
    assert v.as_of(t, t - 2 * h) == 110          # published exactly at issue time counts
    assert v.as_of(t, t - 90 * timedelta(minutes=1)) == 110
    assert v.as_of(t, t) == 120
    assert v.as_of(t + h, t) is None


def test_merge_windows_and_free_time(sol):
    d0 = datetime(2026, 11, 28)
    h = timedelta(hours=1)
    w = [(d0 + 9 * h, d0 + 11 * h), (d0 + 10 * h, d0 + 12 * h), (d0 + 12 * h, d0 + 13 * h),
         (d0 - 2 * h, d0 + 1 * h)]
    merged, free = sol.merge_windows(w, d0, d0 + 24 * h)
    assert merged == [(d0 - 2 * h, d0 + h), (d0 + 9 * h, d0 + 13 * h)]
    assert free == 19 * h
