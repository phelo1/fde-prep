# System design: GB Carbon Forecast

Repo: https://github.com/phelo1/gb-carbon-forecast · Sources for every number here: the repo's `README.md`, `docs/decisions/0001-0004`, `docs/eval-plan.md`, `reports/backtest-2026-11-27.md`, `reports/uncertainty-2026-11-28.md`.

Use this as a 10-minute walkthrough at a whiteboard, then the Q&A at the end. Maps to R1, R2, R4, Q2, Q3 in [../JOB_POSTING.md](../JOB_POSTING.md).

---

## 1. Problem (say this in 30 seconds)

"When should I run a heavy, flexible load (EV charge, heat pump boost, a batch job) in the next 24 hours so it uses the cleanest, and ideally cheapest, electricity in Great Britain?"

- **User outcome:** a window ("charge 01:30 to 05:30, about 77 gCO2/kWh, about 27.5p/kWh"), not a chart.
- **Target:** national half-hourly carbon intensity (gCO2/kWh), forecast for the next 48 half-hours, issued hourly; horizon of record 24 h.
- **Why GB:** NESO publishes actuals *and* its own carbon forecast; Elexon publishes fuel mix, wind and demand forecasts with every revision; Octopus publishes Agile half-hourly retail prices. All free, keyless. That gives a real baseline to beat (ADR-0001). Ireland was considered first and dropped: harder data, no public forecast to benchmark against.

**Requirements I wrote down before building**

| Kind | Requirement |
|---|---|
| Functional | Cleanest 2h/4h/8h window in the next 24h; a clean-and-cheap variant priced on Agile per DNO region; machine-readable output |
| Accuracy | Beat 24h persistence on every horizon bucket; eventually match or beat NESO's own 24h-ahead forecast at 12-24h, or beat it on window regret |
| Honesty | No input may be something you could not have known at issue time (point-in-time) |
| Ops | Free to run, no servers, survives any single data source failing, retrains itself |
| Explainability | One model I can explain in an interview; uncertainty shown, with its *measured* coverage |

## 2. Architecture

```
            Orchestration today = GitHub Actions + scripts (snapshot hourly, forecast 04:30 & 16:30 UTC)
                                              │
   ┌──────────────────── Collector agents (one per source, failures isolated) ───────────────────┐
   │ Carbon Intensity API │ Elexon Insights (FUELHH, WINDFOR, NDF, MID) │ NESO Portal │ Open-Meteo │ Octopus Agile │
   └──────────┬───────────────────────────────────────────────────────────────────────────────────┘
              ▼
   NESO snapshot job (hourly, committed to git) ─► our own archive of NESO forecast vintages
              ▼
   Feature builder: long table, one row per (issue hour T, target half-hour ts), as-of joins only
              ▼
   Forecaster: LightGBM, L1, residual on last observation ─► conformal P10-P90 bands
              ▼                                   ▲
   Recommender: cleanest + balanced windows        │  Backtest/eval agent: rolling origin, MAE by horizon,
              ▼                                   │  window regret, coverage, interval score
   forecast/latest.md + latest.json (committed) ◄─┘
```

| Component | One job | Contract | Where |
|---|---|---|---|
| Collectors (5) | Pull one source into UTC rows | `rows: list[dict]` with `ts_utc`; raise `SourceError`, never crash the run | `src/gbcarbon/collectors/`, `scripts/collect.py` |
| HTTP helper | Retries with backoff; 4xx (except 429) fails fast | `get_json(url) -> dict \| list` or `SourceError` | `src/gbcarbon/http.py` |
| NESO snapshotter | Save NESO's live 48h forecast with its issue time | `data/snapshots/neso_fw48h/<YYYY-MM>.csv` | `scripts/snapshot_neso.py`, `snapshot.yml` |
| Feature builder | Point-in-time training table | `Vintages.as_of(ts, T)`; lags only if `<= T` | `src/gbcarbon/features.py` |
| Forecaster | Point forecast + 80% band | `fit(df)`, `predict(df)`; `QuantileBands` | `src/gbcarbon/agents/forecaster.py` |
| Backtest/eval | Score on identical timestamps vs baselines | dated markdown report | `scripts/backtest*.py`, `agents/backtest.py` |
| Recommender | Best contiguous window, carbon or 0.7 carbon / 0.3 price | `best_window(slots, hours)` | `agents/recommender.py` |
| Publisher | Twice-daily retrain + publish | `forecast/latest.{md,json}` | `scripts/forecast_now.py`, `forecast.yml` |

**Be precise about "agents".** In this repo the agents are deterministic components with one job and a typed contract, orchestrated by GitHub Actions. There is no LLM in the forecasting loop, on purpose: a gradient-boosted model is cheaper, more accurate and more auditable for a numeric time series. The agent *pattern* (single responsibility, isolated failures, an eval agent that gates claims) is what transfers to Claude deployments. The natural place for Claude is the layer above: an explainer that turns `latest.json` into "why tonight is cleaner than usual", and an MCP server exposing `get_forecast(region, hours)` so a home-energy assistant can call it (see section 7).

