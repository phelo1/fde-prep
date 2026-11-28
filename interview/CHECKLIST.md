# Requirement → evidence checklist

Each line of the Anthropic FDE posting (London, https://job-boards.greenhouse.io/anthropic/jobs/5423029008, read 2026-11-28; full text in [JOB_POSTING.md](JOB_POSTING.md)) mapped to evidence in the public repos and to the prep material that rehearses it.

Repos: [gb-carbon-forecast](https://github.com/phelo1/gb-carbon-forecast) (GCF) · [irish-divorce-guidance-agents](https://github.com/phelo1/irish-divorce-guidance-agents) (IDG) · [fde-prep](https://github.com/phelo1/fde-prep) (this repo).

Status: ✅ evidence exists and is public · 🟡 partial, or rehearsal only · ⬜ gap, needs the user (real-world experience or a course).

## Responsibilities

| ID | Requirement (short) | Evidence | Prep | Status |
|---|---|---|---|---|
| R1 | Build production apps with Claude in customer systems | IDG: orchestrator + agents with LLM drafting behind `IDG_LLM_BASE_URL`, offline by default. GCF: production-style scheduled pipeline (GitHub Actions, twice-daily publish). Neither yet runs on Claude in a customer's system | [agent-orchestration.md](system-design/agent-orchestration.md) designs 1-3 | 🟡 next: run IDG's drafter and an LLM-judge reviewer on Claude and publish the eval |
| R2 | Deliver MCP servers, sub-agents, agent skills | IDG: researcher as an MCP server (`search_law`, `get_passage`, `cite`, real stdio round trip tested, ADR-0002); sub-agent pipeline (intake, drafter, reviewer). GCF: single-job agents with typed contracts | [irish-divorce-agents.md](system-design/irish-divorce-agents.md); practice days 10-12 (tool registry, agent loop, parallel tool calls) | 🟡 add: an agent skill (e.g. "citation-grounded review") and a GCF MCP server (`get_forecast`) |
| R3 | White-glove deployment support in enterprises | Rollout plans (shadow → assist → auto, kill switch) in all three worked designs | [customer-scenarios.md](customer-scenarios.md) 3, 4, 6, 11 | ⬜ real enterprise deployment experience: user to supply in [star-stories.md](star-stories.md) |
| R4 | Codify repeatable patterns, feed back to Product/Eng | 11 ADRs across GCF (4) and IDG (7); "pattern to feed back" in each worked design; GCF point-in-time + own-baseline-archive pattern | [agent-orchestration.md](system-design/agent-orchestration.md) | ✅ |
| R5 | Keep current on LLM capabilities and stacks | [LEARNING_PLAN.md](../LEARNING_PLAN.md): 10 Anthropic Academy courses in order (API, MCP basic + advanced, Claude Code, subagents, skills, Enterprise deployment) | course log in LEARNING_PLAN.md | 🟡 courses are the user's part; log each one |
| R6 | Long-term customer relationships, spot new opportunities | Scenario 12 (expansion), 5 (ROI) | [customer-scenarios.md](customer-scenarios.md) | ⬜ user's real examples, STAR story 4 or 6 |
| R7 | Travel 25-50% | n/a | Answer on the application form | ⬜ user decision |
| R8 | Champion Anthropic's mission | IDG safety design (not legal advice, withhold on failure, no judge profiling, no judgment text republished, measured weak spots published); GCF honest baselines and published band coverage | STAR story 8; "Why Anthropic?" draft in star-stories.md | 🟡 write the "Why Anthropic?" answer |

## Qualifications

| ID | Requirement (short) | Evidence | Prep | Status |
|---|---|---|---|---|
| Q1 | 4+ years technical customer-facing, or SWE with consulting/product; ex-founders welcome | Electrical engineering background, many projects built, AI-agent team management (user's own history) | STAR stories 1-6 (templates to fill) | ⬜ user to fill real employers, dates, numbers; position as builder/founder-type if customer-facing years are short |
| Q2 | Production LLM experience: prompt engineering, agent development, eval frameworks, deployment at scale | IDG: 4 eval suites (law-QA recall@5 0.667 with 0/273 hallucinated citations and 0 leakage; faithfulness 240/240; reviewer 552/553 seeded with 0/60 false positives, and 0-23% on the paraphrase hard set; intake recall 87.2%). GCF: rolling-origin backtest, MAE 21.5 vs persistence 38.7 (44% skill), window regret 7.4 vs 19.7, conformal bands 75% coverage vs 51% raw | Practice days 10-15 (agent loops, structured output, eval scorers, bootstrap CI, regression gate) | 🟡 strong on evals and agents; "at scale" and "production with real users" are gaps to address honestly |
| Q3 | Strong Python (plus TS/Java ideally), shipped production apps | Both repos are Python with tests and CI; GCF runs unattended on schedules. fde-prep: 15 practice days, 64 tests green, stdlib only | [practice/](../practice) days 01-15 | 🟡 add a small TypeScript piece (e.g. an MCP client or a page reading GCF's `latest.json`) |
| Q4 | High agency, navigates ambiguity | Both repos self-directed end to end, decisions recorded as ADRs; GCF caught the NESO baseline trap; IDG cut outcome prediction after measuring it | STAR stories 4, 7, 8; scenarios 2, 9 | ✅ (plus user's real stories) |
| Q5 | Cross-org cooperation, competing priorities, integrity | IDG data-rights choices (Courts Service re-use terms, robots respected, no judgment text) | STAR story 6; scenarios 1, 7 | 🟡 needs the user's real example |
| Q6 | Passion for safe, beneficial AI | IDG guardrails and bounded autonomy; GCF helps shift load to cleaner electricity; both publish their weak numbers | STAR stories 7, 8 | ✅ |
| Q7 | Discovery with customers; explain technical concepts; low ego | Plain-English READMEs with "known limits" sections; discovery question lists in each worked design | [customer-scenarios.md](customer-scenarios.md) all 12; system-design Q&A sections | 🟡 rehearse out loud; do mock interviews |
| Q8 | FS / healthcare / life sciences / enterprise vertical (plus) | IDG is legal (regulated, high-stakes); GCF is energy | Design 2 (legal), design 3 (insurance) | 🟡 user's own sector experience, if any |
| Q9 | Enterprise IT / AI deployment patterns (plus) | MCP, permission passthrough, residency, idempotent writes, circuit breakers, rate limiting covered in designs and practice days 06-09 | [agent-orchestration.md](system-design/agent-orchestration.md); practice days 06-09 | 🟡 Academy course 9 (Deploying Claude Enterprise) |

## Interview-loop readiness

| Round | Material | Status |
|---|---|---|
| Live coding (Python) | [practice/](../practice) day01-day15: data wrangling, API clients, agent tool loops, eval scorers | drafted; weeks 7-8 are timed mocks with no notes |
| System design | [system-design/](system-design): GCF, IDG, 3 generic FDE designs, each with likely questions | drafted; rehearse each as a 10-minute whiteboard talk |
| Behavioural | [star-stories.md](star-stories.md): 8 stories (6 templates to fill, 2 filled from the repos) | templates drafted; user fills specifics |
| Customer / role-play | [customer-scenarios.md](customer-scenarios.md): 12 drills | drafted; practise with a partner and log them |
