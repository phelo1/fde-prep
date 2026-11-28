"""Day 08 solutions. Stdlib only."""
from __future__ import annotations

import functools
import hashlib
import json
import time
from collections import OrderedDict


# 1. TTL + LRU cache ---------------------------------------------------------------------------
def ttl_lru(maxsize: int = 128, ttl: float = 60.0, clock=time.monotonic):
    def deco(fn):
        store: OrderedDict = OrderedDict()
        stats = {"hits": 0, "misses": 0, "evictions": 0}

        @functools.wraps(fn)
        def wrapper(*args, **kwargs):
            key = (args, tuple(sorted(kwargs.items())))
            now = clock()
            if key in store:
                value, expires = store[key]
                if now < expires:
                    store.move_to_end(key)
                    stats["hits"] += 1
                    return value
                del store[key]
            stats["misses"] += 1
            value = fn(*args, **kwargs)
            store[key] = (value, now + ttl)
            store.move_to_end(key)
            if len(store) > maxsize:
                store.popitem(last=False)
                stats["evictions"] += 1
            return value

        wrapper.cache_stats = lambda: {**stats, "size": len(store)}
        wrapper.cache_clear = store.clear
        return wrapper
    return deco


# 2. Idempotency store -------------------------------------------------------------------------
class IdempotencyConflict(Exception):
    pass


def payload_hash(payload) -> str:
    return hashlib.sha256(json.dumps(payload, sort_keys=True, default=str).encode()).hexdigest()


class IdempotentStore:
    def __init__(self, ttl: float = 86400, clock=time.monotonic):
        self.ttl, self.clock = ttl, clock
        self._done: dict[str, tuple[str, object, float]] = {}

    def run(self, key: str, payload, fn):
        now = self.clock()
        h = payload_hash(payload)
        hit = self._done.get(key)
        if hit and now < hit[2]:
            if hit[0] != h:
                raise IdempotencyConflict(f"key {key!r} reused with a different payload")
            return hit[1]
        result = fn(payload)
        self._done[key] = (h, result, now + self.ttl)
        return result
