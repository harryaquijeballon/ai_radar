---
slug: 2026-fluh-masif-information-flow-control
title: "Beyond a Single Agent: Information-Flow Control Against Prompt Infection in Multi-Agent LLM Systems"
status: accepted
domains: [ai_engineering]
source_type: academic
source_url: https://arxiv.org/abs/2612.37946
canonical_ids: ["arxiv:2612.37946"]
publisher_or_author: "Marlena Flüh, Tolga Erdönmez, Johannes Lohmöller, Soo-Yon Kim, Sandra Geisler, Daniel Truhn, Klaus Wehrle, Jan Pennekamp — arXiv preprint (cs.CR)"
published: 2026-12-22
captured: 2026-12-25
relevance:
  social_science: n/a
  ai_engineering: high
verification: partial
rationale: >-
  High on reproducibility, security and governance (lens 6): identifies a
  concrete cross-agent gap in existing single-agent information-flow
  defenses (FIDES, CaMeL) and proposes MASIF, a named multi-agent control
  with a quantified attack-success reduction, plus a reusable benchmark
  derived from AgentDojo.
---

# Beyond a Single Agent: Information-Flow Control Against Prompt Infection in Multi-Agent LLM Systems

## Summary

The authors show that a prompt injection in a multi-agent LLM system can
spread between agents through ordinary inter-agent messages, which can lead
to data theft or unauthorized actions. They report that existing
single-agent information-flow defenses (FIDES, CaMeL) fail across agent
boundaries: an attack blocked within one agent succeeds once the tainted
data passes to a second agent, because that agent's own taint tracking does
not preserve the untrusted label. Treating all inter-agent messages as
untrusted blocks the attack but is reported to severely limit legitimate
collaboration. The authors propose MASIF: a shared variable store for
untrusted content passed by reference, global taint tracking with
attribute-based access control, and a differentiated-communication design
where untrusted agents interact only through a schema-enforcing boundary.
They also introduce Massette, a benchmark derived from AgentDojo with three
multi-agent suites including a clinical decision-support suite. Across
three open-weight models, MASIF is reported to reduce attack success to at
most 0.6%, and to zero with an added per-tool argument rule (unverified
beyond the fetched abstract).

## Why it matters

Gives AI-engineering readers building multi-agent systems a concrete,
named gap in widely cited single-agent security defenses and a specific
architectural fix (shared untrusted-content store, cross-agent taint
propagation, schema-enforced boundaries) with a quantified attack-success
reduction — directly applicable to any production multi-agent system that
currently assumes single-agent information-flow control is sufficient
(lens 6).

## Verification notes

Read via the fetched arXiv abstract page (WebFetch), not the full paper.
The cross-agent taint-loss finding, the MASIF design, and the 0.6%/0%
attack-success figures are traced to the fetched abstract text.
Verification is `partial`: the Massette benchmark's construction and the
three open-weight models used were not independently checked against the
full paper.

## Updates

None yet.

## Related entries

None yet.
