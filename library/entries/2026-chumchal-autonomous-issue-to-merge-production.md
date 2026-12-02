---
slug: 2026-chumchal-autonomous-issue-to-merge-production
title: "Measuring an Autonomous Issue-to-Merge Pipeline in Production"
status: accepted
domains: [ai_engineering]
source_type: academic
source_url: https://arxiv.org/abs/2612.01448
canonical_ids: ["arxiv:2612.01448"]
publisher_or_author: "Chumchal et al. — arXiv preprint"
published: 2026-12-01
captured: 2026-12-02
relevance:
  social_science: n/a
  ai_engineering: high
verification: verified
rationale: >-
  Squarely on lens 5 (observability, cost and latency monitoring) and lens
  7 (AI-assisted software development with measured results): rare,
  quantified production cost and autonomy data from five months of real
  deployment, plus a transferable negative result about instrumentation
  reliability.
---

# Measuring an Autonomous Issue-to-Merge Pipeline in Production

## Summary

The authors note that published cost figures for agentic software
engineering come almost entirely from benchmarks, which exclude reviewer and
user costs. They report costs from running an autonomous issue-to-merge
pipeline in production for five months against a live research
data-management application, triggered by a human applying a single issue
label. Reported billed cost: $961.24 (an earlier period cost $256.80,
available only as an estimate). Autonomy was measured by whether a human had
to commit before a change could merge, reconstructed from pre-squash
histories because squash-on-merge had erased the direct record; by this
measure, 67.9% of merged agent-authored pull requests needed no human
commit. Of the cost attributable to agent-authored requests, implementation
(generation) accounted for only 31.0% — the minority of the bill — while
review cost 0.9352 to 1.601 times implementation, after removing the cost of
reviewing human-authored work. Escalation strongly predicted the need for
human intervention: 76.0% of escalated requests needed a human commit versus
12.5% of the rest. The authors also report a negative instrumentation
result: the logging meant to answer their own reliability questions never
emitted anything in production — producer-side instrumentation did not
survive deployment, while observer-side instrumentation did.

## Why it matters

Rare real-world evidence (not a benchmark) that review, not generation, is
the larger cost component of running coding agents in production, and that
an escalation signal is a strong, cheap predictor of whether a human will
need to intervene — both directly usable for budgeting and triage when
operating agentic SDLC pipelines. The instrumentation finding is a specific,
transferable warning: verify that producer-side logging survives deployment
before relying on it, since observer-side instrumentation proved more
durable in this case.

## Verification notes

Fetched the arXiv abstract page directly (v1, submitted 1 Dec 2026). The
summary traces to its stated cost figures, autonomy percentage, and
escalation statistics; no independent corroboration was attempted beyond
the source text — first-reported result from a single studied deployment,
not necessarily representative of other pipelines or applications.

## Updates

None yet.

## Related entries

None yet.
