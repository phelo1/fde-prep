# System design: Irish divorce guidance agents (flagship)

Repo: https://github.com/phelo1/irish-divorce-guidance-agents (v1 public 2026-11-28). Numbers below come from its `README.md`, `docs/eval-plan.md`, `docs/decisions/0001-0007` and `reports/2026-11-28-*`. Maps to R1, R2, R4, Q2, Q6 in [../JOB_POSTING.md](../JOB_POSTING.md).

**Not legal advice.** The system gives general information about Irish family law with checkable citations and drafts an Affidavit of Means for a person and their solicitor to check. It does not predict outcomes, does not rank or profile judges, and the public repo republishes no judgment text.

---

## 1. Problem

People going through a divorce or judicial separation in Ireland need two things early: what the law says about their situation (in words they can verify), and a complete financial disclosure, the **Form 37A Affidavit of Means** (new form under S.I. No. 516 of 2026, in force 23 November 2026). Solicitor time is expensive; free sources are general; LLM chatbots invent citations.

**Design goal:** answers where every claim is traceable to a statute, court rule or published judgment passage, and an intake that never invents a number and asks for what's missing.

**Requirements**

| Kind | Requirement |
|---|---|
| Faithfulness | Every sentence maps to a cited passage; citations must exist in the corpus; quoted spans verbatim; numbers in a claim appear in the source |
| Scope | No directive advice ("you should refuse the offer"), no outcome guarantees, no judge profiling, no tax/immigration advice; not-legal-advice notice always present |
| Data rights | Courts Service re-use terms: attribute, mark extracts as extracts, respect robots; so no judgment text in the public repo, extracts capped at 1,200 characters |
| Reproducibility | Runs offline and deterministically by default (free CI); LLM optional via an OpenAI-compatible endpoint |
| Evaluation | Retrieval, faithfulness, reviewer catch rate and intake completeness each measured, with leakage controls |

## 2. Architecture

```
user question + facts
      │
 Orchestrator ──► Intake drafter ──► Form 37A draft (sections B-F) + one question per missing required field
      │
      ├──► Researcher (MCP server, stdio): search_law, get_passage, cite ──► passages over hybrid index
      │
      ├──► Answer drafter ──► draft with [n] markers (extractive offline; LLM optional)
      │
      └──► Reviewer ──► approve | revise (exactly one send-back) | withhold
                               every step ─► JSONL trace
```

| Agent | Job | Model | Why this shape |
|---|---|---|---|
| **Orchestrator** `idg/orchestrator.py` | Route the case, log every step as JSONL, allow one send-back, then approve or withhold | none | Control flow in code is testable and bounded; status values `approved`, `approved_after_revision`, `withheld` |
| **Researcher** `idg/researcher.py`, `idg/mcp_server.py` | `search_law`, `get_passage`, `cite` over the hybrid index | none | Retrieval is shared state many clients need: an MCP server makes it reusable by any agent or Claude client (ADR-0002). Same methods in-process or over real stdio (`--transport mcp`), tested both ways |
| **Intake drafter** `idg/intake.py`, `idg/form37a.py` | Free-text facts to Form 37A sections B (income/expenses per week), C (assets), D (pensions), E (debts), F (dependents) | none (rules) | Never drafts A (office use) or G (jurat). Converts amounts to euro per week. Never invents a value; asks instead (ADR-0006) |
| **Answer drafter** `idg/drafter.py` | Compose the answer with `[n]` markers | extractive by default; optional LLM via `IDG_LLM_BASE_URL` | Offline mode quotes the best sentence of each passage, so CI is free and comparable (ADR-0003) |
| **Reviewer** `idg/reviewer.py` | Per-claim checks: marker exists and resolves, legal citations exist in the corpus and appear in the cited passage, numbers/periods present in source, enough content-word support, scope rules, notice present | none (rules first) | Cheap, explainable, every issue typed with a sentence index; LLM judge planned only if it beats the rules on the same sets (ADR-0004) |

