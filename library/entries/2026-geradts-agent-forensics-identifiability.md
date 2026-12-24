---
slug: 2026-geradts-agent-forensics-identifiability
title: "When Agent Records Cannot Identify an Origin: Observational Equivalence, Evidence Dependency and Evaluative Reporting in Multi-Agent Incident Forensics"
status: accepted
domains: [ai_engineering]
source_type: academic
source_url: https://arxiv.org/abs/2612.35142
canonical_ids: ["arxiv:2612.35142"]
publisher_or_author: "Zeno Geradts"
published: 2026-12-23
captured: 2026-12-24
relevance:
  social_science: n/a
  ai_engineering: medium
verification: partial
rationale: >-
  Lens 5/6 (observability/debugging; reproducibility and audit trails): a
  formal treatment of when post-incident agent records can and cannot
  identify a causal origin, translating closed-form results into concrete
  requirements for logging, incident response, and procurement — medium
  because the contribution is analytical rather than empirically validated
  against a real incident.
---

# When Agent Records Cannot Identify an Origin: Observational Equivalence, Evidence Dependency and Evaluative Reporting in Multi-Agent Incident Forensics

## Summary

Multi-agent LLM systems delegate tasks, spawn sub-agents, pass along
intermediate claims, and can propagate a compromised state. After an
incident, surviving records may be incomplete, interdependent, false, or
cryptographically intact while still failing to show what originally caused
the event. The paper asks when surviving evidence can distinguish between
competing causal histories, and how a forensic analyst should report a
result when it cannot. It separates the underlying causal history from the
processes that generate and derive evidence; treats integrity, provenance,
semantic validity, and causal identifiability as distinct properties; and
distinguishes the agent that performed an action from the agent that
started the causal chain and the party responsible for the system. It
derives closed-form results for a two-origin model with fallible provenance,
an imperfect witness, and possibly dependent evidence loss — notably arguing
that copies derived from a common source add no independent evidential
weight, so likelihood ratios should not be multiplied across them. The
author states explicitly that all quantitative results are analytical
consequences of stated assumptions, not estimates of operational
performance, and supplies a verification script as an ancillary file
(unverified: the script's content was not inspected).

## Why it matters

Translates a subtle forensic pitfall — treating dependent copies of
evidence as independent corroboration — into concrete requirements for
logging, incident response, and procurement of multi-agent systems, which
is directly relevant to anyone who will eventually need to explain what
actually happened after an agent-driven incident.

## Verification notes

Read via the arXiv abstract page only (full PDF not fetched); the fetch
tool paraphrased rather than quoted the abstract verbatim. The paper's own
stated scope (analytical, not empirical) is taken at face value;
verification is partial since the derivations themselves were not checked.

## Updates

None yet.

## Related entries

None yet.
