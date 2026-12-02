def pack_messages(msgs, budget):
    kept, used = [], 0
    for text, tok in reversed(msgs):
        if used + tok > budget:
            break
        kept.append((text, tok))
        used += tok
    return kept[::-1]


def split_sentences(text, max_chars):
    sents = [s.strip() for s in text.split(". ") if s.strip()]
    chunks, cur = [], ""
    for s in sents:
        cand = s if not cur else cur + ". " + s
        if cur and len(cand) > max_chars:
            chunks.append(cur)
            cur = s
        else:
            cur = cand
    if cur:
        chunks.append(cur)
    return chunks


def cost_usd(usage, prices):
    total = 0.0
    for u in usage:
        pin, pout = prices[u["model"]]
        total += u["in"] * pin / 1e6 + u["out"] * pout / 1e6
    return round(total, 6)
