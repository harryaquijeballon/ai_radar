---
slug: 2026-peeters-agentic-data-integration-madi-lens
title: "Agentic Data Integration: Towards Understanding Agent-generated Code"
status: accepted
domains: [ai_engineering]
source_type: academic
source_url: https://arxiv.org/abs/2612.28639
canonical_ids: ["arxiv:2612.28639"]
publisher_or_author: "Ralph Peeters, Aaron Steiner, Christian Bizer — arXiv preprint (cs.CL, cross-listed cs.SE)"
published: 2026-12-17
captured: 2026-12-21
relevance:
  social_science: n/a
  ai_engineering: high
verification: partial
rationale: >-
  A concrete method (MaDI-Lens) for making large, hard-to-interpret
  agent-generated code auditable by segmenting and labeling it against a
  technique taxonomy, validated by inter-LLM agreement and human spot-check
  — directly usable for lens 2 (context/harness engineering) and lens 7
  (AI-assisted software development).
---

# Agentic Data Integration: Towards Understanding Agent-generated Code

## Summary

The paper observes that coding agents like Claude Code can build end-to-end
data integration pipelines that often beat human-designed ones on the
MaDI-Bench benchmark, but the generated code is large (one case reached
roughly 900 lines across dozens of files) and hard to interpret, with many
use-case-specific variants of known techniques. The authors present
MaDI-Lens, which splits agent-generated pipelines into functional units and
labels each with the data-integration technique it implements, using a
125-technique schema across six tasks (schema matching, value
normalization, blocking, entity matching, correspondence clustering, data
fusion); two LLMs annotate independently, aligned by cited code lines, with
a third LLM resolving disagreements. Key claims (unverified beyond the
fetched abstract, which is truncated before full results): across 42 agent
runs, the two annotating LLMs agreed on technique for 93% of jointly
identified functional units; a manual check of 30 sampled units found two
experts each confirmed 25 assignments and rejected at most two.

## Why it matters

Gives builders a transferable method for making opaque, large
agent-generated code auditable — segmenting it into functional units and
labeling each against a known-technique taxonomy, with measured
inter-annotator and human-validation agreement — applicable beyond data
integration to any domain where agents produce large, variant-heavy code
(lens 2, lens 7).

## Verification notes

Claims traced to the fetched arXiv abstract page (method, taxonomy, and the
specific agreement/validation figures); the page's own abstract is
truncated before its final sentence and before any end-to-end results on
MaDI-Bench itself. Verification is `partial`: figures come directly from
the source text as fetched; no independent corroboration or full-text read
was attempted this run.

## Updates

None yet.

## Related entries

None yet.
