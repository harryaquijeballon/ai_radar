---
slug: 2026-chopra-generative-ai-effort-opacity
title: "Not Worth the Effort: Generative AI and Effort Opacity in Collaborative Work"
status: accepted
domains: [social_science, ai_engineering]
source_type: academic
source_url: https://arxiv.org/abs/2612.00544
canonical_ids: ["arxiv:2612.00544"]
publisher_or_author: "Sahiba Chopra — arXiv preprint"
published: 2026-11-30
captured: 2026-12-02
relevance:
  social_science: high
  ai_engineering: high
verification: verified
rationale: >-
  High for social_science lens 1 (productivity measurement: a causal
  friction on realized AI productivity gains, challenging simple
  "AI raises output by X%" narratives) and high for ai_engineering lens 7
  (AI-assisted development: a measured, quantified effect on code review
  outcomes with a tested mitigation).
---

# Not Worth the Effort: Generative AI and Effort Opacity in Collaborative Work

## Summary

The author argues that generative AI creates "effort opacity": it makes the
traces of a contributor's effort in a piece of work less informative to a
reviewer, so reviewers cannot infer effort from the work itself and
reciprocate with less review effort — reducing the chance that AI-assisted
work gets the review it needs to develop. An observational study of code
from top GitHub projects (collectively over 1 million stars and 2 million
downstream dependencies), using a custom AI classifier to identify
AI-assisted contributions, found that AI-assisted work received about 25%
less detailed review feedback and was about 30 percentage points more
likely to be rejected, even after controlling for code quality. A
pre-registered experiment with software developers held the underlying code
constant while varying AI disclosure and visible evidence of contributor
effort: making substantial effort visible raised review priority even when
AI use was disclosed, and perceived contributor effort was the only measured
mediator with a statistically significant indirect effect on review
priority.

## Why it matters

For social_science: direct causal/quasi-causal evidence that realized
productivity gains from generative AI depend on social dynamics (how
reviewers respond to AI-assisted output), not just on the AI's own output
quality — a concrete complication for research or policy analysis that
treats AI adoption as a simple multiplier on output. For ai_engineering:
actionable evidence for teams running AI-assisted development at scale —
making contributor effort/process visible (not just disclosing AI use)
measurably changes how review is allocated, suggesting a concrete practice
(effort-visible PR descriptions, process logs) distinct from AI-disclosure
policies alone.

## Verification notes

Fetched the arXiv abstract page directly (v1, submitted 30 Nov 2026; also
confirmed via its cs.SE cross-listing). The summary traces to its stated
findings and quantified percentages; no independent corroboration was
attempted beyond the source text — first-reported result. The observational
study's classifier methodology, exact sample sizes (number of projects/PRs),
and the pre-registered experiment's sample size and effect sizes are not
given on the abstract page and are not independently corroborated here.

## Updates

None yet.

## Related entries

None yet.
