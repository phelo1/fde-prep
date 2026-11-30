import pytest

def test_rate(sol):
    assert sol.pass_rate([{"ok": True}, {"ok": False}]) == 0.5
    assert sol.pass_rate([]) == 0.0

def test_group(sol):
    assert sol.group_by([{"a": 1}, {"a": 2}, {"a": 1}], "a")[1] == [{"a": 1}, {"a": 1}]

def test_retry(sol):
    c = []
    def f():
        c.append(1)
        if len(c) < 3:
            raise ValueError
        return "ok"
    assert sol.retry(f, 3) == "ok"
    with pytest.raises(ValueError):
        sol.retry(lambda: 1 / 0 if False else (_ for _ in ()).throw(ValueError()), 2)
