def first_n(xs, n):
    return list(xs[:n]) if n > 0 else []


def mean_or_zero(xs):
    xs = list(xs)
    return sum(xs) / len(xs) if xs else 0.0


def tally_status(codes):
    out = {"2xx": 0, "4xx": 0, "5xx": 0, "other": 0}
    for c in codes:
        k = {2: "2xx", 4: "4xx", 5: "5xx"}.get(c // 100, "other")
        out[k] += 1
    return out
