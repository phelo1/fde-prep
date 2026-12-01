import json

def parse_money(s):
    t = s.strip().replace(",", "").lstrip("£$€")
    mult = 1
    if t[-1:].lower() == "k":
        mult, t = 1000, t[:-1]
    try:
        return float(t) * mult
    except ValueError:
        raise ValueError(f"bad amount: {s!r}")

def extract_json(text):
    start = text.find("{")
    while start != -1:
        depth = 0
        in_str = esc = False
        for i in range(start, len(text)):
            c = text[i]
            if in_str:
                if esc: esc = False
                elif c == "\\": esc = True
                elif c == '"': in_str = False
            elif c == '"': in_str = True
            elif c == "{": depth += 1
            elif c == "}":
                depth -= 1
                if depth == 0:
                    try:
                        return json.loads(text[start:i + 1])
                    except ValueError:
                        break
        start = text.find("{", start + 1)
    return None

def weighted_mean(pairs):
    tw = sum(w for _, w in pairs)
    if not pairs or tw == 0:
        return None
    return sum(v * w for v, w in pairs) / tw
