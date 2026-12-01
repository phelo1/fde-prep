# Day 33 (text and numbers in agent outputs)
1. `parse_money(s)`: parse "£1,234.50" or "$12" or "1.5k" into float; invalid raises ValueError.
2. `extract_json(text)`: return the first balanced {...} object in text parsed as dict, else None.
3. `weighted_mean(pairs)`: pairs of (value, weight); empty or zero total weight returns None.
Retro: note what you looked up.
