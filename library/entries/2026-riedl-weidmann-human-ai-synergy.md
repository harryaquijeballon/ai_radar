---
slug: 2026-riedl-weidmann-human-ai-synergy
title: "Quantifying Human-AI Synergy"
status: accepted
domains: [social_science, ai_engineering]
source_type: academic
source_url: https://arxiv.org/abs/2611.36154
canonical_ids: ["arxiv:2611.36154"]
publisher_or_author: "Christoph Riedl, Ben Weidmann — arXiv preprint (cs.AI, cs.HC, econ.GN, q-fin.EC)"
published: 2026-11-26
captured: 2026-11-30
relevance:
  social_science: high
  ai_engineering: medium
rationale: >-
  A large-sample, causally designed framework separating solo ability,
  collaborative ability, and task difficulty when measuring human-AI
  performance — lens 1 (productivity measurement: challenges the common
  practice of measuring only net AI impact) for social_science, and lens 8
  (human-in-the-loop review patterns: who actually benefits from AI
  assistance) for ai_engineering.
verification: verified
---

# Quantifying Human-AI Synergy

## Summary

Most research on AI's effect on task performance measures only the net
change when people use AI, without separately modeling each person's solo
ability, their ability to collaborate with AI, and how hard the task is.
This paper builds a framework that estimates these quantities separately.
In a first study, 667 people answered 396 questions either alone or with
one of two large language models (11,008 answers total); the framework
finds synergy — gains beyond what would be expected from people simply
copying the AI's answers. In a second, larger dataset, 1,621 people
received one-way AI advice with explanations (65,840 answers); here the
framework finds gains only when the AI's advice was correct, and losses
when it was wrong. The authors argue collaborative ability is a distinct,
measurable trait: the best solo performers are not necessarily the people
who get the most out of working with AI. Their interpretation is that AI
acts as a substitute for solo ability but a complement to collaborative
ability, and that people who are better at inferring what the AI does and
doesn't know collaborate more effectively with it. (unverified: the full
statistical model and robustness checks were not read directly — the
summary above reflects the paper's own abstract-stated design and
findings.)

## Why it matters

For social-science readers, this directly complicates simple "AI raises
productivity by X%" narratives: the gains are concentrated in people with
a specific, measurable collaborative-ability trait, not evenly spread
across a population, and net-impact study designs that don't separate
this out will misattribute collaborative skill to AI capability or vice
versa. For AI-engineering readers building human-in-the-loop systems, it
is a measurement template for a question builders actually face —
whether a given AI-assistance feature will help a given user — rather than
a product-architecture pattern in itself.

## Verification notes

Fetched the arXiv abstract page directly (arXiv:2611.36154, v1 submitted
26 Nov 2026, single version, CC BY 4.0). The summary traces to the
abstract's stated study designs (two datasets, 667 and 1,621 participants,
11,008 and 65,840 answers respectively) and its two headline qualitative
findings (synergy beyond copying in study 1; advice-correctness-gated
gains/losses in study 2). No independent corroboration was attempted
beyond the source text — first-reported empirical result, no secondary
source to check it against. The PDF could not be read as text by the
fetch tool (binary/compressed), so no claims beyond the abstract were
relied on.

## Updates

None yet.

## Related entries

None yet.
