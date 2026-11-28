import pytest


def test_extract_json_fenced_and_inline(sol):
    assert sol.extract_json('Sure!\n```json\n{"a": 1}\n```\nDone') == {"a": 1}
    txt = 'Here you go: {"note": "use {braces} and \\"quotes\\"", "n": {"x": 2}} hope that helps {'
    assert sol.extract_json(txt) == {"note": 'use {braces} and "quotes"', "n": {"x": 2}}
    assert sol.extract_json('{bad} then {"ok": true}') == {"ok": True}
    with pytest.raises(ValueError):
        sol.extract_json("no json here")


def test_parse_structured_repair_prompt(sol):
    req = {"category": str, "confidence": float, "escalate": bool}
    obj, fix = sol.parse_structured('{"category": "billing", "confidence": 0.9, "escalate": false}', req)
    assert obj["category"] == "billing" and fix is None
    obj, fix = sol.parse_structured('{"category": 3, "confidence": 0.5}', req)
    assert obj is None
    assert '"category" must be str, got int' in fix and 'missing key "escalate"' in fix
    _, fix = sol.parse_structured("I think it's billing", req)
    assert "no valid JSON" in fix


def test_redact(sol):
    text = ("Mail jane.doe+x@example.ie or call +353 87 123 4567 / 087-123-4567 or +44 20 7946 0958. "
            "IBAN IE29 AIBK 9311 5212 3456 78 and IE29AIBK93115212345678. Order 12345 stays.")
    red, counts = sol.redact(text)
    assert counts == {"IBAN": 2, "EMAIL": 1, "PHONE": 3}
    assert "Order 12345 stays." in red and "@" not in red and "AIBK" not in red


def test_route(sol):
    routes = {"billing": ["invoice", "refund", "charge"], "tech": ["error", "login", "crash"]}
    assert sol.route("I was charged twice, need a refund on the invoice", routes) == "billing"
    assert sol.route("Login error after update", routes) == "tech"
    assert sol.route("refund after the crash", routes) == "human"   # 1-1 tie
    assert sol.route("hello there", routes) == "human"
