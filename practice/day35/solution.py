from email.utils import parsedate_to_datetime


def trim_history(msgs, max_tokens, count):
    if not msgs:
        return []
    head, rest = msgs[0], msgs[1:]
    budget = max_tokens - count(head)
    kept = []
    for m in reversed(rest):
        c = count(m)
        if c > budget:
            break
        budget -= c
        kept.append(m)
    return [head] + kept[::-1]


def diff_dicts(a, b):
    return {
        "added": {k: b[k] for k in b if k not in a},
        "removed": {k: a[k] for k in a if k not in b},
        "changed": {k: (a[k], b[k]) for k in a if k in b and a[k] != b[k]},
    }


def retry_after_seconds(header, now):
    try:
        return max(0.0, float(header))
    except (TypeError, ValueError):
        pass
    try:
        dt = parsedate_to_datetime(header)
        return max(0.0, (dt - now).total_seconds())
    except (TypeError, ValueError):
        return None
