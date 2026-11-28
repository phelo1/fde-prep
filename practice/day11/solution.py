"""Day 11 solutions. Stdlib only."""
from __future__ import annotations

import json
import math
import threading
from collections import Counter
from concurrent.futures import ThreadPoolExecutor


# 1. Parallel executor with a per-run cache ----------------------------------------------------
class ToolExecutor:
    def __init__(self, funcs: dict, cacheable=(), max_workers: int = 4):
        self.funcs, self.cacheable, self.max_workers = funcs, set(cacheable), max_workers
        self.calls: Counter = Counter()
        self._cache: dict[str, tuple[bool, str]] = {}
        self._lock = threading.Lock()

    @staticmethod
    def _key(block) -> str:
        return block["name"] + ":" + json.dumps(block.get("input") or {}, sort_keys=True)

    def _execute(self, block) -> tuple[bool, str]:
        with self._lock:
            self.calls[block["name"]] += 1
        fn = self.funcs.get(block["name"])
        if fn is None:
            return True, f"unknown tool '{block['name']}'"
        try:
            v = fn(block.get("input") or {})
            return False, v if isinstance(v, str) else json.dumps(v)
        except Exception as e:
            return True, f"{type(e).__name__}: {e}"

    def run_turn(self, content: list[dict]) -> list[dict]:
        blocks = [b for b in content if b["type"] == "tool_use"]
        jobs: dict[str, object] = {}
        with ThreadPoolExecutor(max_workers=self.max_workers) as pool:
            for b in blocks:
                k = self._key(b)
                cache_ok = b["name"] in self.cacheable
                if cache_ok and (k in self._cache or k in jobs):
                    continue
                jobs[k if cache_ok else f"{k}#{id(b)}"] = pool.submit(self._execute, b)
        out = []
        for b in blocks:
            k = self._key(b)
            if b["name"] in self.cacheable:
                if k not in self._cache:
                    self._cache[k] = jobs[k].result()
                is_err, content_ = self._cache[k]
            else:
                is_err, content_ = jobs[f"{k}#{id(b)}"].result()
            r = {"type": "tool_result", "tool_use_id": b["id"], "content": content_}
            if is_err:
                r["is_error"] = True
            out.append(r)
        return out


# 2. Trim history ------------------------------------------------------------------------------
def approx_tokens(message: dict) -> int:
    return math.ceil(len(json.dumps(message["content"])) / 4)


def _tool_ids(message, kind, field):
    c = message["content"]
    return {b[field] for b in c if isinstance(b, dict) and b.get("type") == kind} if isinstance(c, list) else set()


def _exchanges(messages):
    """Group messages after the first into units that must be kept or dropped together."""
    units, i = [], 0
    while i < len(messages):
        unit = [messages[i]]
        uses = _tool_ids(messages[i], "tool_use", "id")
        if uses and i + 1 < len(messages) and _tool_ids(messages[i + 1], "tool_result", "tool_use_id") & uses:
            unit.append(messages[i + 1])
            i += 1
        units.append(unit)
        i += 1
    return units


def trim_history(messages: list[dict], budget: int, count=approx_tokens) -> list[dict]:
    first, rest = messages[0], messages[1:]
    if sum(count(m) for m in messages) <= budget:
        return messages
    units = _exchanges(rest)
    dropped = 0
    while units:
        note = {"role": "user", "content": f"[{dropped} earlier messages omitted]"}
        kept = [m for u in units for m in u]
        candidate = _merge([first, note] + kept) if dropped else [first] + kept
        if sum(count(m) for m in candidate) <= budget:
            return candidate
        dropped += len(units.pop(0))
    raise ValueError("budget too small for the task and the latest exchange")


def _merge(msgs):
    out = []
    for m in msgs:
        if out and out[-1]["role"] == m["role"] == "user":
            prev = out[-1]["content"]
            a = prev if isinstance(prev, list) else [{"type": "text", "text": prev}]
            b = m["content"] if isinstance(m["content"], list) else [{"type": "text", "text": m["content"]}]
            out[-1] = {"role": "user", "content": a + b}
        else:
            out.append(m)
    return out
