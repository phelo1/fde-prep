# Day 16: uncertainty and time-series (ties to gb-carbon-forecast)
1. `conformal_interval(residuals, alpha)`: return the (1-alpha) split-conformal half-width (ceil((n+1)(1-alpha))-th smallest absolute residual; inf if n too small).
2. `coverage(y, lo, hi)`: fraction of y inside [lo, hi].
3. `adaptive_alpha(alpha, target, covered, gamma)`: one online adaptive-conformal update: alpha_next = alpha + gamma*(target_alpha - err), where err = 0 if covered else 1, target_alpha = 1-target.
Retro: what breaks when residuals are not exchangeable (regime shift)? Why adaptive updates help.
