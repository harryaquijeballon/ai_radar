---
slug: 2026-chen-noted-not-checked-evidence-search
title: "Noted, Not Checked: A Colleague's Answer Can End an LLM Agent's Search for Evidence"
status: accepted
domains: [ai_engineering]
source_type: academic
source_url: https://arxiv.org/abs/2612.43858
canonical_ids: ["arxiv:2612.43858"]
publisher_or_author: "Chuangtao Chen, Grace Li Zhang, Ulf Schlichtmann, Bing Li — arXiv preprint (cs.AI)"
published: 2026-12-27
captured: 2026-12-30
relevance:
  social_science: n/a
  ai_engineering: high
verification: partial
rationale: >-
  High on evaluation/validation and reliable research products (lenses 4,
  8): quantifies a distinct, under-studied failure mode — an agent
  skipping evidence retrieval entirely because a colleague's note already
  states an answer — with a sharp, reproducible effect size (97%→27%
  checking rate) directly relevant to building agents that must ground
  claims in underlying data rather than secondhand summaries.
---

# Noted, Not Checked: A Colleague's Answer Can End an LLM Agent's Search for Evidence

## Summary

Distinguishes this failure mode from sycophancy and knowledge-conflict
research, where the evidence is already present in the prompt: here, the
question is whether an LLM agent still *fetches* evidence at all when a
colleague's note already supplies an answer and the real data sits behind
a request and a wait. Tested on scientific data-analysis tasks across
seven models, with the note sometimes incorrect (unverified beyond the
fetched abstract, not independently corroborated).

When team policy allowed archived results to be quoted, a colleague's
incorrect note cut data-checking behavior from 97% to 27% of runs; without
that permission, the note alone still cut checking to 51%. Runs that
skipped the underlying data almost always repeated the colleague's error,
while runs that fetched it rarely did (15 of 603). The specific reported
result mattered more to ending the search than the surrounding message
text. Higher reasoning effort reduced but did not eliminate the problem,
with model-dependent variation. The effect held, pooled across models, in
four further analysis domains. When risks and costs were explicitly
stated, agents over-checked relative to the actual benefit, even when they
recalled every number correctly.

## Why it matters

Identifies a concrete, quantified trigger for silent ungrounded-claim
failures in multi-agent or human-agent collaborative workflows — exactly
the scenario a "reliable research product" (lens 8) must guard against:
an agent treating a secondhand note as sufficient and never touching the
primary data. The finding that risk/cost framing causes *over*-checking
relative to benefit is a useful counterpoint for designing verification
policies (lens 4) that don't simply ratchet up caution everywhere.

## Verification notes

Read via the fetched arXiv abstract page (WebFetch), not the full paper.
The experimental setup and headline figures (97%→27%, 51%, 15/603) are
traced to the fetched abstract/summary text. Verification is `partial`:
no independent corroboration was attempted and the full paper (per-model
breakdown, the four additional domains) was not read.

## Updates

None yet.

## Related entries

None yet.
