---
slug: 2026-zhang-yang-text-not-demand-ai-languages
title: "Text, Not Demand: Why Market Size Does Not Steer AI Progress across Languages"
status: accepted
domains: [social_science, ai_engineering]
source_type: academic
source_url: https://arxiv.org/abs/2612.09717
canonical_ids: ["arxiv:2612.09717"]
publisher_or_author: "Yukun Zhang, Ziting Yang"
published: 2026-12-06
captured: 2026-12-09
relevance:
  social_science: high
  ai_engineering: medium
verification: verified
rationale: >-
  High on lens 2/3 (economic development, digital technologies and digital
  inclusion): a quantified, multi-design analysis showing AI model quality
  across languages tracks available training text rather than market
  demand, with a derived policy subsidy schedule. Medium for ai_engineering
  lens 2/8: actionable context on what continued pretraining buys in
  under-resourced languages, though it is an economics analysis rather than
  a builder-facing engineering technique.
---

# Text, Not Demand: Why Market Size Does Not Steer AI Progress across Languages

## Summary
Across up to 109 languages and five pooled benchmarks (Global PIQA,
MMLU-ProX, Belebele, M-GATE, and the Artificial Analysis index covering 113
frontier models), the authors regress each model's error rate relative to
English on a text-availability measure (Common Crawl share) and on five
demand measures (speakers, AI users, internet users, WildChat and LMArena
conversation volume), with model fixed effects. A one-standard-deviation
larger Common Crawl share lowers log relative error by 0.308 for frontier
models and 0.175 across all 109 languages; demand measures are near zero or
wrong-signed once text is controlled for. Using adapter-base comparisons,
continued pretraining on a language cuts its relative error by about a
fifth (≈0.25 log points); related languages do not benefit. Disclosed
training-mix shares rise almost one-for-one with web text and do not
respond to AI usage; declared language support responds to demand, but a
standard-deviation increase in demand lowers log relative error by at most
0.011, versus about 0.236 for a standard-deviation increase in text. Public
interventions — bot-generated Wikipedia articles, repackaged open-web
corpora, government language programs — showed no measurable effect, and
models trained on that text carry under one token in a million on
OpenRouter. The authors estimate the median value of training on a
substantial corpus at $0.78 per million tokens in Spanish, $1.14 in Hindi,
and $2.44 in Yoruba, and argue the optimal per-word subsidy is at least an
order of magnitude higher for Swahili or Hindi than for Chinese under either
income- or usage-based weighting. Their policy recommendation: subsidize new
human-written text in low-resource languages and pay for its inclusion in
the widely used models that serve most traffic, since funding text alone
does not help if labs do not train on it.

## Why it matters
Gives this profile's digital-inclusion and connectivity lenses a quantified
answer to "why don't low-resource languages get better AI" — it is text
supply, not market size — plus a derived subsidy schedule a policymaker
could cite directly. For AI builders, it is a concrete, if indirect,
data point: continued pretraining is the lever that moves language quality
(~20% error reduction), while synthetic/bot-generated corpora and declared
support commitments are not, which is useful context when deciding where to
invest localization effort.

## Verification notes
Read from the arXiv HTML full text (arXiv:2612.09717, v1, submitted 6 Dec
2026, 13:31:04 UTC). All quantified figures (the regression coefficients,
the ~20% continued-pretraining error reduction, the per-million-token
values, the subsidy comparison) are stated directly in the paper text and
traceable to it. Verification is `verified` for the paper's own stated
results; no independent replication of the regressions was attempted this
run.

## Updates

- None yet.

## Related entries
None yet.
