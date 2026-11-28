# Day 12: agents, structured output and guardrails (week 6)

## 1. Extract and validate JSON from model text
Models wrap JSON in prose or code fences. `extract_json(text)` returns the first complete JSON **object** in the text: prefer a ```json fenced block if present, otherwise scan for a balanced `{...}` while respecting strings (braces inside `"..."` and escaped quotes don't count). Raise `ValueError` if none parses. Then `parse_structured(text, required: dict[str, type]) -> (obj | None, repair_prompt | None)`: on success `(obj, None)`; on failure `(None, prompt)` where the prompt lists exactly what was wrong (no JSON / missing keys / wrong types) and restates the required keys, ready to send back to the model for one retry.

## 2. Redact PII, then route
Before text goes to a model or a log: `redact(text) -> (redacted, counts)` replacing emails with `[EMAIL]`, Irish/UK-style phone numbers (`+353 87 123 4567`, `087-123-4567`, `+44 20 7946 0958`, `020 7946 0958`) with `[PHONE]`, and IBANs (`IE29 AIBK 9311 5212 3456 78`, spaces optional) with `[IBAN]`. Then `route(text, routes, threshold=1)`: `routes` maps a route name to keywords; score = number of distinct keywords present (case-insensitive, whole words). Return the best route, or `"human"` if no route reaches `threshold` or the top two tie.

## Retro
- Ask for JSON with a schema in the prompt (or use tool-use forcing so the model fills a tool's input schema); still validate, and allow exactly one repair round.
- Regex PII redaction is a floor, not a guarantee; at a customer, pair it with their DLP tooling and keep raw text out of logs by design.
- Ties and low scores go to a human: a router that guesses is worse than one that asks.
