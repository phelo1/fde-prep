# Day 27 (interval coverage, the energy project's metric)
1. `coverage(y, lo, hi)`: fraction of y inside [lo, hi] inclusive (0.0 if empty).
2. `interval_score(y, lo, hi, alpha=0.2)`: mean of width + (2/alpha)*(lo-y if y<lo) + (2/alpha)*(y-hi if y>hi).
3. `adapt(delta, miss_rate, gamma=0.5, target=0.2, scale=100, clip=(-30,150))`: new delta, clipped.
Retro: note what you looked up.
