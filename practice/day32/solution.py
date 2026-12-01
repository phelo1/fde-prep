def ttl_cache_get(cache, key, now, ttl):
    if key not in cache:
        return None
    value, stored = cache[key]
    return value if now - stored <= ttl else None


def idempotent_apply(seen, request_id, fn):
    if request_id not in seen:
        seen[request_id] = fn()
    return seen[request_id]


def batch(items, size):
    if size < 1:
        raise ValueError("size must be >= 1")
    items = list(items)
    for i in range(0, len(items), size):
        yield items[i:i + size]
