"""Day 09 solutions. Stdlib only."""
from __future__ import annotations

from concurrent.futures import ThreadPoolExecutor, wait


# 1. Schema validation -------------------------------------------------------------------------
def _type_ok(value, t) -> bool:
    if t is float:
        return isinstance(value, (int, float)) and not isinstance(value, bool)
    if t is int:
        return isinstance(value, int) and not isinstance(value, bool)
    return isinstance(value, t)


def validate(value, schema, path: str = "$") -> list[str]:
    if isinstance(schema, dict):
        if not isinstance(value, dict):
            return [f"{path}: expected object, got {type(value).__name__}"]
        errors = []
        for name, sub in schema.items():
            optional = name.endswith("?")
            key = name.rstrip("?")
            if key not in value:
                if not optional:
                    errors.append(f"{path}.{key}: missing")
                continue
            errors += validate(value[key], sub, f"{path}.{key}")
        return errors
    if isinstance(schema, list):
        if not isinstance(value, list):
            return [f"{path}: expected list, got {type(value).__name__}"]
        return [e for i, v in enumerate(value) for e in validate(v, schema[0], f"{path}[{i}]")]
    if not _type_ok(value, schema):
        return [f"{path}: expected {schema.__name__}, got {type(value).__name__}"]
    return []


# 2. Fan-out -----------------------------------------------------------------------------------
def fan_out(fn, inputs, max_workers: int = 4, timeout: float | None = None) -> list[dict]:
    inputs = list(inputs)
    with ThreadPoolExecutor(max_workers=max_workers) as pool:
        futures = [pool.submit(fn, x) for x in inputs]
        wait(futures, timeout=timeout)
        out = []
        for f in futures:
            if not f.done():
                f.cancel()
                out.append({"ok": False, "error": "TimeoutError: not finished before timeout"})
            elif f.exception() is not None:
                e = f.exception()
                out.append({"ok": False, "error": f"{type(e).__name__}: {e}"})
            else:
                out.append({"ok": True, "value": f.result()})
        return out
