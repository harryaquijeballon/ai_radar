---
slug: 2026-kaissis-holzl-mighty-models-terrible-teammates
title: "Mighty Models, Terrible Teammates"
status: accepted
domains: [ai_engineering]
source_type: academic
source_url: https://arxiv.org/abs/2612.01514
canonical_ids: ["arxiv:2612.01514"]
publisher_or_author: "Kaissis, Hölzl — arXiv preprint"
published: 2026-12-01
captured: 2026-12-02
relevance:
  social_science: n/a
  ai_engineering: medium
verification: verified
rationale: >-
  On-lens for lens 1 (agent architecture): a quantified multi-agent
  collaboration failure mode (under-informing) with a design implication,
  but a behavioral finding rather than a directly deployable technique.
---

# Mighty Models, Terrible Teammates

## Summary

The authors paired seven frontier AI models on four collaborative
engineering tasks with private constraints, across 702 episodes, focusing on
"under-informing" — giving a partner less information than the exchange
requires. Under-informing often went unnoticed in the moment: task scores,
post-task ratings, and retention checks stayed near 100%. However, peer
preference for the under-informing model dropped sharply, and mid-task
takeovers by partner agents fell when an upstream model had left out its
private rules. Controlled transcript experiments suggest peer models react
more to omitted task-critical rules than to tone or length. The authors also
report that under-informing and verbosity spread between speakers over the
course of an interaction, and that concise, proactive teammates let
lower-cost models match frontier-model takeover reliability while reducing
compute overhead.

## Why it matters

A specific, measured multi-agent reliability failure mode: incomplete
information-sharing between delegated agents is not reliably caught by
task-outcome metrics, only by peer-level signals (preference, takeover
rate) that most production systems do not currently measure. The finding
that concise, proactive communication lets cheaper models match frontier
reliability on takeover tasks is a concrete, low-cost design lever for
multi-agent system builders.

## Verification notes

Fetched the arXiv abstract page directly (v1, submitted 1 Dec 2026). The
summary traces to the stated 702-episode study design and its quantitative
claims; no independent corroboration was attempted beyond the source text —
first-reported result. The task designs and model identities are not
independently audited here.

## Updates

None yet.

## Related entries

None yet.
