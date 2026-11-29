# Day 17: time zones and half-hourly settlement periods (GB data)
1. `settlement_periods(date_str)`: number of half-hour settlement periods on a Europe/London date (48 normally, 46 on spring-forward, 50 on fall-back).
2. `to_utc(local_str)`: parse 'YYYY-MM-DD HH:MM' as Europe/London, return ISO UTC string ending in Z; raise ValueError for nonexistent times.
3. `floor_half_hour(iso_utc)`: floor an ISO UTC timestamp to :00 or :30.
Retro: why store UTC and convert only at the display edge?
