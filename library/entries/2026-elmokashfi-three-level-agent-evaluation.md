---
slug: 2026-elmokashfi-three-level-agent-evaluation
title: "Where Does the Error Live? A Three-Level Framework for Evaluating Multi-Agent Workflows in Production"
status: accepted
domains: [ai_engineering]
source_type: academic
source_url: https://arxiv.org/abs/2612.38007
canonical_ids: ["arxiv:2612.38007"]
publisher_or_author: "Ahmed Elmokashfi, Stefano Costanzo — arXiv preprint (cs.AI)"
published: 2026-12-22
captured: 2026-12-25
relevance:
  social_science: n/a
  ai_engineering: high
verification: partial
rationale: >-
  High on evaluation/validation and observability (lenses 4, 5): a
  three-level evaluation framework tested on a 90+ step, 70-agent production
  workflow, using resolution records already generated in normal operation
  as ground truth (no separate labelling), with a named failure taxonomy
  and a quantified verifier-agreement result builders could apply directly.
---

# Where Does the Error Live? A Three-Level Framework for Evaluating Multi-Agent Workflows in Production

## Summary

The paper proposes a three-level framework for evaluating AI agents that
make recommendations under uncertainty (e.g., medical triage, incident
response, security operations), using resolution records generated during
normal operation as ground truth rather than separate labelling. It was
tested on a production infrastructure-diagnostic workflow with more than 90
steps and 70 agents. Level 1 scores recommendations against resolved cases
as a quality time series. Level 2 traces failures to the originating agent
by aligning causal chains, sorting errors into four categories — Knowledge,
Reach, Attention, and Plumbing — with Attention failures reported as most
common, though inter-verifier agreement on this finding is only moderate.
Level 3 checks reasoning trajectories against safety rules before the
system acts; the authors report that non-determinism in LLM-based
extraction is the main source of verifier instability, and propose a
deterministic classifier to avoid it. Verifier agreement is reported to fall
as questions get more specific — a kappa of 0.631 on coarse verdicts vs.
0.431 on failure class (unverified beyond the fetched abstract). The
authors' stated conclusion: evaluation tools need the same stability
engineering as the systems they assess.

## Why it matters

Gives AI-engineering readers a directly transferable evaluation
architecture — ground truth from existing resolution records, a named
four-category failure taxonomy, and a deterministic classifier to remove
non-determinism from the verifier itself — plus a quantified warning that
verifier reliability degrades as questions get more specific, a concrete
design consideration for anyone building agent evaluation pipelines (lens
4), including for this profile's policy-simulation interest.

## Verification notes

Read via the fetched arXiv abstract page (WebFetch), not the full paper.
The three-level structure, the four-category failure taxonomy, and the
kappa figures are traced to the fetched abstract text. Verification is
`partial`: the production workflow's domain and the deterministic
classifier's own accuracy were not independently checked against the full
paper.

## Updates

None yet.

## Related entries

None yet.
