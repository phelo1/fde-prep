# Customer-facing scenario drills

Twelve role-play drills for the customer round. Maps to R1, R3, R6, Q4, Q5, Q7 in [JOB_POSTING.md](JOB_POSTING.md).

**How to drill:** have someone (or Claude) play the customer using the "They say" line and push back twice. Answer out loud in under 2 minutes. Then compare against "What good looks like" and the red flags. Scenarios are fictional practice; facts about Anthropic's contractual or security terms must be confirmed with Anthropic's own documentation or team, never improvised in front of a customer.

The shape that works for almost all of them: **acknowledge → ask → reframe with evidence → propose a concrete next step with an owner and a date.**

---

### 1. The difficult stakeholder: "AI is a fad"
**Setting:** Kick-off with a bank's operations director who was not consulted on the project.
**They say:** "I've seen three AI pilots die here. My team will end up cleaning up after your bot."
**What good looks like**
- Acknowledge their experience genuinely; ask what killed the last pilots (usually: no owner, no metric, no workflow fit).
- Make them a co-owner: invite them to define the success metric and the failure cases, and to pick the reviewers for the eval set.
- Propose shadow mode on their team's real work, with their team grading outputs, before anything touches production.
**Red flags:** defending AI in general; going around them to their boss; promising it won't create work.

### 2. Scope creep mid-pilot
**Setting:** Week 3 of a 6-week contract-review pilot. Legal asks to add employment contracts and a chat interface.
**They say:** "While you're here, can it also do employment contracts? And the partners want a chatbot."
**What good looks like**
- Welcome it as a sign of value; restate the pilot's agreed success criteria and where we are against them.
- Show the cost: new clause types need new gold data and evals; chat changes the UX and permissions.
- Offer a written backlog with a recommendation: finish the pilot to the bar, then phase 2 scoped with its own metric. If one small thing is cheap and doesn't threaten the goal, trade it for something explicitly.
**Red flags:** saying yes to everything; saying no without a path; quietly slipping the date.

### 3. Model hallucination in production
**Setting:** A support agent you deployed told a customer a refund policy that doesn't exist. The customer's VP is on the call.
**They say:** "Your AI made up a policy and a customer is now demanding the refund. How did this happen?"
**What good looks like**
- Own it without blame or excuses; first, contain: offer to switch that category to draft mode now (kill switch) and help their team handle the affected customer.
- Explain what you'll do in the next 24-48 hours: pull the trace, find whether retrieval missed the policy, the policy doc was stale, or the model ignored it; add the case and close variants to the eval set; add a verifier (policy statements must cite a policy passage).
- Follow up in writing with root cause, fix, eval results before re-enabling, and how you'll detect it next time.
**Red flags:** "LLMs sometimes hallucinate" as the answer; promising it can never happen again; re-enabling before the eval passes.

### 4. Security and data-residency objection
**Setting:** CISO review at a European insurer.
**They say:** "Our data can't leave the EU, and we won't have our claims used to train your models."
**What good looks like**
- Treat it as a requirement, not an objection. Ask specifics: which data classes, which regulation, existing approved cloud regions, retention requirements, audit needs.
- Explain the options you can confirm from Anthropic's documentation (e.g. commercial terms on training on customer data, available deployment routes such as through a cloud provider and region the customer already approves) and bring Anthropic's security team in for the formal answers.
- Design for minimisation regardless: only the fields a task needs go to the model; PII redaction at the MCP layer; logs and retention in the customer's environment.
**Red flags:** improvising a compliance claim; brushing it aside; "everyone else is fine with it".

### 5. ROI pushback from finance
**Setting:** Renewal conversation with a CFO.
**They say:** "We're spending a lot on tokens. Show me this pays for itself."
**What good looks like**
- Come with numbers already: cost per task (tokens and infra) vs cost of the human time it replaces or accelerates, measured in the pilot, plus quality metrics so savings aren't bought with errors.
- Offer cost levers: prompt caching for static context, smaller models for routing/extraction, batch processing for non-urgent work, trimming context, capping tool loops. Estimate the effect before promising it.
- Tie to a business outcome they care about (backlog cleared, SLA, revenue) and propose a quarterly value review.
**Red flags:** vague productivity claims; no baseline; arguing that price is someone else's problem.

