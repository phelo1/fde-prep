# Day 35 (session state and token windows)
1. `trim_history(msgs, max_tokens, count)`: keep the newest messages whose summed count(m) fits max_tokens; always keep msgs[0] (system) if present; preserve order.
2. `diff_dicts(a, b)`: return {"added": keys only in b, "removed": keys only in a, "changed": {k: (old,new)}}.
3. `retry_after_seconds(header, now)`: header is seconds ("30") or an HTTP-date; return non-negative float seconds, None if unparsable.
Retro: note what you looked up.
