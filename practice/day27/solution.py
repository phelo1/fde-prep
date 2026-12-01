def coverage(y, lo, hi):
    if not y:
        return 0.0
    return sum(1 for a, l, h in zip(y, lo, hi) if l <= a <= h) / len(y)

def interval_score(y, lo, hi, alpha=0.2):
    tot = 0.0
    for a, l, h in zip(y, lo, hi):
        tot += (h - l) + (2 / alpha) * max(l - a, 0) + (2 / alpha) * max(a - h, 0)
    return tot / len(y)

def adapt(delta, miss_rate, gamma=0.5, target=0.2, scale=100, clip=(-30, 150)):
    return min(max(delta + gamma * (miss_rate - target) * scale, clip[0]), clip[1])
