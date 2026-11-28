"""Day 05 solutions. Stdlib only."""
from __future__ import annotations

import re
from collections import defaultdict
from decimal import ROUND_HALF_UP, Decimal


# 1. Snapshot diff -----------------------------------------------------------------------------
def diff_snapshots(old_rows, new_rows) -> dict:
    old = {r["id"]: r for r in old_rows}
    new = {r["id"]: r for r in new_rows}
    changed = {}
    for k in sorted(old.keys() & new.keys(), key=str):
        fields = (old[k].keys() | new[k].keys()) - {"id"}
        d = {f: (old[k].get(f), new[k].get(f)) for f in sorted(fields) if old[k].get(f) != new[k].get(f)}
        if d:
            changed[k] = d
    return {"added": sorted(new.keys() - old.keys(), key=str),
            "removed": sorted(old.keys() - new.keys(), key=str), "changed": changed}


# 2. Money -------------------------------------------------------------------------------------
_NUM = re.compile(r"[\d.,\s]*\d")


def parse_amount(text: str) -> Decimal:
    t = text.strip()
    neg = t.startswith("(") and t.endswith(")") or "-" in t
    m = _NUM.search(t)
    if not m:
        raise ValueError(f"no number in {text!r}")
    s = re.sub(r"\s", "", m.group())
    seps = [c for c in s if c in ".,"]
    if seps:
        last = max(s.rfind("."), s.rfind(","))
        decimals = len(s) - last - 1
        if len(set(seps)) == 1 and len(seps) > 1:   # "1,234,567" thousands only
            groups = s.split(seps[0])
            if any(len(g) != 3 for g in groups[1:]):
                raise ValueError(f"ambiguous amount {text!r}")
            s = "".join(groups)
        elif len(set(seps)) == 2 or decimals != 3:      # last separator is the decimal point
            whole = re.sub(r"[.,]", "", s[:last])
            s = f"{whole}.{s[last + 1:]}"
        else:                                           # single separator + 3 digits: thousands
            s = s.replace(seps[0], "")
    value = Decimal(s)
    return -value if neg else value


_PER_YEAR = {"week": 52, "fortnight": 26, "month": 12, "quarter": 4, "year": 1}


def to_weekly(amount: Decimal, period: str) -> Decimal:
    if period not in _PER_YEAR:
        raise ValueError(period)
    return (amount * _PER_YEAR[period] / 52).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)


# 3. Pivot -------------------------------------------------------------------------------------
def pivot(rows) -> dict:
    cells: dict = defaultdict(lambda: defaultdict(int))
    months = set()
    for r in rows:
        cells[r["region"]][r["month"]] += r["tokens"]
        months.add(r["month"])
    months = sorted(months)
    table = {reg: {m: cells[reg].get(m, 0) for m in months} for reg in sorted(cells)}
    row_tot = {reg: sum(v.values()) for reg, v in table.items()}
    col_tot = {m: sum(table[reg][m] for reg in table) for m in months}
    return {"table": table, "row_totals": row_tot, "col_totals": col_tot, "grand_total": sum(row_tot.values())}
