---
slug: 2026-he-yu-agent-control-as-code
title: "Agent Control as Code: A Declarative Specification for Cross-Plane Agent Governance"
status: accepted
domains: [ai_engineering]
source_type: academic
source_url: https://arxiv.org/abs/2612.03493
canonical_ids: ["arxiv:2612.03493"]
publisher_or_author: "Jun He, Deying Yu — arXiv preprint"
published: 2026-12-02
captured: 2026-12-04
relevance:
  social_science: n/a
  ai_engineering: high
verification: verified
rationale: >-
  High on lens 6 (reproducibility, security and governance): a concrete,
  formally-checked governance specification that names and addresses two
  failure modes (authority drift, discretion loss) with quantified policy,
  model-checking, and LLM-study evidence.
---

# Agent Control as Code: A Declarative Specification for Cross-Plane Agent Governance

## Summary

The paper proposes **Agent Control as Code (ACaC)**, an implementation-
independent contract for governing AI agents across the separate systems
that typically handle reasoning, authorization, coordination, and execution.
It defines four primitives — hard policies, mandates, defeasible tenets, and
post-action obligations — aimed at two named failure modes: **authority
drift** (unauthorized actions getting through) and **discretion loss**
(legitimate delegated actions being wrongly blocked). Under stated
assumptions, the authors prove several safety and coverage properties for
the specification.

Reported evidence: a native Cedar policy-evaluation implementation matched
independent oracles across 6,144 bounded states and caught 5 of 5 planted
defects; Python and TLA+/TLC model checking found zero violations across
11,114 distinct TLC states and caught 9 of 9 Python mutants and 5 of 5 TLC
mutants; a four-process loopback execution run recorded zero safety
violations. An LLM study found prose-only governance rules caused unnecessary
escalations on 19 of 25 cases with GPT-5.6 and 6 of 25 with Claude Fable 5;
a structured preflight check reduced both to 0 of 25. With cumulative
feedback, the structured approach correctly resolved 60 of 60 authorized
actions, versus 11 of 60 for the prose-only baseline (10 of 59 excluding one
outlier).

## Why it matters

A concrete, checkable alternative to prose-based agent governance rules for
anyone running agents across multiple systems (reasoning, authorization,
coordination, execution) that need a shared, auditable contract: the
structured-preflight result — unnecessary escalations dropping to zero and
authorized-action resolution rising from roughly 1 in 5 to 60 of 60 — is a
specific, reproducible case for moving governance logic out of natural-
language instructions and into a declarative, checkable specification.

## Verification notes

Fetched the arXiv abstract page directly — the primary source for this
preprint. The summary traces to the abstract's stated benchmark and
model-checking figures; the formal results rest on the authors' own
reference implementation and stated assumptions, and the LLM-study figures
are from the authors' own experiments, so independent replication would
strengthen both. No independent corroboration was attempted beyond the
source text (first-reported preprint).

## Updates

None yet.

## Related entries

None yet.
