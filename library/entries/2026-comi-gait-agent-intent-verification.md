---
slug: 2026-comi-gait-agent-intent-verification
title: "GAIT: Verifying AI Agents' Conduct Against Their Declared Intent with Goal-Conditioned World Models and Anytime-Valid Tests"
status: accepted
domains: [ai_engineering]
source_type: academic
source_url: https://arxiv.org/abs/2612.14080
canonical_ids: ["arxiv:2612.14080"]
publisher_or_author: "Daniele Comi — arXiv preprint (cs.CR, cross-listed cs.AI, cs.LG, cs.MA)"
published: 2026-12-08
captured: 2026-12-11
relevance:
  social_science: n/a
  ai_engineering: high
verification: verified
license: "CC BY 4.0"
rationale: >-
  A deterministic guardrail method (lens 4) for checking agent actions
  against declared intent in real time, with a statistical false-alarm-rate
  bound (an anytime-valid e-process) and quantified detection rates across
  misuse types — a transferable runtime-monitoring mechanism, not just a
  benchmark number, released with code/models/benchmarks.
---

# GAIT: Verifying AI Agents' Conduct Against Their Declared Intent with Goal-Conditioned World Models and Anytime-Valid Tests

## Summary

GAIT checks whether an AI agent's actions match the task it was declared to
perform. A goal-conditioned world model, trained self-supervised on normal
agent behavior, predicts the agent's next move and scores it against the
allowed objectives and alternative explanations. The resulting likelihood
ratios accumulate in an "anytime-valid e-process," which bounds the
false-alarm rate over an entire session (not per-action) at a chosen budget
(α = 1%); when evidence crosses a threshold, the next action is blocked and
the incident is attributed to the objective that best explains the
behavior. In simulated tool-using agents (300 sessions per class, 25 tool
calls each, a model trained on 12,000 simulated sessions, honest traffic
including legitimate audit/sync agents that handle sensitive data as part
of their job), GAIT at its guaranteed threshold flagged 0.3% of honest
agents (1.0% for honest agents with extreme private styles) while catching
71% of misuse through permitted calls, 92% of blatant misuse, 100% of
unrequested workspace changes, and 94% of misuse on task types unseen
during training; mid-session hijacks were the weakest case at 43%
detection (54% at a "matched" rather than guaranteed threshold). A
same-task-type supervised classifier does better in-distribution (up to
100% on some categories) but drops sharply out of distribution (0% on
unrequested changes in the reported comparison) and requires labeled
misuse examples GAIT does not need. In a synthetic procurement-negotiation
setting (1,000 sessions per class, 20 turns, a supervised classifier
trained on 3,000 labeled lies from the same generator), GAIT caught 77.1%
of lies at its guaranteed threshold (88.3% at the matched threshold, AUROC
0.987) versus the classifier's 89.7% (AUROC 0.991) — 1.4 points behind at
the matched threshold — while catching 88.5% of an unseen lie type the
classifier caught only 68.5% of (a ~23-point drop for the classifier vs.
no drop for GAIT). A scaled version (width 512, 150,000 training sessions)
exceeded the classifier in-distribution (91.0% vs. 87.9%) and out of
distribution (91.6% vs. 67.7%). The paper states the tool-agent and most
negotiation results come from simulators, and that evaluating live LLM
agents under adaptive prompt-injection attacks (rather than a scripted
example) is future work. Code, models, and benchmarks are released under
CC BY 4.0.

## Why it matters

A session-level, statistically-bounded runtime check that an agent's
actions remain consistent with its declared task — rather than a one-shot
classifier — is directly usable for anyone building the deterministic
guardrails this radar's policy-simulation interest depends on (lens 4):
it gives a concrete mechanism (not just a benchmark score) for catching
intent drift mid-session, with named weak points (mid-session hijacks) a
builder would need to address separately.

## Verification notes

Claims traced to the full arXiv HTML text (arXiv:2612.14080v2, source
directly fetched beyond the abstract), including the per-category detection
tables and the explicit statement that most results come from simulators
rather than live adversarial LLM agents — a limitation this entry retains
rather than omits. The reported detection rates and false-alarm bound are
the sole author's own stated results on the author's own benchmarks; no
independent (second-source) replication was attempted for a single-author,
just-posted preprint, but the full-text figures are internally consistent
with the abstract's framing. Verification: `verified`.

## Updates

None yet.

## Related entries

None yet.
