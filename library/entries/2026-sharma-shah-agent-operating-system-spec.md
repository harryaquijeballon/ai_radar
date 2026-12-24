---
slug: 2026-sharma-shah-agent-operating-system-spec
title: "The Agent Operating System (AOS): Layer Definitions and Control Plane Specification"
status: accepted
domains: [ai_engineering]
source_type: academic
source_url: https://arxiv.org/abs/2612.32076
canonical_ids: ["arxiv:2612.32076"]
publisher_or_author: "Ankur Sharma, Deep Shah"
published: 2026-12-22
captured: 2026-12-24
relevance:
  social_science: n/a
  ai_engineering: medium
verification: partial
rationale: >-
  Lens 1/2 (agent architecture, harness engineering): proposes a four-layer
  reference stack and a detailed functional contract for the Control Plane
  (intent management, policy/trust governance, auditability, observability),
  giving builders shared vocabulary and conformance criteria rather than
  restating known architecture debates — framework-level, not yet validated
  against a real implementation, so medium rather than high.
---

# The Agent Operating System (AOS): Layer Definitions and Control Plane Specification

## Summary

The paper argues that agentic systems need explicit boundaries between four
areas that are routinely conflated: semantic control, runtime execution,
system services, and infrastructure. It proposes a four-layer reference
stack: Layer 1 (Control Plane), Layer 2 (Runtime Plane), Layer 3 (System
Services Plane), and Layer 4 (Infrastructure Plane). Layers 1–2 are internal
to the proposed "AOS"; Layers 3–4 are external dependencies reached through
defined interfaces. The paper specifies Layer 1's functions in detail —
intent management, capability discovery, policy and trust governance,
confidence management, orchestration guidance, auditability, and
observability — with inputs, outputs, data ownership, lifecycle, and failure
handling named for each. The Control Plane is explicitly scoped to govern
and coordinate; it does not run workflows, host inference, manage processes,
or own infrastructure. The authors state the result gives shared
terminology, a way to classify existing agent technologies, and conformance
criteria for implementations claiming AOS compatibility (unverified: no
reference implementation, benchmark, or third-party adoption is described in
the abstract).

## Why it matters

Offers builders a vocabulary and a checklist for separating "what governs"
from "what executes" in an agent stack — useful for anyone finding that
their workflow engine, framework, or governance layer have become tangled
together, even before any tooling implements the spec itself.

## Verification notes

Read via the arXiv abstract page only (full PDF not fetched); the fetch
tool paraphrased rather than quoted the abstract verbatim. The claims above
track the abstract's own description of scope and functional contract; no
load-bearing empirical claim (adoption, benchmark, implementation) is made
in the abstract to corroborate, so verification is partial rather than
unverified.

## Updates

None yet.

## Related entries

None yet.
