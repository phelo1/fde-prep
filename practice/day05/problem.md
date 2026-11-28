# Day 05: data wrangling (week 2)

## 1. Diff two snapshots
Two lists of records keyed by `id` (yesterday's and today's export). Return `{"added": [ids], "removed": [ids], "changed": {id: {field: (old, new)}}}`, ids sorted. A field missing on one side counts as `None`.

## 2. Parse messy money and normalise to per week
People type amounts many ways: `"€1,234.50"`, `"1.234,50 EUR"`, `"EUR 80"`, `"(200)"` (negative), `"-12.5"`, `"1 200"`. Write `parse_amount(text) -> Decimal` (raise `ValueError` if there is no number or it's ambiguous like `"1,234,5"`). Then `to_weekly(amount, period)` for `week|fortnight|month|quarter|year` using 52 weeks a year, rounded to cents (half up). This is the core of a Form 37A intake drafter, which reports everything per week.

## 3. Pivot table
From rows `{"region", "month", "tokens"}` build a pivot `{region: {month: sum}}` plus row totals, column totals and a grand total, with missing cells as 0.

## Retro
- Decimal, not float, for money. Decide the decimal separator from the last separator and the digit count after it.
- The diff is what you send a customer when "the numbers changed": make it explain itself.
- `"1.234"` is genuinely ambiguous (1234 in Ireland's EU-style inputs, 1.234 in UK style). I read a single separator followed by exactly three digits as thousands; in a real intake I'd confirm the value back to the person.
