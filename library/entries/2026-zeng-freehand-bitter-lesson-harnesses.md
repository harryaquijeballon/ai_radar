---
slug: 2026-zeng-freehand-bitter-lesson-harnesses
title: "Freehand: The Bitter Lesson Comes to Agent Harnesses"
status: accepted
domains: [ai_engineering]
source_type: academic
source_url: https://arxiv.org/abs/2612.02442
canonical_ids: ["arxiv:2612.02442"]
publisher_or_author: "Zeng et al. — arXiv preprint"
published: 2026-12-01
captured: 2026-12-02
relevance:
  social_science: n/a
  ai_engineering: high
verification: verified
rationale: >-
  Squarely on lens 1/2 (agent architecture, harness engineering): a named
  mechanism with stated trade-offs (harness-imposed structure helps weak
  models but constrains frontier ones) and quantified head-to-head results
  against first-party harnesses.
---

# Freehand: The Bitter Lesson Comes to Agent Harnesses

## Summary

The authors argue that Rich Sutton's "Bitter Lesson" — that built-in human
knowledge helps AI systems early on but general methods eventually surpass
it — now applies to agent harnesses. They characterize mainstream harnesses
(Codex, Claude Code, Gemini CLI, and others) as making many decisions for
the model in advance: prompts that prescribe an approach, fixed tool suites
and timeouts, and compaction thresholds governing what is remembered. These
presets help weaker models but constrain frontier ones, in the authors'
framing.

They introduce Freehand, a harness built on one principle: give the model a
shell, its own memory, and a usage meter, then let it decide the rest.
Across five domains and three frontier model families, Freehand scores
higher, costs less, and runs faster than the compared harnesses: it
outperforms the first-party harnesses of Codex, Claude Code, and Gemini CLI
in all 11 tested settings, averaging 5.1 points higher at 49% lower cost; in
a controlled rerun, the other harnesses took 17–62% longer. It also beats
OpenCode, Pi, DeepSeek Harness, and a bash-only harness that still fixes its
workflow and timeouts. With lower-tier (weaker) models, however, the authors
report that first-party harnesses perform better than Freehand. Their
conclusion: as models get stronger, the best harness is the one that decides
the least.

## Why it matters

A direct, falsifiable claim about where harness-imposed structure helps
versus hurts, with a stated boundary condition (model strength) rather than
a universal prescription — useful for deciding how much workflow/tool
scaffolding to build into a harness depending on which model tier it will
run. Read alongside the same day's IBM Research CUGA/VAKRA post (see Related
entries), which finds the opposite for a weaker open model (GPT-OSS-120B):
the two results are not necessarily in tension once model strength is held
fixed, but they jointly caution against a one-size-fits-all harness
philosophy.

## Verification notes

Fetched the arXiv abstract page directly (v1, submitted 1 Dec 2026). The
summary traces to its stated method and headline quantitative findings; no
independent corroboration was attempted beyond the source text — first-
reported result. "Frontier" and "lower-tier" model categorization and the
five evaluation domains are not independently audited here.

## Updates

None yet.

## Related entries

- [2026-ibmresearch-cuga-vakra-harness-config](2026-ibmresearch-cuga-vakra-harness-config.md) — contrasting finding: configuration-heavy harnesses help a weaker open model.
