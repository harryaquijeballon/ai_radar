---
slug: 2026-fradkin-si-zervas-llm-personalization-routing
title: "The Value of Personalization in Large Language Model Responses"
status: accepted
domains: [social_science, ai_engineering]
source_type: academic
source_url: https://arxiv.org/abs/2611.37536
canonical_ids: ["arxiv:2611.37536"]
publisher_or_author: "Andrey Fradkin, Yan Si, Georgios Zervas — arXiv preprint (econ.GN)"
published: 2026-11-27
captured: 2026-11-30
relevance:
  social_science: medium
  ai_engineering: medium
verification: verified
rationale: >-
  Quantified estimate of how much of the value from matching LLM outputs to
  users comes from knowing the user versus knowing the prompt — on-lens but
  general context for lens 3 (digital/AI infrastructure economics,
  social_science) and for model-routing practice (ai_engineering), without
  a validated production deployment or engineering pattern beyond the
  routing-architecture comparison itself.
---

# The Value of Personalization in Large Language Model Responses

## Summary

The authors estimate how much value comes from matching large language
model responses to specific users and prompts, using estimated user
preferences to evaluate different model-routing strategies. A router that
uses both the prompt and the user's estimated preferences reaches a 65%
predicted win rate against a baseline that always serves the single model
with the highest average utility; a prompt-only router (no user
information) reaches 54% — meaning most of the measured gain comes from
knowing the user, not just the prompt. Routers that choose among already-
generated responses outperform routers that pick a model before
generation (which requires predicting what each model will produce).
Simply stating a user's preferences in the prompt performs about as well
as personalized routing on its own, and combining the two performs best.
Notably, the user-aware router achieves these gains while selecting models
with lower average benchmark scores than the "best" model — the authors
argue this shows routing across models with heterogeneous user-level fit
creates value that aggregate benchmark rankings miss. (unverified: exact
benchmark names, sample sizes, and statistical significance were not
independently read — figures are the paper's own abstract-stated results.)

## Why it matters

For AI-engineering readers, this is evidence that model-selection/routing
architectures benchmarked purely on aggregate leaderboard scores are
leaving measurable value on the table, and that response-level (post-hoc)
routing is a stronger design than model-level (pre-generation) routing —
relevant context for anyone building multi-model serving systems. For
social-science readers, it is a quantified economic result on where the
returns to personalization in AI-mediated digital markets actually come
from (user-level heterogeneity, not just prompt content), relevant to
digital-economy and AI-infrastructure analysis.

## Verification notes

Fetched the arXiv abstract page directly (arXiv:2611.37536, v1 submitted
27 Nov 2026, single version). The summary traces to the abstract's stated
design (user-preference estimation informing routing strategy evaluation)
and its headline quantitative findings (65% vs. 54% win rates; the
response-level-vs-model-level routing comparison; the lower-average-score
finding). No independent corroboration was attempted beyond the source
text — first-reported empirical result. The PDF could not be read as text
by the fetch tool (binary/compressed), so no claims beyond the abstract
were relied on.

## Updates

None yet.

## Related entries

None yet.
