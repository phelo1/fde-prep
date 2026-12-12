# Day 87: eval reporting

1. `pass_rate_by_tag(cases)`: cases is a list of dicts {"tag": str, "ok": bool}; return {tag: pass fraction}, tags sorted. Empty -> {}.
2. `worst_tag(rates)`: tag with the lowest rate; ties broken alphabetically; None if empty.
3. `newly_failing(old, new)`: old/new are dicts id -> bool; return sorted ids that were True in old and are False in new (ids missing from new are ignored).

Retro: did you sort tags explicitly rather than rely on dict order?
