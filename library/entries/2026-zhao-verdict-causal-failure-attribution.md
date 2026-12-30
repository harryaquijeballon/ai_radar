---
slug: 2026-zhao-verdict-causal-failure-attribution
title: "VERDICT: Verification-based Diagnosis via Causal Topology for Multi-Agent Failure Attribution"
status: accepted
domains: [ai_engineering]
source_type: academic
source_url: https://arxiv.org/abs/2612.43098
canonical_ids: ["arxiv:2612.43098"]
publisher_or_author: "Zhengan Zhao, Xia Wang, Kui Wu, Jaya Prakash Champati, Jonathan Sprinkle — arXiv preprint (cs.MA)"
published: 2026-12-27
captured: 2026-12-30
relevance:
  social_science: n/a
  ai_engineering: high
verification: partial
rationale: >-
  High on observability/debugging (lens 5) and evaluation (lens 4): a
  deterministic, counterfactual-scoring method for attributing multi-agent
  failures that beats LLM-log-reading baselines on the Who&When benchmark
  while cutting mean prompt length 47% via shortlisting — a practical,
  evaluable alternative to "ask an LLM to read the logs" failure
  attribution.
---

# VERDICT: Verification-based Diagnosis via Causal Topology for Multi-Agent Failure Attribution

## Summary

Addresses identifying which agent in a multi-agent system caused a
failure, and when. The common approach — asking an LLM to read execution
logs — cannot show what would have happened had an agent acted
differently. VERDICT instead builds a structural causal model directly
from the system's execution protocol (rather than learning the graph from
data) and ranks logged actions by counterfactual responsibility using text
similarity, recorded roles, and step order — with zero generative LLM
calls for the ranking step and no execution of alternative actions
(unverified beyond the fetched abstract, not independently corroborated).

Diagnostics are inspired by Halpern-Pearl actual causality, with bootstrap
intervals for sensitivity to correction templates; the authors explicitly
note these do not establish true causation. On the Who&When benchmark,
VERDICT alone reaches 64.1% agent-level and 29.3% exact-step accuracy
(expected answers/annotated reasons), versus at most 53.2%/16.5% for the
three original prompting baselines. Using rule-generated reasons instead
of human-written ones gives 56.5%/25.5%. Passing VERDICT's top-five
shortlist to a small Qwen2.5-7B judge raises accuracy further, to
71.2%/40.2%, while cutting mean prompt length by 47% on jointly completed
traces.

## Why it matters

Gives builders of multi-agent systems a deterministic, auditable
alternative (or complement) to pure LLM-log-reading for failure
attribution — directly useful for debugging and observability tooling
(lens 5) — plus a concrete pattern (deterministic shortlist + small judge)
for combining cheap structural scoring with LLM judgment to cut both cost
and error relative to either alone (lens 4).

## Verification notes

Read via the fetched arXiv abstract page (WebFetch), not the full paper.
The method description and Who&When benchmark figures are traced to the
fetched abstract/summary text. Verification is `partial`: no independent
corroboration was attempted and the full paper (causal model
construction details, bootstrap sensitivity results) was not read.

## Updates

None yet.

## Related entries

None yet.