## 3. Point-in-time features (the part most people get wrong)

Two leakage traps found on day one (ADR-0002, `docs/eval-plan.md`):

1. **NESO's history endpoint** returns the *final, near-time* forecast for each half-hour. Its 30-day MAE is 7.1 gCO2/kWh. That looks like an impossible bar, but it is not what NESO predicted 24 h ahead, and NESO does not publish older vintages. **Fix:** snapshot NESO's live 48h forecast every hour into git, so the fair baseline is "NESO's forecast for `ts` issued at `ts - h`". The head-to-head needs about 60 days of snapshots (started 2026-11-27), so it is *not claimed yet*.
2. **Elexon forecasts are revised many times a day.** Joining the latest revision onto a past target leaks the future. **Fix:** backfill every published version (`publishTime`) and join with `as_of(ts, T)` = latest value published at or before issue time `T`.

Also: Open-Meteo *archive* is observed weather, not a forecast, so it is excluded from honest features and allowed only in a clearly labelled "perfect weather" ablation. All times stored UTC; settlement periods are presentation only (DST makes them a classic off-by-one source).

Table shape: one row per (issue hour, target half-hour), 48 targets per issue, `horizon_h` as a feature. 90 days of it trains the current model.

## 4. Model

- **LightGBM, L1 loss, target = `y - ci_last_obs`** (change from the last observed half-hour). Residual targets transfer across seasons and degrade towards persistence rather than nonsense.
- **Features:** horizon, hour/day-of-week (plus sin/cos), last observation, 24h and 7d lags, Elexon wind and demand forecasts *as published at T*, forecast wind share. Top split counts: last obs, 24h lag, 7d lag, wind forecast, demand forecast.
- **Retrain every run on the last 45 days** instead of shipping a pickled model: no registry, no train/serve skew, seasonal drift tracked automatically; costs about a minute of CI (ADR-0003).

## 5. Evals vs baselines

Rolling-origin backtest: train on everything before day d, forecast day d, step a day. 63 test days (2026-09-26 to 2026-11-27), 1,508 hourly issues, 71,808 scored half-hours, all models on identical timestamps.

| Model | MAE 0-6h | 6-12h | 12-24h | All | 4h-window regret | Picked the true best block |
|---|---|---|---|---|---|---|
| **Forecaster v1** | **18.5** | **21.5** | **23.0** | **21.5** | **7.4** | **25%** |
| Persistence 24h | 38.7 | 38.7 | 38.7 | 38.7 | 19.7 | 16% |
| Last observation | 21.8 | 36.2 | 41.6 | 35.3 | 35.7 | 13% |

- **Skill vs 24h persistence: 44%** (1 - 21.5/38.7).
- **Window regret** is the user metric: for each issue, pick the cleanest 4h block by forecast; regret = how much dirtier it really was than the truly best block. Following the model lands within 7.4 gCO2/kWh of the best block, vs 19.7 for yesterday's pattern. MAE tells you the model is good; regret tells you the *decision* is good. They can disagree: a model can have low MAE and still mis-rank the troughs.

**Uncertainty (ADR-0004, `reports/uncertainty-2026-11-28.md`):** target an 80% band (P10-P90).

| Band | Coverage (target 80%) | Mean width | Interval score |
|---|---|---|---|
| Raw LightGBM quantile | 50.9% | 38.4 | 113.1 |
| **Conformalized (CQR), 7-day calibration** | **75.3%** | 68.7 | **102.3** |
| CQR, 14-day calibration | 74.6% | 69.9 | 104.9 |

- Raw quantile bands miss half the time; shipping them would have been worse than shipping none.
- CQR (Romano, Patterson, Candès 2019) widens per horizon bucket using the latest held-back week. Best interval score, so a *better* band, not just a wider one.
- It still under-covers by about 5 points, and coverage by week swings from 34.6% (week of 23 Nov) to 87.4%. Conformal assumes the calibration week resembles the test week; GB weather regimes break that. 7 vs 14 days barely matters, so "more data" is not the fix. The live forecast labels the band with the measured 75%, not a promised 80%.

## 6. Tradeoffs I made (and would defend)