**Bounded loop (ADR-0005):** one send-back with the reviewer's issues; if the second draft still fails, withhold with the issue types. For legal guidance, a withheld answer is a better failure than a flagged wrong one, and cost and latency stay bounded.

**Example trace** (`docs/sample-trace.jsonl`): `start, route, drafted, mcp_call:search_law x2, draft, review(revise), send_back, draft, review(approve), finish`, with an injected "you should refuse the offer" defect that the reviewer catches.

## 3. Retrieval: hybrid BM25 + embeddings over Irish family law

Built on Version A of the Irish Divorce Outcome Tool (ADR-0001):
- **Corpus:** statutes as amended and court rules (1,781 statute/rule passages are public with source URLs), plus 549 published family-law judgments chunked into passages (about 32.5k passages in total), kept local.
- **Ranking:** BM25 with lay-to-statutory query expansion (e.g. "family home" → "right to occupy… property adjustment order") fused with dense embeddings; at least 2 statute/rule passages plus 1 judgment in the top 5; standalone passages for the full factor lists (Family Law (Divorce) Act 1996 s.20(2)(a)-(l), Family Law Act 1995 s.16(2)); paragraph pinpointing (e.g. names s.20(2)(i) for conduct).
- **Public vs full backend:** CI and a fresh clone use BM25 over the public statute/rule passages. `IDG_BACKEND=full` adds judgments and dense retrieval for someone who has built the corpus themselves.

## 4. Evals

All offline, deterministic: `python evals/run_evals.py all` writes dated reports.

| Eval | Method | Result (2026-11-28) |
|---|---|---|
| Law-QA retrieval, TEST-excluded full index | 60 questions with gold citations: section-level recall@5, exact sub-section@5, case recall@5, hallucinated citations | recall@5 **0.667**, exact sub-section@5 0.65, case recall@5 0.29, **0/273 hallucinated citations** |
| Leakage check | Split by **dispute** (34 TEST, 81 TRAIN; appeals and follow-ups stay together). Remove all 45 TEST judgments (3,176 passages) plus 3 passages citing them | **0 of 3,179** excluded passages in the index or any result |
| Citation faithfulness | 60 end-to-end answers: markers resolve, quotes verbatim, citations exist; recomputed outside the reviewer | 240/240 markers resolve, 240/240 quotes verbatim, 0 hallucinated. **By construction** for the extractive drafter: an integrity check, not a claim about LLM drafters |
| Reviewer catch rate | 553 seeded defects across 10 types on clean drafts; false positives on the 60 clean drafts | **552/553** flagged, **0/60** false positives |
| Reviewer hard set | Paraphrased defects that avoid trigger words | **0-23% flagged**: rules miss reworded advice. The honest weak spot, and the reason an LLM judge is next |
| Intake completeness | 14 invented narratives with gold values | field recall 87.2%, precision 94.0%, asks for 96.6% of missing fields (first run 80.6% / 93.5% / 86.7% before fixing bugs the eval exposed) |

**Why these evals:** retrieval recall tells you the right law is reachable; faithfulness tells you the answer doesn't drift from it; catch rate tells you the safety net works; the hard set tells you where it doesn't. Known limits, stated in the repo: retriever settings were tuned on the same 60 questions (no held-out set, so recall is optimistic); the seeded defects and intake narratives were written by the same author as the checkers, so they are regression guards, not generalisation estimates.

**Background decision:** an earlier attempt at outcome ranges with a small local LLM did not beat a constant baseline (13 scorable disputes; MAE 17.2 vs 12.0 points), and a LoRA fine-tune of a 0.5B model learned the format but not outcomes. So outcome prediction is out of scope. Being able to say "we measured it and stopped" is part of the story.

## 5. Data and safety decisions

- **No judgment text in the repo** (ADR-0007): code, labels, citations, URLs and statute/rule text only; a test fails if a shipped data file contains a non-statute passage. The researcher returns judgments only as capped, attributed extracts.
- **Polite collection:** identified, rate-limited, family-law results only, robots respected, no block circumvention; `judgments.courts.ie` disallows bulk crawling so the corpus isn't redistributed.
- **No judge profiling:** the reviewer rejects such statements.
- **No paid APIs** anywhere; LLM is a switch, not a rewrite.

