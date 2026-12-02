import math

def parse_log_line(line):
    parts = line.split()
    if len(parts) < 2 or "T" not in parts[0]:
        return None
    ts, level = parts[0], parts[1]
    fields, msg = {}, []
    for p in parts[2:]:
        if "=" in p and not msg:
            k, v = p.split("=", 1)
            fields[k] = v
        else:
            msg.append(p)
    return {"ts": ts, "level": level, "fields": fields, "msg": " ".join(msg)}

def percentile_by_tool(rows, q):
    by = {}
    for r in rows:
        by.setdefault(r["tool"], []).append(r["latency_ms"])
    out = {}
    for t, v in by.items():
        v.sort()
        out[t] = v[max(0, math.ceil(q / 100 * len(v)) - 1)]
    return out

def error_burst(levels, n):
    run = 0
    for l in levels:
        run = run + 1 if l == "ERROR" else 0
        if run >= n:
            return True
    return False
