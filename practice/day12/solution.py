"""Day 12 solutions. Stdlib only."""
from __future__ import annotations

import json
import re


# 1. Structured output -------------------------------------------------------------------------
_FENCE = re.compile(r"```(?:json)?\s*\n(.*?)```", re.S)


def _balanced_objects(text: str):
    depth, start, in_str, esc = 0, None, False, False
    for i, ch in enumerate(text):
        if in_str:
            if esc:
                esc = False
            elif ch == "\\":
                esc = True
            elif ch == '"':
                in_str = False
            continue
        if ch == '"' and depth:
            in_str = True
        elif ch == "{":
            if depth == 0:
                start = i
            depth += 1
        elif ch == "}" and depth:
            depth -= 1
            if depth == 0:
                yield text[start:i + 1]


def extract_json(text: str) -> dict:
    for block in _FENCE.findall(text):
        try:
            obj = json.loads(block)
            if isinstance(obj, dict):
                return obj
        except json.JSONDecodeError:
            pass
    for cand in _balanced_objects(text):
        try:
            return json.loads(cand)
        except json.JSONDecodeError:
            continue
    raise ValueError("no JSON object found")


def parse_structured(text: str, required: dict):
    spec = ", ".join(f'"{k}" ({t.__name__})' for k, t in required.items())
    try:
        obj = extract_json(text)
    except ValueError:
        return None, f"Your reply contained no valid JSON object. Reply with only a JSON object with keys: {spec}."
    problems = []
    for k, t in required.items():
        if k not in obj:
            problems.append(f'missing key "{k}"')
        elif not isinstance(obj[k], t) or (t is int and isinstance(obj[k], bool)):
            problems.append(f'"{k}" must be {t.__name__}, got {type(obj[k]).__name__}')
    if problems:
        return None, "Your JSON had problems: " + "; ".join(problems) + f". Reply with only a JSON object with keys: {spec}."
    return obj, None


# 2. Redaction and routing ---------------------------------------------------------------------
_PATTERNS = [
    ("IBAN", re.compile(r"\b[A-Z]{2}\d{2}(?:\s?[A-Z0-9]{4}){3,7}(?:\s?[A-Z0-9]{1,3})?\b")),
    ("EMAIL", re.compile(r"\b[\w.+-]+@[\w-]+(?:\.[\w-]+)+\b")),
    ("PHONE", re.compile(r"(?<!\w)(?:\+353|\+44|0)\s?\(?\d{1,4}\)?(?:[\s-]?\d{2,4}){2,3}(?!\w)")),
]


def redact(text: str):
    counts = {}
    for label, pat in _PATTERNS:
        text, n = pat.subn(f"[{label}]", text)
        counts[label] = n
    return text, counts


def route(text: str, routes: dict, threshold: int = 1) -> str:
    words = set(re.findall(r"[a-z0-9']+", text.lower()))
    scores = sorted(((sum(1 for kw in set(kws) if kw.lower() in words), name) for name, kws in routes.items()),
                    reverse=True)
    if not scores or scores[0][0] < threshold or (len(scores) > 1 and scores[0][0] == scores[1][0]):
        return "human"
    return scores[0][1]
