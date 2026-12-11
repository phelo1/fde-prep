# Day 84: 45-minute timed mock (agent tool loop)
Do this with no notes and a timer. Talk out loud as if the interviewer were there.

`run_agent(model, tools, task, max_steps=5)`:
- `model(messages)` returns either `{"tool": name, "args": {...}}` or `{"final": text}`.
- `tools` maps name -> callable. Append each tool result to messages as `{"role": "tool", "name": name, "content": result}`.
- A tool that raises is retried once; if it fails again, the error text is fed back to the model (`"ERROR: ..."`) and the loop continues.
- An unknown tool name is fed back as `"ERROR: unknown tool"`.
- Return `{"answer": text, "steps": n, "messages": [...]}`; if `max_steps` is reached with no final, return answer `None`.

Retro: what would you log in production? Where would you add a token budget and a timeout?
