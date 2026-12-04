import statistics


def moving_median(xs, k):
    if k < 1:
        raise ValueError("k must be >= 1")
    return [statistics.median(xs[i:i + k]) for i in range(len(xs) - k + 1)]


def partition_by(items, pred):
    yes, no = [], []
    for it in items:
        (yes if pred(it) else no).append(it)
    return yes, no


def tokens_per_second(events):
    secs = sum(e - s for s, e, _ in events)
    toks = sum(t for _, _, t in events)
    return toks / secs if secs else 0.0
