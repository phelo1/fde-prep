# STAR story templates

Eight stories for behavioural rounds, each mapped to requirements in [JOB_POSTING.md](JOB_POSTING.md).

**How to use this file.** Stories 1-6 are templates from my background: the shape and the strong lines are drafted, but every `[[FILL: ...]]` must be replaced with real specifics (employer or context, dates, team size, numbers). Do not invent any of them; if a number isn't known, say "roughly" or describe it qualitatively. Stories 7 and 8 are about the two public portfolio repos and are filled in from them; check they still match the repos before an interview.

Rules for telling them:
- 2 minutes each: Situation 15 s, Task 15 s, Action 60 s (most of the time, "I" not "we"), Result 20 s, Reflection 10 s.
- Every result needs a number or a concrete observable change. Every story needs one thing you'd do differently.
- Practise each out loud, timed, at least twice. Record one and listen back.

| # | Story | Main requirements |
|---|---|---|
| 1 | Engineering judgement under real constraints (electrical engineering) | Q3, Q4 |
| 2 | Debugging a hard fault systematically | Q3, Q4 |
| 3 | Learning programming to unblock a project | Q3, R5 |
| 4 | Turning a vague request into a shipped thing (discovery) | Q4, Q7, R1 |
| 5 | Managing a team of AI agents to deliver | Q2, R2, R4 |
| 6 | Conflict / competing priorities handled with integrity | Q5, Q7 |
| 7 | GB Carbon Forecast: honest evaluation over impressive numbers | Q2, Q3, Q6 |
| 8 | Irish divorce agents: safety-first design in a sensitive domain | Q2, Q6, R2 |

---

## 1. Engineering judgement under real constraints

- **Situation:** As an electrical engineer at [[FILL: employer/context]] in [[FILL: year]], I was responsible for [[FILL: system, e.g. a power distribution design / control panel / embedded board]] with a constraint of [[FILL: budget, safety standard, deadline, space]].
- **Task:** Deliver [[FILL: what]] that met [[FILL: spec/standard]] by [[FILL: date]].
- **Action:** I [[FILL: how you gathered requirements]], compared [[FILL: options considered]], and chose [[FILL: option]] because [[FILL: the tradeoff: cost vs reliability vs time]]. I validated it by [[FILL: calculation, simulation, test]] before committing.
- **Result:** [[FILL: measurable outcome: passed inspection first time, cost saved, uptime, delivery date met]].
- **Reflection:** [[FILL: one thing you'd do differently]].
- **FDE bridge line:** "Customer deployments are the same discipline: requirements, explicit tradeoffs, and test before you trust."

## 2. Debugging a hard fault systematically

- **Situation:** [[FILL: an intermittent fault, a failing circuit, a production issue, a broken build]] at [[FILL: context, year]], affecting [[FILL: who/what]].
- **Task:** Find the root cause without [[FILL: constraint, e.g. shutting down the line / more budget]].
- **Action:** I reproduced it by [[FILL: how]], split the system in half to localise it ([[FILL: what you isolated]]), changed one variable at a time, and kept a written log. The root cause was [[FILL: cause]]. I fixed it with [[FILL: fix]] and added [[FILL: test/monitor/check]] so it couldn't recur silently.
- **Result:** [[FILL: downtime avoided, recurrence rate, time to fix]].
- **Reflection:** [[FILL]].
- **FDE bridge line:** "This is how I'd debug an agent in production: reproduce from the trace, bisect the pipeline, add the case to the eval set."

## 3. Learning programming to unblock a project

- **Situation:** On [[FILL: project]], progress depended on [[FILL: automating X / analysing data / talking to a device]] and I had only basic programming.
- **Task:** Get it working myself rather than wait for [[FILL: who]].
- **Action:** I learned [[FILL: language/tools]] by [[FILL: method]], built [[FILL: the script/tool]], and checked it against [[FILL: known-good results]].
- **Result:** [[FILL: time saved per week, errors removed, what it enabled]].
- **Reflection:** I now write the tests first; that habit is visible in the fde-prep practice repo (stdlib Python, test-first, CI green).
- **FDE bridge line:** "I pick up the stack the customer has, fast, and verify before I ship."

## 4. Turning a vague request into a shipped thing

- **Situation:** [[FILL: someone (client, manager, user) asked for something loosely defined, e.g. "make this faster" / "we need a dashboard"]] at [[FILL: context, year]].
- **Task:** Work out what they actually needed and deliver it.
- **Action:** I asked [[FILL: 3-4 discovery questions you used: who uses it, what decision it supports, what good looks like]], wrote a one-page scope with what was out, built [[FILL: smallest version]] in [[FILL: time]], and showed it early to get corrections.
- **Result:** [[FILL: adopted by N people, replaced process X, measurable change]].
- **Reflection:** [[FILL]].
- **FDE bridge line:** "Discovery is the job. The first thing I ship is the scope document."

## 5. Managing a team of AI agents to deliver

- **Situation:** I've built many projects by directing teams of AI agents: [[FILL: pick one concrete project and when]]. The challenge was [[FILL: coordination, quality drift, agents overwriting each other's work, hallucinated results]].
- **Task:** Get reliable, verifiable output without doing every step by hand.
- **Action:** I gave each agent one job and a written brief, kept a single progress tracker as the source of truth, required every claim to come with evidence (tests passing, a report file, a link), and made one agent the only writer to a shared repo at a time. When an agent produced [[FILL: a specific failure you saw]], I [[FILL: how you caught and fixed it]].
- **Result:** [[FILL: what shipped, how fast, how many agents]]. Two examples are public: gb-carbon-forecast (six phases with ADRs and CI) and irish-divorce-guidance-agents (orchestrator, MCP researcher, reviewer, evals).
- **Reflection:** Agent teams fail like human teams: unclear ownership and unverified "done". The fix is the same: single owners, evidence, and a tracker.
- **FDE bridge line:** "That's the operating model I'd bring to a customer: sub-agents with clear contracts, evals as the definition of done, and a repeatable pattern written down for the next deployment."

