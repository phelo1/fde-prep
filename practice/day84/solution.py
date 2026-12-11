def run_agent(model, tools, task, max_steps=5):
    messages = [{"role": "user", "content": task}]
    steps = 0
    while steps < max_steps:
        steps += 1
        out = model(messages)
        if "final" in out:
            return {"answer": out["final"], "steps": steps, "messages": messages}
        name, args = out["tool"], out.get("args", {})
        fn = tools.get(name)
        if fn is None:
            result = "ERROR: unknown tool"
        else:
            result = None
            for attempt in range(2):
                try:
                    result = fn(**args)
                    break
                except Exception as e:  # noqa: BLE001
                    result = f"ERROR: {e}"
        messages.append({"role": "tool", "name": name, "content": result})
    return {"answer": None, "steps": steps, "messages": messages}