### 6. "Just make it fully autonomous"
**Setting:** An enthusiastic product VP.
**They say:** "Skip the human review. Let the agent issue refunds and close tickets by itself from day one."
**What good looks like**
- Share the enthusiasm and agree on autonomy as the destination; propose earning it per category with data: shadow → assist → auto for categories that meet an agreed error budget for N weeks.
- Point out what irreversible actions need: limits, idempotency, audit, rollback, and a kill switch.
- Put the decision on evidence: "Here's the dashboard that tells us when a category is ready."
**Red flags:** refusing outright; agreeing to ship irreversible actions without evals.

### 7. The customer's own team feels threatened
**Setting:** Floor visit with the claims-handling team.
**They say (team lead):** "So you're here to replace us?"
**What good looks like**
- Be honest and respectful; don't promise what isn't yours to promise about headcount. Talk about what the tool takes off their plate (keying, searching) and how their expertise shapes it (they define good, they grade it, their edits train the eval set).
- Involve them: a feedback button, weekly sessions, credit for improvements.
- Raise concerns about change management with the sponsor privately.
**Red flags:** dismissing the fear; making employment promises; talking about "efficiency" in headcount terms on the floor.

### 8. Bad data, good intentions
**Setting:** Discovery for a knowledge-base assistant.
**They say:** "Our wiki is the source of truth." (It has 4,000 pages, many outdated and contradictory.)
**What good looks like**
- Measure before arguing: sample 50 pages, show the staleness and contradiction rate, and show two failure examples where the assistant gives a wrong but "sourced" answer.
- Propose a scoped corpus (owned, recently reviewed sections), document ownership and freshness metadata, and a "flag outdated source" loop.
- Make clear that retrieval quality is capped by content quality, and that this is fixable.
**Red flags:** indexing everything and hoping; blaming their content publicly.

### 9. The impossible deadline
**Setting:** The sponsor has promised the board a demo in 10 days.
**They say:** "We need the full agent live for the board meeting."
**What good looks like**
- Separate demo from production: offer a credible demo of one end-to-end flow on real (sanitised) data, with honest labelling of what's live vs planned.
- Show the real plan to production with gates (evals, security review) and dates.
- Help the sponsor tell a strong, true story to the board.
**Red flags:** shipping an unevaluated system to production to hit a date; a staged demo that misrepresents capability.

### 10. Competing model comparison
**Setting:** The customer's ML team benchmarks Claude against another model on a public benchmark.
**They say:** "The other model scored higher on benchmark X. Why should we pick Claude?"
**What good looks like**
- Don't trash the competitor. Benchmarks are a proxy; propose a bake-off on their task with their data and their scorers, including cost and latency.
- Offer to help build that eval (it's valuable to them whatever they choose) and to tune prompts fairly for each model.
- Commit to the result.
**Red flags:** dismissing benchmarks entirely; FUD about competitors; refusing a fair comparison.

### 11. Prompt-injection scare
**Setting:** Their red team got the document-processing agent to follow instructions hidden in an uploaded PDF.
**They say:** "Your agent can be hijacked by a PDF. This is a blocker."
**What good looks like**
- Thank them: this is exactly the testing you want. Agree it's a real class of risk and that no model alone fully prevents it.
- Explain defence in depth: untrusted content treated as data; authority and permissions enforced in code outside the model; least-privilege, read-only tools where possible; human approval on irreversible actions; output validation; their red-team cases added to the eval suite as a gate.
- Show the specific attack replayed against the hardened version, and the residual risk in writing.
**Red flags:** claiming a prompt fix solves it; minimising the finding.

### 12. Long-term relationship and expansion
**Setting:** Month 4, the support deployment is stable. Quarterly review with the sponsor.
**They say:** "This is working. What's next?"
**What good looks like**
- Start with what you learned on their floor: where people still spend time (e.g. escalations need a summary; sales asks support the same questions). Propose two or three opportunities ranked by value and feasibility, each with a metric and a small first step.
- Make sure they own and can operate what exists: runbook, evals in CI, a trained internal owner.
- Feed the reusable pattern back to Anthropic's product and engineering teams (with the customer's permission).
**Red flags:** a generic upsell list; expanding before the first deployment can run without you.

---

## Practice log

| Date | Scenario | Partner | What I'd change |
|---|---|---|---|
| | | | |
