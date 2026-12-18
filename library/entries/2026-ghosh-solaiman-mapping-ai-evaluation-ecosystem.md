---
slug: 2026-ghosh-solaiman-mapping-ai-evaluation-ecosystem
title: "Mapping the AI Evaluation Ecosystem: Expertise, Access and Openness"
status: accepted
domains: [ai_engineering]
source_type: primary
source_url: https://huggingface.co/blog/mapping-evaluation-ecosystem
canonical_ids: []
publisher_or_author: "Avijit Ghosh, Irene Solaiman — Hugging Face Policy Team / EvalEval Coalition"
published: 2026-12-17
captured: 2026-12-18
relevance:
  social_science: n/a
  ai_engineering: high
verification: verified
rationale: >-
  High on evaluation/deterministic guardrails (lens 4) and
  reproducibility/security/governance (lens 6): a concrete, quantified
  census of third-party AI evaluators (72 organizations) showing who gets
  pre-release model access and who publishes their tools, with named
  disparities (US/UK concentration, commercial-vs-academic access,
  safety-domain-vs-fairness/child-safety access gaps) and specific,
  partially-disclosable independence criteria — directly usable for
  anyone assessing or designing third-party evaluation programs.
---

# Mapping the AI Evaluation Ecosystem: Expertise, Access and Openness

## Summary

Hugging Face's Policy Team, drawing on EvalEval Coalition work and
evaluator convenings, built a "Third-Party AI Evaluator Rolodex" — an
interactive directory of 72 organizations compiled from developer system
cards, evaluator reports, public announcements, and documented evaluation
partnerships, cross-referenced against what each organization publishes
on GitHub and the Hugging Face Hub.

**Access.** 31 of 72 organizations had documented pre-release or embedded
model access; only 6 had embedded access, and all 6 worked with Anthropic,
OpenAI, or both. The US and UK headquartered 25 of those 31 (81%).
Organizations focused on red-teaming, safeguards, or monitoring had access
far more often (15 of 19) than those focused on child/consumer safety,
societal harms, fairness, or language/regional contexts (1 of 16).
Commercial firms held 20 of the 31 access arrangements; none of the five
academic groups had access, with cost cited as a barrier.

**Geography and representation.** 36 organizations are US-headquartered,
7 UK-headquartered; none of the four India/Latin America/Africa-based
organizations had documented access; 12 of the 14 AI Evaluator Forum
members are US-headquartered; none of the eight US developers analyzed
publicly named a China-headquartered evaluation partner.

**Openness.** 20 organizations (28%) published both benchmarks and
evaluation tools, 34 (47%) published some resources, 18 published
neither. Access and openness anticorrelate by sector: only 2 of 28
commercial firms published both resource types, versus all five academic
groups. A cited October 2026 analysis found model-specific safety results
for only 3.6% of releases from nine leading Chinese developers.

**Recommendations.** Disclose third-party evaluation terms (evaluator
selection, funding, access scope, publication restrictions); the authors
state 10 of 13 institutional conditions for evaluator independence can be
fully disclosed without releasing sensitive materials; select evaluators
with expertise matched to the specific deployment context.

## Why it matters

For evaluation design (lens 4), this is a rare attempt to quantify *who
actually evaluates frontier models* rather than just what gets evaluated —
useful for anyone designing or commissioning a third-party evaluation
program, since the access/domain mismatch (red-teaming over-resourced,
fairness/child-safety under-resourced) is a concrete gap to correct for.

For governance (lens 6), the disclosure checklist (evaluator selection,
funding, access scope, publication restrictions — 10 of 13 criteria
disclosable without sensitive-material risk) is a directly implementable
transparency standard, not just a diagnosis of the problem.

## Verification notes

Read via WebFetch summarization of the published post; the directory's
construction method and all percentage/count figures above are traced to
the source's own stated methodology and results. No external corroboration
is needed for the source's own census of its own compiled directory; the
underlying "Rolodex" directory itself was not independently cross-checked
organization-by-organization in this session.

## Updates

None yet.

## Related entries

None yet.
