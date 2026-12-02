def dispatch(calls, tools):
    out = []
    for c in calls:
        f = tools.get(c.get("name"))
        if f is None:
            out.append({"ok": False, "error": f"unknown tool: {c.get('name')}"})
            continue
        try:
            out.append({"ok": True, "result": f(**c.get("input", {}))})
        except Exception as e:
            out.append({"ok": False, "error": str(e)})
    return out


def pass_at_k(results, k):
    if not results:
        return 0.0
    return sum(any(r[:k]) for r in results) / len(results)


def flaky_tasks(results):
    return [i for i, r in enumerate(results) if any(r) and not all(r)]
