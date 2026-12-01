# Day 28 (time zones, settlement periods)
1. `to_utc(iso_local, tz)`: parse naive ISO local time in IANA tz, return UTC ISO string ending in Z.
2. `half_hour_bucket(iso_utc)`: floor a UTC ISO timestamp to its half hour.
3. `cheapest_window(prices, n)`: start index of the n consecutive slots with lowest total (first on ties); None if too short.
Retro: note what you looked up.
