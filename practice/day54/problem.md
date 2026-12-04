# Day 54
1. `chunk_text(s, size, overlap)`: split string into chunks of `size` chars, each starting `size-overlap` after the previous; stop once a chunk reaches the end. ValueError if overlap >= size or size < 1.
2. `count_by(items, key)`: dict of key(item) -> count.
3. `error_rate_window(flags, k)`: flags are bools (True = error); return error fraction of the last k flags (all if fewer); 0.0 if empty.

Retro: note which you needed >10 min for.
