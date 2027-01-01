---
slug: 2026-mok-catom-coding-agent-metacontrol
title: "Beyond Model Selection: Collaborative Metacontrol for Cost-Efficient Coding Agents"
status: accepted
domains: [ai_engineering]
source_type: academic
source_url: https://arxiv.org/abs/2612.47866
canonical_ids: ["arxiv:2612.47866"]
publisher_or_author: "KaChun Mok, Youhe Jiang, You Peng, Ke Zhou, Shuai Di, Binhang Yuan"
published: 2026-12-30
captured: 2027-01-01
relevance:
  social_science: n/a
  ai_engineering: high
verification: verified
rationale: >-
  High on lens 1 (agent architecture/orchestration) and lens 7
  (AI-assisted software development): a named, no-extra-training protocol
  (CATOM) for when a cheap and an expensive coding-agent model should hand
  off work to each other, with quantified cost/resolve-rate trade-offs
  across multiple model pairs and two standard coding-agent benchmarks —
  directly actionable for teams optimizing coding-agent inference spend.
---

# Beyond Model Selection: Collaborative Metacontrol for Cost-Efficient Coding Agents

## Summary

Coding agents can consume large inference budgets while exploring, editing,
and testing code. The paper asks whether a cheap and an expensive model,
used as two agents, can jointly decide when to hand off control, what to
communicate, and how to divide remaining work — without training a
separate router or the underlying models. CATOM has "the active agent use
its frozen model to choose both task and coordination actions." A
lower-cost agent (WW) investigates the task first and decides when a
handoff is needed, obtaining a tool result before handing off; a
higher-cost agent (SS) can then act directly, or delegate back to WW with a
goal and optional guidance, either requiring WW to return for review before
submission or letting WW submit independently. The runtime automatically
attaches execution evidence to each transfer; an ablation (RQ2) tests
whether the agent-chosen parts (reports, assignments, submission
permissions) add value over transfers carrying only that evidence.

Across all 89 Terminal-Bench 2.1 tasks and all 111 tasks of a July 2026
SWE-rebench snapshot, using three model pairs (GPT-6 Luna with GPT-6.1 Sol;
GLM-5.3-Flash with GLM-5.3; Qwen3.8-Flash with Qwen3.8-Max) across four
configurations, CATOM cut estimated model-call costs by 33.7–79.6% relative
to running the expensive model alone; observed resolve rates rose in three
of eight settings, were unchanged in one, and fell by 0.9–7.9 points in
four. Against an equal-cost "baseline frontier" built from task-independent
mixtures of standalone models, uniform random routing, and a trained
router (MTRouter), CATOM beat the frontier by 1.17–2.86 points in seven of
eight settings (trailing by 1.23 points in the eighth, SWE-rebench with the
Qwen pair). For the GPT pair specifically, full CATOM (with agent-chosen
reports/assignments/permissions) beat the evidence-only variant by 4.5
points on Terminal-Bench at 18.9% lower cost, and by 6.3 points on
SWE-rebench at 11.1% higher cost.

## Why it matters

A concrete, low-overhead pattern (no extra training, no new router model)
for cutting coding-agent inference cost by letting a cheap and an expensive
model negotiate handoffs themselves, with an honest, mixed result (gains in
most but not all settings, cost savings that sometimes come with a
resolve-rate cost) rather than a uniform win — useful as a starting point
and a realistic expectation-setter for teams considering cost-aware
multi-model coding-agent deployments.

## Verification notes

Read the arXiv abstract page and the paper's full HTML text (first 100,000
of ~117,000 characters, covering the mechanism, benchmark setup, and all
headline quantitative results; the remainder — mid-way through an appendix
on model-specific prompt adaptations — was not read). All figures reported
above were checked directly against the paper's text. Stated caveats are
carried through: the trade-off "depends on the task set and reasoning
effort" even within one model family; GLM and Qwen did not reliably follow
the GPT-calibrated role instructions in preliminary runs, so their prompts
were made more explicit, meaning the three model-pair comparisons are not
fully like-for-like; each task has a single scored run; and costs are
estimated from list prices, excluding MTRouter's own training and embedding
costs. No load-bearing claim reported above is unverified. Consistent with
`verification: verified`.

## Updates

- **2027-01-01** — Entry created from the arXiv preprint (submitted
  2026-12-30, appeared in the 31 Dec 2026 cs.AI/cs.MA listing, read in
  today's discovery run).

## Related entries

None yet.
