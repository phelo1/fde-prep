import math


def conformal_interval(residuals, alpha):
    r = sorted(abs(x) for x in residuals)
    k = math.ceil((len(r) + 1) * (1 - alpha))
    return r[k - 1] if 1 <= k <= len(r) else float("inf")


def coverage(y, lo, hi):
    if not y:
        return 0.0
    return sum(l <= v <= h for v, l, h in zip(y, lo, hi)) / len(y)


def adaptive_alpha(alpha, target, covered, gamma):
    err = 0 if covered else 1
    return alpha + gamma * ((1 - target) - err)
