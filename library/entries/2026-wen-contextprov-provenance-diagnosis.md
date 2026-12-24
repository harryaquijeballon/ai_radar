---
slug: 2026-wen-contextprov-provenance-diagnosis
title: "ContextProv: Visual Diagnosis of Context Assembly Provenance in Multi-agent Systems"
status: accepted
domains: [ai_engineering]
source_type: academic
source_url: https://arxiv.org/abs/2612.37271
canonical_ids: ["arxiv:2612.37271"]
publisher_or_author: "Xiaolin Wen et al."
published: 2026-12-23
captured: 2026-12-24
relevance:
  social_science: n/a
  ai_engineering: medium
verification: partial
rationale: >-
  Lens 2/5 (harness and context engineering; observability): names a
  concrete failure mode — context assembly silently omitting or retaining
  wrong information across agents and time — and proposes a provenance
  schema plus a visual-analytics tool for diagnosing it, evaluated with
  developers rather than only a synthetic benchmark; medium because the
  evaluation is qualitative, with no quantified accuracy or time-saved
  metric reported.
---

# ContextProv: Visual Diagnosis of Context Assembly Provenance in Multi-agent Systems

## Summary

Multi-agent system (MAS) harnesses assemble each agent's context by
controlling when and how information becomes available and how it changes
during execution. The paper argues this process can silently omit necessary
information or retain incorrect information, causing task failures or
unnecessary cost — and that diagnosing such issues is hard because the
evidence is spread across agents and operations and changes over time. The
authors present ContextProv, a visual analytics system for understanding
context-assembly provenance and diagnosing related issues. It proposes a
"Context Assembly Provenance Schema" for consistent diagnosis across
different MAS, a pipeline that reconstructs provenance from execution traces
and screens for issues, and three coordinated views for exploration. The
evaluation covers a quantitative pass across seven traces, two case studies,
and interviews with experienced MAS developers; the authors report the
system helps developers understand context assembly and diagnose assembly
issues, but the abstract gives no specific accuracy or time-saved metrics
(unverified in detail: full numeric results were not read beyond the
abstract).

## Why it matters

Names a specific, under-discussed failure class — context assembly itself,
not just model output — and gives builders a schema and tool category to
diagnose it, which is directly useful for anyone whose multi-agent harness
is failing in ways that single-turn evals don't surface.

## Verification notes

Read via the arXiv abstract page only (full PDF not fetched); the fetch
tool paraphrased rather than quoted the abstract verbatim. No quantified
metric is given in the abstract to corroborate, so verification is partial
and the extent of the developer-study findings is flagged unverified above.

## Updates

None yet.

## Related entries

None yet.
