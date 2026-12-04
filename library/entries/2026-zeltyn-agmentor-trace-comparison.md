---
slug: 2026-zeltyn-agmentor-trace-comparison
title: "Trace Comparison for Actionable Diagnostics and Improvement of Agentic Systems"
status: accepted
domains: [ai_engineering]
source_type: academic
source_url: https://arxiv.org/abs/2612.04118
canonical_ids: ["arxiv:2612.04118"]
publisher_or_author: "Sergey Zeltyn, Iftach Shoham, Dany Moshkovich, Ido Levy, Inna Skarbovsky, Roy Abitbol, Segev Shlomov — arXiv preprint (IBM AgMentor)"
published: 2026-12-02
captured: 2026-12-04
relevance:
  social_science: n/a
  ai_engineering: medium
verification: partial
rationale: >-
  On-lens for lens 5 (observability and debugging): a component-by-component
  trace-diff method, deployed in IBM AgMentor, that finds the earliest
  divergence between a successful and a failed run rather than its downstream
  symptoms; the abstract gives one concrete recovery figure but leaves the
  broader "across three systems" result unquantified.
---

# Trace Comparison for Actionable Diagnostics and Improvement of Agentic Systems

## Summary

The paper presents comparison analytics deployed in IBM AgMentor. It treats a
successful run as a reference and, comparing a failed run against it
component by component, finds where the two first diverge rather than
diagnosing from downstream symptoms. Pooling these divergences across many
runs surfaces recurring failure patterns, and the system proposes changes
that a developer reviews, applies, and revalidates.

Reported results: in a backbone-model-migration scenario (CUGA on AppWorld),
swapping in a smaller, cheaper backbone model cost performance, and
trace-guided changes recovered roughly 40% of the loss. The abstract also
claims the technique "substantially improved" run-to-run consistency
(self-comparison) and, across three agentic systems, improved task success
and reliability generally — without stating exact figures for either claim.
The authors note the approach works best when failures stem from unreliable
behavior rather than a fundamental capability gap in the underlying model.

## Why it matters

A concrete, lower-effort alternative to inspecting full agent traces line by
line when diagnosing intermittent failures: anchor diagnosis to the first
point of divergence from a known-good run, not the symptom furthest
downstream. The one quantified case (~40% recovery after a backbone-model
swap) gives a usable data point for anyone weighing whether trace-diffing is
worth building versus the unquantified "broad" improvement claims, which
should be treated as directional rather than measured.

## Verification notes

Fetched the arXiv abstract page directly — the primary source for this
preprint. The one quantified claim (the ~40% recovery figure) traces directly
to the abstract; the broader self-comparison and three-system claims are
asserted without supporting numbers in the abstract text, so they are
recorded here as unquantified. No independent corroboration was attempted
(first-reported preprint).

## Updates

None yet.

## Related entries

None yet.
