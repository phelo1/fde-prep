from datetime import datetime, timezone

def parse_ts(s):
    return datetime.fromisoformat(s.replace("Z", "+00:00")).astimezone(timezone.utc)

def dedupe_latest(rows):
    best = {}
    for r in rows:
        if r["id"] not in best or parse_ts(r["ts"]) > parse_ts(best[r["id"]]["ts"]):
            best[r["id"]] = r
    return [best[k] for k in sorted(best)]

def token_bucket(events, rate, cap):
    tokens, last, out = float(cap), None, []
    for t in events:
        if last is not None:
            tokens = min(cap, tokens + (t - last) * rate)
        last = t
        if tokens >= 1:
            tokens -= 1
            out.append(True)
        else:
            out.append(False)
    return out
