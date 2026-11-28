"""Day 04 solutions. Stdlib only."""
from __future__ import annotations

from bisect import bisect_right
from collections import defaultdict


# 1. Flatten / unflatten -----------------------------------------------------------------------
def flatten(obj, prefix: str = "", sep: str = ".") -> dict:
    """Nested dicts/lists to {dotted.key: leaf}. Empty containers are leaves."""
    if not isinstance(obj, (dict, list)) or not obj:
        return {prefix: obj}
    items = obj.items() if isinstance(obj, dict) else enumerate(obj)
    out = {}
    for k, v in items:
        out.update(flatten(v, f"{prefix}{sep}{k}" if prefix else str(k), sep))
    return out


def unflatten(flat: dict, sep: str = "."):
    root: dict = {}
    for key, v in flat.items():
        parts = key.split(sep)
        node = root
        for p in parts[:-1]:
            node = node.setdefault(p, {})
        node[parts[-1]] = v
    return _listify(root)


def _listify(node):
    if not isinstance(node, dict) or not node:
        return node
    node = {k: _listify(v) for k, v in node.items()}
    keys = list(node)
    if all(k.isdigit() for k in keys) and sorted(int(k) for k in keys) == list(range(len(keys))):
        return [node[str(i)] for i in range(len(keys))]
    return node


# 2. As-of lookup ------------------------------------------------------------------------------
class Vintages:
    def __init__(self, rows):
        by_target = defaultdict(list)
        for target, published, value in rows:
            by_target[target].append((published, value))
        self._pub, self._val = {}, {}
        for target, vs in by_target.items():
            vs.sort(key=lambda x: x[0])
            self._pub[target] = [p for p, _ in vs]
            self._val[target] = [v for _, v in vs]

    def as_of(self, target, issued_at):
        pubs = self._pub.get(target)
        if not pubs:
            return None
        i = bisect_right(pubs, issued_at)
        return self._val[target][i - 1] if i else None


# 3. Merge windows -----------------------------------------------------------------------------
def merge_windows(windows, day_start, day_end):
    merged: list[list] = []
    for s, e in sorted(windows):
        if merged and s <= merged[-1][1]:
            merged[-1][1] = max(merged[-1][1], e)
        else:
            merged.append([s, e])
    busy = sum((min(e, day_end) - max(s, day_start) for s, e in merged
                if e > day_start and s < day_end), (day_end - day_start) * 0)
    return [tuple(m) for m in merged], (day_end - day_start) - busy
