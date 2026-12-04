# Day 57
1. `batch_by_size(items, max_items, max_chars)`: group strings into consecutive batches with at most max_items items and total length at most max_chars each; an item longer than max_chars gets its own batch.
2. `first_duplicate(xs)`: return the first value that appears a second time (scanning left to right), or None.
3. `ewma_alert(values, alpha, threshold)`: exponentially weighted moving average (first value seeds it); return the index of the first position where the average exceeds threshold, or -1.

Retro: note which you needed >10 min for.
