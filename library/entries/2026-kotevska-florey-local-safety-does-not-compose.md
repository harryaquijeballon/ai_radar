---
slug: 2026-kotevska-florey-local-safety-does-not-compose
title: "When Local Safety Does Not Compose: Measuring the Limits of Automated Risk Assessment for Cross-Institutional Agentic Systems"
status: accepted
domains: [ai_engineering]
source_type: academic
source_url: https://arxiv.org/abs/2612.08444
canonical_ids: ["arxiv:2612.08444"]
publisher_or_author: "Olivera Kotevska, David Florey, Steven Goldenberg, Natalie M. Isenberg, Reilly Raab, Malachi Schram, Nathan Oken Hodas"
published: 2026-12-05
captured: 2026-12-09
relevance:
  ai_engineering: high
  social_science: n/a
verification: verified
rationale: >-
  High on lens 6 (reproducibility, security and governance): a quantified
  inter-rater-reliability study showing AI systems can describe composed,
  cross-institutional agentic risk consistently but cannot reliably judge
  whether existing governance frameworks cover it — a concrete limit on
  how far automated risk assessment can be trusted without a human
  adjudicator.
---

# When Local Safety Does Not Compose: Measuring the Limits of Automated Risk Assessment for Cross-Institutional Agentic Systems

## Summary
The paper asks whether AI systems can reliably apply a risk codebook to
agentic AI deployments that span institutions — planning agents at one
facility driving HPC workflows at another, federated learning linking model
state across labs, autonomous experiments controlling physical instruments —
where safety guarantees for individual components do not automatically hold
once combined. The authors define ten campaign-level risk motifs and
measure codebook execution through a fixed protocol: nine annotation runs
from three AI developers, a 24-case corpus, AI adjudication of all 123
disagreements, and an expert reference from a co-author. Descriptive fields
(where systems read and summarize the sources) reach Krippendorff's alpha
of 0.46–0.74, but coverage-adequacy judgments (whether an existing
governance framework actually covers a composed risk) reach only 0.41,
below the 0.67 threshold typically used for even tentative conclusions.
Removing source retrieval from the pipeline drops coverage agreement to
0.18 — chance level — while adding structured adjudication raises it to
0.60 (though several factors vary at once in that comparison).
Expert-adjudicator concordance ranges 47–77% depending on which developer's
system served as adjudicator, and where adjudicators disagree with the
expert reference, they are systematically more permissive — treating
composed risks as already covered when the expert would not. The authors
conclude AI can help triage and characterize agentic risk, but humans must
remain responsible for judging whether governance coverage is adequate.

## Why it matters
A concrete limit on how far cross-institutional agentic-risk assessment can
be automated: AI systems are reasonably consistent at describing what a
composed, multi-institution agentic deployment does, but unreliable — and
systematically biased toward "it's already covered" — when judging whether
governance frameworks actually address the composed risk. For anyone
designing a governance or audit process for agentic systems that cross
organizational boundaries, this is a specific, quantified argument for
keeping a human adjudicator in the coverage-adequacy step even where
automation handles the descriptive triage.

## Verification notes
Read from the arXiv abstract page (arXiv:2612.08444, cs.MA, submitted 5 Dec
2026). The Krippendorff's alpha values, the source-retrieval ablation
figure, the structured-adjudication figure, and the expert-concordance
range are stated directly in the abstract and traceable to it.
Verification: `verified` for the stated study results; independent
replication not attempted this run.

## Updates

- None yet.

## Related entries
None yet.
