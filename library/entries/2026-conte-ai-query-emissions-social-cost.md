---
slug: 2026-conte-ai-query-emissions-social-cost
title: "Greenhouse-Gas Emissions and the Social Cost of AI Queries"
status: accepted
domains: [social_science]
source_type: academic
source_url: https://arxiv.org/abs/2611.40350
canonical_ids: ["arxiv:2611.40350"]
publisher_or_author: "Marc N. Conte, Djallel Bouneffouf, Daniel T. Kaffine, Boyang Yu"
published: 2026-11-30
captured: 2026-12-08
relevance:
  social_science: high
  ai_engineering: n/a
verification: partial
rationale: >-
  Quantifies, with a stated dollar range, the climate externality per AI
  inference query as a function of model size, time, grid location, and
  local-vs-cloud deployment — a usable number and method for anyone costing
  AI's environmental externalities (lens 1), extending this library's
  existing AI-datacentre-environment coverage with a per-query rather than
  aggregate-datacentre estimate.
---

# Greenhouse-Gas Emissions and the Social Cost of AI Queries

## Summary

The authors combine experimental/theoretical estimates of electricity used
per AI inference query with causal estimates of marginal emissions rates
across US regions to estimate the climate externality of individual AI
queries. They find emissions per query vary widely by time of day, grid
location, and whether the model runs locally or in the cloud — a smaller
model run on a dirtier grid can emit more than a larger model on a cleaner
grid. Changing only the model, time, or location of an otherwise-identical
query could cut its emissions by about 85%. They estimate climate damages
(in 2020 USD) of $1,000–$29,000 per billion queries for locally-run models
and $62,000–$649,000 per billion queries for cloud-run models. Extrapolating
to a hypothetical scale of one quadrillion queries per year, they estimate
resulting inference emissions would be roughly 10% of 2025 global annual
emissions (unverified: this extrapolation rests on a stated hypothetical
query volume far above any confirmed current usage figure, and should be
read as a scale exercise rather than a current-emissions estimate).

## Why it matters

Gives researchers and policymakers a per-query, not just per-datacentre,
cost figure for AI's climate externality, plus a concrete, actionable lever:
the ~85% emissions reduction available from routing/timing/model choice
alone, without any change to model capability. That is a figure a policy
analyst could cite when evaluating carbon-pricing or disclosure proposals
for AI inference, and it complements this library's existing datacentre-level
environmental-economics coverage with a different unit of analysis.

## Verification notes

Claims traced to the arXiv abstract page (fetched directly); the full PDF
was not read, so the underlying emissions-rate methodology and damage-
function assumptions are not independently confirmed beyond the headline
figures in the abstract — hence `partial` verification. The one-quadrillion-
queries extrapolation is flagged above as a hypothetical scale exercise, not
a corroborated current estimate; no independent source was checked against
it. First appeared in the arXiv econ.GN listing on 2026-12-01, one day after
the 30 Nov 2026 submission timestamp — ordinary announcement lag, not a late
cross-post (only one version listed, no prior public appearance found).

## Updates

None yet.

## Related entries

[2026-bolanos-lamadrid-ai-datacenters-environment](2026-bolanos-lamadrid-ai-datacenters-environment.md) — related development: aggregate environmental/economic implications of AI data centres, versus this paper's per-query estimate.
