def flatten_once(lists):
    return [x for l in lists for x in l]


def retry_until(fn, max_tries):
    for i in range(1, max_tries + 1):
        r = fn()
        if r:
            return r, i
    return None, max_tries


def median(xs):
    if not xs:
        return None
    s = sorted(xs)
    n = len(s)
    return s[n // 2] if n % 2 else (s[n // 2 - 1] + s[n // 2]) / 2
