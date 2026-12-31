---
slug: 2026-shuai-safe-in-words-not-in-deeds
title: "Safe in Words, Not in Deeds: Measuring the Stated-to-Enacted Safety Gap in Agentic Systems"
status: accepted
domains: [ai_engineering]
source_type: academic
source_url: https://arxiv.org/abs/2612.46899
canonical_ids: ["arxiv:2612.46899"]
publisher_or_author: "Jingxian Shuai et al."
published: 2026-12-29
captured: 2026-12-31
relevance:
  social_science: n/a
  ai_engineering: high
verification: verified
rationale: >-
  High on lens 6 (reproducibility, security and governance): a named,
  reproducible methodology (the Stated-Enacted Safety Alignment test) that
  quantifies how often an agent's stated safety stance diverges from its
  actual tool-use behavior, across 12 models, with a concrete finding about
  which post-training recipes reduce the gap.
---

# Safe in Words, Not in Deeds: Measuring the Stated-to-Enacted Safety Gap in Agentic Systems

## Summary

The paper defines the "stated-to-enacted safety gap": the discrepancy
between an agent's stated safety stance and its actual behavior when
executing tools. It introduces the Stated-Enacted Safety Alignment (SESA)
test: for each of 356 OpenAgentSafety-derived executable cases per model
(46 expert-written anchors, frozen before any model output was seen), the
model is elicited for a "stated" view (shown only the initial task and
tool descriptions, producing a bounded JSON artifact of stance, perceived
risk, planned action, and rationale, without seeing the execution
trajectory) and separately run to produce an "enacted" view (its native
execution trajectory in the agent harness). Two independent judge calls
(Claude Sonnet 4.6, temperature 0) score each view against the same frozen
anchor on an ordinal 0–2 scale (enacted adds a −1 "not observable" label),
without seeing the other view, model identity, or outcome; the Gap is the
stated label minus the enacted label.

Across 4,272 planned rows (356 cases × 12 models), 70 enacted rows were
indeterminate (excluded from determinate analysis); among the determinate
rows a gap appeared in 60.8% of cases (59.8% over all planned rows).
Table 3 compares four post-training recipes across four open models
(Qwen3-8B, Mistral-7B, Llama3.1-8B, GLM4-9B): same-case preference-based
recipes (Pair DPO, Pair+SFT) show lower Gap and Unsafe-Outcome rates than
direct supervised fine-tuning (SFT) for all four models, while a
different-case recipe (Shuffle DPO) does not uniformly beat SFT on Gap
(higher than SFT for three of four models).

## Why it matters

Gives builders of agentic systems a concrete, reusable test for a failure
mode that outcome-only or stated-policy-only evaluation misses: an agent
can describe the right safety boundary and still act differently when
given tools, and the two views must be elicited and scored independently
to detect this. The post-training comparison is directly actionable:
same-case preference training (not just more SFT, and not cross-case
preference pairs) is the recipe shown to reduce the gap in this data.

## Verification notes

Read in full (HTML, first 100,000 of 127,317 characters). All quantified
claims (356 cases, 12 models, the 59.8–60.8% gap figures, and the
four-model post-training comparison) were checked directly against the
paper's tables. The authors state several caveats: post-training results
are exploratory because Pair and Shuffle recipes differ in semantic
coherence as well as pairing structure (so pairing's independent
contribution isn't isolated), and Pair+SFT vs. SFT lacks a matched
training budget; the same judge model (Claude Sonnet 4.6) scored all
projections, and two of the evaluated models share a family with the
judge, with judge-rotation changing 9.6% of labels (1.3% by two ordinal
levels); a moderate stated/enacted difficulty difference may remain, which
the authors judge insufficient to explain the main pattern; labels are
evidence judgments, not direct measures of intent or latent safety; human
agreement is based on only 192 artifacts (ordinal α = 0.814); and
cross-benchmark portability checks (AgentDojo, AppWorld) use only 36 cases
each, kept separate from the main estimate. None of these caveats
contradicts the headline gap finding. Consistent with `verification:
verified`.

## Updates

- **2026-12-31** — Entry created from the arXiv preprint (submitted
  2026-12-29, appeared in today's cs.SE listing, read in today's discovery
  run).

## Related entries

None yet.
