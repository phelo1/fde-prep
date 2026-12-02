import pytest


def test_render(sol):
    assert sol.render("Hi {{name}}, {{ n }}!", {"name": "A", "n": 2, "x": 1}) == "Hi A, 2!"
    with pytest.raises(KeyError) as e:
        sol.render("{{b}} {{a}}", {})
    assert "a, b" in str(e.value)


def test_confusion(sol):
    assert sol.confusion([1, 1, 0, 0], [1, 0, 1, 0]) == {"tp": 1, "fp": 1, "fn": 1, "tn": 1}


def test_macro_f1(sol):
    assert sol.macro_f1(["a", "a", "b", "b"], ["a", "a", "b", "b"]) == 1.0
    assert sol.macro_f1(["a", "b"], ["b", "a"]) == 0.0
    assert sol.macro_f1([], []) == 0.0
