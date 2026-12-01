def tool_error_rate(events):
    calls, fails = {}, {}
    for e in events:
        t = e["tool"]
        calls[t] = calls.get(t, 0) + 1
        if not e["ok"]:
            fails[t] = fails.get(t, 0) + 1
    return {t: round(fails.get(t, 0) / n, 3) for t, n in calls.items()}


def first_failure(events):
    for i, e in enumerate(events):
        if not e["ok"]:
            return i
    return None


def redact(text, keys):
    out = []
    for tok in text.split(" "):
        k, sep, _ = tok.partition("=")
        out.append(f"{k}=***" if sep and k in keys else tok)
    return " ".join(out)
