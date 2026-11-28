# FDE prep

Public prep log for an Anthropic **Forward Deployed Engineer** application: a learning plan, daily live-coding practice, and (soon) system-design write-ups of my portfolio projects.

Portfolio:
- [gb-carbon-forecast](https://github.com/phelo1/gb-carbon-forecast): multi-agent pipeline that forecasts GB grid carbon intensity 24h ahead and recommends clean, cheap load windows. Scored against real baselines, published twice daily by GitHub Actions.
- irish-divorce-guidance-agents (flagship, in progress): orchestrator + MCP legal researcher + intake drafter + reviewer, with citation-faithfulness evals.

## Layout

```
LEARNING_PLAN.md        course order (Anthropic Academy) + weekly Python plan
practice/dayNN/         one folder per session: problem.md, solution.py, test_solution.py
```

## Practice format

Each problem is something an FDE actually writes in week one at a customer: parsing messy logs, calling a flaky API safely, scoring an agent's output, slicing time series. Rules I hold myself to:

1. 45 minutes, talk out loud, stdlib only unless the problem says otherwise.
2. Write the test cases **before** the solution, including the nasty edge case.
3. After: note what I'd do differently with another hour (in `problem.md`).

```bash
pip install pytest && python -m pytest practice
```
