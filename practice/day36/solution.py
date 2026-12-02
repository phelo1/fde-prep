def sse_events(lines):
    out, event, data = [], None, []
    for line in list(lines) + [""]:
        line = line.rstrip("\n")
        if line == "":
            if data or event:
                out.append({"event": event or "message", "data": "\n".join(data)})
            event, data = None, []
        elif line.startswith(":"):
            continue
        else:
            k, _, v = line.partition(":")
            v = v[1:] if v.startswith(" ") else v
            if k == "event":
                event = v
            elif k == "data":
                data.append(v)
    return out


def route_model(prompt, rules, default):
    p = prompt.lower()
    for kw, model in rules:
        if kw.lower() in p:
            return model
    return default


def rolling_dedupe_ids(ids, window):
    out = []
    for i, x in enumerate(ids):
        if x in ids[max(0, i - window):i]:
            continue
        out.append(x)
    return out
