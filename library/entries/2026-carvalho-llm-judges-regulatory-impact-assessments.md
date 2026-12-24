---
slug: 2026-carvalho-llm-judges-regulatory-impact-assessments
title: "Weighing the scales: Language models as judges of regulatory impact assessments"
status: accepted
domains: [social_science, ai_engineering]
source_type: academic
source_url: https://arxiv.org/abs/2612.37043
canonical_ids: ["arxiv:2612.37043"]
publisher_or_author: "de Carvalho et al."
published: 2026-12-23
captured: 2026-12-24
relevance:
  social_science: high
  ai_engineering: high
verification: partial
rationale: >-
  Lens 4 (social_science, competition/regulation and policy evaluation):
  tests whether LLMs can substitute for human reviewers of regulatory
  impact assessments, with a concrete and troubling finding (models score
  positively about two-thirds of the time where the human reference scored
  zero). Lens 4 (ai_engineering, LLM-as-judge validity): shows model-model
  agreement exceeding model-human agreement, a core validity warning for
  anyone using LLM judges as a proxy for human evaluation.
---

# Weighing the scales: Language models as judges of regulatory impact assessments

## Summary

Choosing a language model to evaluate regulatory impact assessments means
deciding which human judgment the model should reproduce. The authors
compare five LLMs against a human reference across 21 Brazilian regulatory
impact assessment reports and 50 evaluation criteria; three additional human
judges independently scored seven of those reports. The models agreed with
one another more than with the human reference. Where the reference gave a
score of zero, the models gave a positive score in about two-thirds of
evaluations. The human judges also disagreed among themselves, and the
model that agreed most with the reference agreed *least* with another human
judge (unverified in detail: the specific agreement statistics behind this
finding were not read beyond the abstract). The authors conclude that how
the human reference is chosen and disclosed is central to governing
automated evaluation, and that institutions should define how criteria are
interpreted and use that definition to guide selecting, adjusting, and
monitoring models.

## Why it matters

For social-science/policy audiences: a concrete empirical warning against
using LLMs as substitute reviewers for regulatory impact assessments without
first resolving which human judgment is the reference — human reviewers
themselves disagree, and model-model agreement does not imply agreement with
any specific human standard. For AI-engineering audiences: direct evidence
that LLM judges can cluster with each other while diverging from the human
standard they're meant to approximate, reinforcing that judge-panel
agreement is not validity.

## Verification notes

Read via the arXiv abstract page only (full PDF not fetched); the fetch
tool paraphrased rather than quoted the abstract verbatim. The headline
figures (21 reports, 50 criteria, 5 models, 3 additional judges, ~two-thirds
positive-where-zero) are as stated in the abstract; detailed agreement
statistics (in the paper's tables/figures) were not read, so verification is
partial.

## Updates

None yet.

## Related entries

None yet.