## 6. Conflict or competing priorities, handled with integrity

- **Situation:** [[FILL: two stakeholders wanted different things / a deadline vs a quality or safety concern]] at [[FILL: context, year]].
- **Task:** Reach a decision both could live with without cutting a corner that mattered.
- **Action:** I [[FILL: met each separately to understand the real constraint]], put the options and their risks in writing, proposed [[FILL: the compromise, e.g. phased delivery, a reduced scope]], and was explicit about what I would not sign off on: [[FILL]].
- **Result:** [[FILL: outcome; relationship after]].
- **Reflection:** [[FILL]].
- **FDE bridge line:** "At a customer, integrity means telling a VP the eval isn't there yet, with the plan to get it there."

---

## 7. GB Carbon Forecast: honest evaluation over impressive numbers (filled from the repo)

- **Situation:** I wanted a portfolio project that forecasts something real and is scored honestly. Great Britain publishes free grid data, including NESO's own carbon-intensity forecast, so there is a genuine baseline to beat. (Built November 2026; https://github.com/phelo1/gb-carbon-forecast.)
- **Task:** Forecast GB carbon intensity 24 h ahead and recommend the cleanest, cheapest windows for heavy loads, without fooling myself.
- **Action:**
  - Found on day one that NESO's history endpoint returns its near-time forecast (MAE 7.1), not its day-ahead one, so comparing against it would be meaningless. Built an hourly GitHub Action that snapshots NESO's live forecast into git to create a fair baseline archive.
  - Built a point-in-time feature table (as-of joins on Elexon forecast vintages) so no feature uses information published after the issue time.
  - Trained a LightGBM residual model retrained every run, scored with a rolling-origin backtest on 63 days and a user-facing "window regret" metric.
  - When raw quantile bands covered only 51% against an 80% target, I added conformal calibration and published the measured 75% instead of the promised 80%.
- **Result:** MAE 21.5 vs 38.7 for 24h persistence (44% skill); 4h-window regret 7.4 vs 19.7 gCO2/kWh; live forecast published twice daily by GitHub Actions; four ADRs.
- **Reflection:** I don't yet claim to beat NESO's day-ahead forecast; that needs about 60 days of snapshots. I'd rather show an honest partial result. Next: weather-forecast features and adaptive conformal for the weeks where coverage drops.
- **Why it matters for FDE:** customers trust you when your numbers survive scrutiny. The baseline trap I caught is the kind I'd look for in a customer's own success metrics.

## 8. Irish divorce agents: safety-first design in a sensitive domain (filled from the repo)

- **Situation:** Irish family law is a high-stakes domain where chatbots invent citations. I'd built a retrieval library over Irish statutes, court rules and 549 published judgments, and wanted a multi-agent pipeline people could actually verify. (Public 2026-11-28; https://github.com/phelo1/irish-divorce-guidance-agents.)
- **Task:** Answer family-law questions with checkable citations and draft the new Form 37A Affidavit of Means, without giving legal advice, inventing values or republishing judgment text.
- **Action:**
  - Designed an orchestrator, a researcher exposed as an MCP server (`search_law`, `get_passage`, `cite`), a Form 37A intake drafter that asks for missing fields instead of guessing, and a reviewer that checks every claim against its cited passage.
  - Bounded the loop: one send-back, then withhold.
  - Built evals for each part, with a leakage control (split by dispute, TEST judgments removed from the index).
  - Measured an earlier outcome-prediction idea, found it didn't beat a constant baseline, and cut it.
- **Result:** law-QA recall@5 0.667 with 0/273 hallucinated citations and 0 leakage; reviewer catches 552/553 seeded defects with 0/60 false positives; intake field recall 87.2%. And a clearly reported weakness: the rules catch only 0-23% of paraphrased advice.
- **Reflection:** The weak number is the most useful one: it tells me exactly where an LLM judge earns its cost. I'd write a held-out question set before any more tuning.
- **Why it matters for FDE:** it's the shape of a regulated-industry deployment: grounded answers, a reviewer in code, bounded autonomy, data-rights constraints respected, and evals that tell the truth.

---

## Quick answers to have ready (fill in)

- **"Tell me about yourself" (60 s):** electrical engineer by training [[FILL: years, sectors]] → built many projects, increasingly by orchestrating AI agents → two public repos that show eval-first agent systems → want to do this with customers at Anthropic because [[FILL: your real reason]].
- **"Why Anthropic?"** (200-400 words on the form): [[FILL: personal, specific; mission and safety, Claude's behaviour as a builder, the FDE motion of shaping deployments]].
- **"Biggest weakness":** [[FILL: real one + what you do about it]].
- **"A time you failed":** candidate: the outcome estimator that didn't beat a constant baseline, and the decision to drop it (story 8).
