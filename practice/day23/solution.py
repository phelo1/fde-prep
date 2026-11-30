import re
from collections import Counter

def chunk(xs, n):
    return [xs[i:i + n] for i in range(0, len(xs), n)]

def word_freq(text):
    return dict(Counter(re.findall(r"[a-z0-9']+", text.lower())))

def backoff_delays(n, base, cap):
    return [min(cap, base * 2 ** i) for i in range(n)]