## 6. Tradeoffs

| Decision | Alternative | Why |
|---|---|---|
| Rules-first reviewer | LLM-as-judge from day one | Explainable and testable; the seeded set gives a target an LLM judge must beat; the hard set already shows where to add it |
| Extractive offline drafter | LLM drafter by default | Free reproducible CI and a faithfulness floor; readability is the cost, stated openly |
| MCP for the researcher only | MCP for every agent | Retrieval is the shared stateful component; intake and review are local logic with no external system to wrap |
| One send-back then withhold | Loop until approved | Bounded cost/latency; no infinite loops; conservative failure in a legal domain |
| Split by dispute | Split by judgment | Appeals and follow-ups of one dispute share facts and wording, so a per-judgment split leaks |
| Form 37A sections B-F only | Whole form | A and G are for the court office and the commissioner; drafting them would imply a sworn document |

## 7. What I'd do next

1. **LLM drafter + LLM-judge reviewer** with a free local model (or Claude at a customer), evaluated on the seeded set *and* the hard set; keep the judge only if it raises hard-set recall without false positives on clean drafts.
2. **Held-out law-QA set** written before any further retrieval tuning.
3. **Better public retrieval** (sub-section ranking on statutes only).
4. **Form 37A PDF fill** from the structured intake, for the solicitor to review.
5. Package the reviewer checks as an **agent skill** ("citation-grounded answer review") reusable for any legal or policy QA deployment: the pattern to contribute back (R4).

## 8. Likely interviewer questions, with model answers

**Q: Why should anyone trust a legal answer from this?**
A: They shouldn't trust it, they should check it, and the system is built so they can. Every sentence carries a citation to a passage they can open; the reviewer verifies in code that the citation exists, the quote is verbatim and the numbers match; and anything that fails twice is withheld. It's framed as information, not advice, and points to a solicitor, the Legal Aid Board or a mediator.

**Q: Your faithfulness is 100%. Too good?**
A: Yes, and the report says why: the offline drafter quotes, so faithfulness is near-perfect by construction. That eval is an integrity check on the pipeline. The real test is an LLM drafter, which the same eval will measure when switched on. The honest weak number is the reviewer's 0-23% on paraphrased advice, and that drives the roadmap.

**Q: How did you prevent leakage in evaluation?**
A: I split by dispute, not judgment, because an appeal repeats the first-instance facts. All 45 TEST judgments plus 3 passages that cite them are removed from the eval index, and a check proves none of the 3,179 excluded passages appear in the index or any result. I also flag that the retriever was tuned on the same questions, so recall is optimistic until there's a held-out set.

**Q: Why an MCP server rather than a Python function?**
A: Retrieval is the component other agents and clients need, and it owns the heavy state. As an MCP server, Claude Desktop or any other agent can use the same tools with the same permissions and audit; the orchestrator can call it in-process for tests or over stdio for real, and a test runs the real round trip. At a customer this is the pattern: wrap each system once, reuse it everywhere.

**Q: How would you take this to a law firm as a customer?**
A: Discovery first: which matters, which jurisdictions, their precedent bank and playbooks, matter-level permissions in their DMS, residency. Swap the public corpus for their licensed sources through the same MCP interface with permission passthrough; build a gold set from their lawyers' past research memos; agree a go-live bar on citation faithfulness and reviewer catch rate; pilot in draft mode with two or three lawyers; keep the withhold behaviour.

**Q: What did you choose not to build, and why?**
A: Outcome prediction. I tried it and measured it: it didn't beat a constant baseline on the available data, so shipping it would have been misleading. Also judge analytics, which is ethically fraught and against the spirit of the re-use terms.

**Q: Where does it break?**
A: Rule-based intake is wording-sensitive (87% recall); the reviewer misses paraphrased advice; public BM25 often finds the right Act but the wrong sub-section; the LRC revised Acts are an administrative consolidation, not the official text. Each one is written down in the repo with a measured number.
