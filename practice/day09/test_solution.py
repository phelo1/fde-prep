import threading
import time


SCHEMA = {"id": int, "name": str, "note?": str, "items": [{"sku": str, "price": float}]}


def test_validate_collects_all_errors_with_paths(sol):
    ok = {"id": 1, "name": "a", "items": [{"sku": "x", "price": 3}]}
    assert sol.validate(ok, SCHEMA) == []
    bad = {"id": True, "items": [{"sku": "x", "price": 1.0}, {"price": "9"}], "note": 5}
    assert sol.validate(bad, SCHEMA) == [
        "$.id: expected int, got bool",
        "$.name: missing",
        "$.note: expected str, got int",
        "$.items[1].sku: missing",
        "$.items[1].price: expected float, got str",
    ]
    assert sol.validate([], SCHEMA) == ["$: expected object, got list"]


def test_fan_out_keeps_order_and_partial_results(sol):
    def fn(x):
        time.sleep(0.01 * (5 - x))
        if x == 2:
            raise ValueError("bad input")
        return x * 10
    out = sol.fan_out(fn, range(5), max_workers=3)
    assert [o.get("value") for o in out] == [0, 10, None, 30, 40]
    assert out[2] == {"ok": False, "error": "ValueError: bad input"}


def test_fan_out_respects_max_workers(sol):
    live, peak, lock = [0], [0], threading.Lock()

    def fn(x):
        with lock:
            live[0] += 1
            peak[0] = max(peak[0], live[0])
        time.sleep(0.02)
        with lock:
            live[0] -= 1
        return x
    sol.fan_out(fn, range(10), max_workers=2)
    assert peak[0] <= 2