| Decision | Alternative | Why |
|---|---|---|
| LightGBM | Deep model (TFT, N-BEATS), or an LLM | Seconds to train, retrains every run in free CI, explainable; 90 days of data does not justify a deep model |
| Retrain every run | Model registry + scheduled retrain | Removes train/serve skew and a whole service; the cost is a minute of CI |
| CSV in git, GitHub Actions as orchestrator | Database + Airflow/Dagster | Zero cost, auditable history, nothing to host. Move to Parquet + DuckDB past about a year of history (ADR-0001) |
| Stdlib-only collectors | requests/httpx | Run anywhere with no install step |
| National target | Regional (14 DNO regions) | National has the baseline to beat; regional is a later layer. Prices are already regional |
| Persistence as current headline baseline | Wait for NESO head-to-head | Honest: the fair NESO comparison needs 60 days of our own snapshots, so it is not claimed |
| Agile retail price | Wholesale MID | Means something to a household; MID stays as an analysis signal |
| Weighted 0.7/0.3 carbon/price | Pareto front | Simple and explainable; bands tell the user when the choice is close |

## 7. What I'd do next

1. **Open-Meteo forecast features + ablation** (wind at 100 m, solar radiation, temperature). Wind drives most GB variance; this should help both MAE and regime-dependent band coverage.
2. **Adaptive conformal inference**: update the widening online from each day's misses; the coverage-by-week table is its regression test.
3. **NESO head-to-head at about 60 days**, including the blend "NESO forecast + our residual model", which the eval plan names as the likely winner.
4. **Regression gate in CI**: the backtest fails the build if MAE or regret gets worse than the last committed report.
5. **Claude layer**: an MCP server (`get_forecast`, `best_window`) and a short natural-language explanation grounded only in `latest.json`, evaluated for numeric faithfulness (every number in the text must appear in the JSON).
6. **Regional forecasts** and a Home Assistant / smart-charger integration reading `latest.json`.

## 8. Likely interviewer questions, with model answers

**Q: Where is the AI? This is a LightGBM model.**
A: Right tool for the job. A numeric 24h time series with 90 days of history is a gradient-boosting problem; an LLM would be slower, costlier and less accurate. What I took from agent design is the structure: single-responsibility components with typed contracts, isolated failures, and an eval agent that has to sign off before any claim goes in the README. Where Claude adds value is the interface: answering "should I charge tonight?" by calling the forecast as an MCP tool and explaining it, with a faithfulness check on the numbers. At a customer I'd make the same call: use the LLM where language and judgement are the bottleneck, not where a regression already works.

**Q: How do you know you didn't leak the future?**
A: Every row is (issue time T, target ts). Lags are only taken at or before T; Elexon forecasts are joined as-of their publish time, not the latest revision; Open-Meteo archive is excluded from honest features. The backtest is rolling-origin: the model for day d never sees day d. And I caught the biggest trap explicitly: NESO's history endpoint is the near-time forecast, so I built my own vintage archive rather than compare against it.

**Q: Why is 44% skill vs persistence meaningful? Persistence is a weak baseline.**
A: It is a floor, not the bar, and I say so. The bar is NESO's 24h-ahead forecast, which I can only score fairly once about 60 days of snapshots exist. Until then I report persistence and last-observation on identical timestamps and don't claim to beat NESO. I'd rather show an honest partial result than an impressive unfair one.

**Q: Why window regret and not just MAE?**
A: Because the user acts on the ranking of windows, not the level. A model that is 10 g off everywhere still picks the right window; one that misses the trough by an hour can have decent MAE and a bad pick. Regret measures the decision directly, in the user's units.

**Q: Your bands cover 75% not 80%. Isn't that a failure?**
A: It's a measured shortfall I publish, against raw quantiles at 51%. I diagnosed it: coverage is regime-dependent (35% in one stormy week), calibration length doesn't help, so the fix is regime-aware features and adaptive conformal. In a customer setting, labelling the band with its real coverage is the trust-building move.

**Q: What breaks in production?**
A: A source goes down (collector raises `SourceError`, the run degrades and reports, never dies); Open-Meteo rate-limits shared IPs (seen on 2026-11-27; cache or stagger); DST edges (everything is UTC); Agile prices only published around 16:00 UK, so the 16:30 UTC run exists to pick them up; two Actions racing to push (concurrency groups plus pull-rebase retry).

**Q: How would you scale this to every European grid?**
A: Collectors become per-country plugins behind the same contract; storage moves to Parquet + DuckDB or a warehouse; one model per zone retrained in parallel; the eval agent's report becomes a per-zone table and a CI gate. The hard part is not compute, it's finding a fair baseline per country, which is why I picked GB first.

**Q: If a customer wanted this inside their EV-charging product, what would you ask first?**
A: What decision they automate (start time only, or power level too), their tolerance for a wrong pick, regional vs national, which tariff their users are on, latency (twice daily is fine for scheduling, not for real-time balancing), and how they'll measure success: I'd propose regret in gCO2 and pence per charge, measured on their real sessions in a shadow period before switching anything on.

**Q: What would you do differently with hindsight?**
A: Check, before choosing a baseline, whether its history actually exists. I found on day one that NESO keeps no forecast vintages and started snapshotting immediately, but the 60-day wait for a fair head-to-head was then unavoidable. The general lesson for deployments: instrument the baseline before the build, because baseline history you didn't record is gone.
