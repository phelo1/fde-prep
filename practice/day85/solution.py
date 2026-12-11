def run_batches(items, call, max_per_window, window_s, now):
    results, waits, stamps = [], [], []
    t = now()
    for it in items:
        stamps = [s for s in stamps if t - s < window_s]
        if len(stamps) >= max_per_window:
            wait = window_s - (t - stamps[0])
            waits.append(wait)
            t += wait
            stamps = [s for s in stamps if t - s < window_s]
        stamps.append(t)
        results.append(call(it))
    return results, waits


def retry_failed(results, call, max_tries):
    out = list(results)
    for _ in range(max_tries - 1):
        for i, (st, v) in enumerate(out):
            if st == "err":
                out[i] = call(v)
    return out


def summarize(results):
    ok = sum(1 for s, _ in results if s == "ok")
    n = len(results)
    return {"ok": ok, "err": n - ok, "ok_rate": ok / n if n else 0.0}
