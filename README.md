# FDE prep

Public prep log for an Anthropic **Forward Deployed Engineer** application: a learning plan, daily live-coding practice, system-design write-ups of my portfolio projects, behavioural and customer-scenario drills, and a requirement-by-requirement evidence checklist. Everything is based on the live posting: [Forward Deployed Engineer, London](https://job-boards.greenhouse.io/anthropic/jobs/5423029008).

Portfolio:
- [gb-carbon-forecast](https://github.com/phelo1/gb-carbon-forecast): multi-agent pipeline that forecasts GB grid carbon intensity 24h ahead and recommends clean, cheap load windows. Scored against real baselines, published twice daily by GitHub Actions.
- [irish-divorce-guidance-agents](https://github.com/phelo1/irish-divorce-guidance-agents) (flagship): orchestrator + MCP legal researcher + Form 37A intake drafter + reviewer, with citation-faithfulness, leakage and reviewer catch-rate evals. Not legal advice.

## Layout

```
LEARNING_PLAN.md                        course order (Anthropic Academy) + weekly Python plan + log
practice/README.md                      index of every practice day
practice/dayNN/                         one folder per session: problem.md, solution.py, test_solution.py (day01-day15)
interview/JOB_POSTING.md                the posting's responsibilities (R1-R8) and requirements (Q1-Q9), quoted
interview/CHECKLIST.md                  each requirement -> evidence in the repos -> prep material, with gaps marked
interview/system-design/
  gb-carbon-forecast.md                 walkthrough of the forecasting pipeline, evals, tradeoffs, likely Q&A
  irish-divorce-agents.md               walkthrough of the flagship multi-agent system, evals, tradeoffs, likely Q&A
  agent-orchestration.md                FDE design framework + 3 worked designs (support, contract review, claims intake)
interview/star-stories.md               8 behavioural stories (templates marked [[FILL]] + 2 from the repos)
interview/customer-scenarios.md         12 customer role-play drills with what good looks like
```

## Practice format

Each problem is something an FDE actually writes in week one at a customer: parsing messy logs, calling a flaky API safely, scoring an agent's output, slicing time series. Rules I hold myself to:

1. 45 minutes, talk out loud, stdlib only unless the problem says otherwise.
2. Write the test cases **before** the solution, including the nasty edge case.
3. After: note what I'd do differently with another hour (in `problem.md`).

```bash
pip install pytest && python -m pytest practice
```
