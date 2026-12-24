---
slug: 2026-wu-bayesian-fault-diagnosis-multiagent
title: "Multi-Level Fault Diagnosis for LLM-based Multi-Agent Systems"
status: accepted
domains: [ai_engineering]
source_type: academic
source_url: https://arxiv.org/abs/2612.36100
canonical_ids: ["arxiv:2612.36100"]
publisher_or_author: "Wenbo Wu et al."
published: 2026-12-23
captured: 2026-12-24
relevance:
  social_science: n/a
  ai_engineering: high
verification: partial
rationale: >-
  Lens 5 (observability and debugging): a Bayesian framework that localizes
  faults in multi-agent systems to the agent, protocol, or compatibility
  level, with an explicit abstain option when evidence is insufficient,
  tested against controlled faults and compared to a statistical detector
  and two LLM-as-judge baselines — a named, transferable diagnostic
  mechanism rather than a single-point benchmark number.
---

# Multi-Level Fault Diagnosis for LLM-based Multi-Agent Systems

## Summary

The paper proposes a Bayesian framework for diagnosing persistent faults in
LLM-based multi-agent systems. It compares reference and audit task
executions using three evidence sources: verified member answers, execution
conformance, and delivery records. A joint model separates baseline
reference reliability from new performance deterioration at the agent,
protocol, and compatibility levels. Estimated performance drops are
combined with scope checks and duplicate-signal controls to assign a
fault-level diagnosis, and the system abstains when evidence is
insufficient rather than forcing a guess. The authors tested the approach
on controlled faults injected into code-generation and mathematical-
reasoning tasks, reporting higher fault-level accuracy and fewer off-scope
alerts than an evidence-matched statistical detector and two LLM-as-a-judge
evaluators (unverified in detail: the abstract does not state the specific
accuracy or alert-rate figures, which would be in the full paper).

## Why it matters

Gives builders a named mechanism — separating reference reliability from
new deterioration, with an explicit abstain path — for localizing *where*
a multi-agent system is failing (agent vs. protocol vs. compatibility)
instead of only detecting *that* it failed, which is what most LLM-as-judge
monitoring approaches offer today.

## Verification notes

Read via the arXiv abstract page only (full PDF not fetched); the fetch
tool paraphrased rather than quoted the abstract verbatim. The abstract
itself gives no numerical results to corroborate (flagged unverified
above), so verification is partial.

## Updates

None yet.

## Related entries

None yet.
