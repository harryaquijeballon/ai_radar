---
slug: 2026-openai-water-electricity-ai-use
title: "How much water and electricity does AI use?"
status: provisional
domains: [social_science, ai_engineering]
source_type: primary
source_url: https://openai.com/index/how-much-water-and-electricity-does-ai-use/
canonical_ids: []
publisher_or_author: "OpenAI"
published: 2026-12-09
captured: 2026-12-11
relevance:
  social_science: high
  ai_engineering: medium
verification: unverified
rationale: >-
  First industry study (per OpenAI) quantifying both direct data-center
  water use and the water embedded in the electricity used per query, with
  median/average/p90 figures and a measured month-over-month efficiency
  trend — directly usable as an input to AI-infrastructure economics (lens
  3) and quantifying a resource externality relevant to lens 1/4 policy
  argument. Medium for ai_engineering: a resource/cost-observability
  disclosure (lens 5) rather than a transferable engineering technique.
  Vendor source: OpenAI's own measurement of its own fleet; treated as a
  self-reported figure, not independently audited.
---

# How much water and electricity does AI use?

## Summary

OpenAI estimates the resources used to answer a ChatGPT or Codex query in
July 2026, based on data from the data centers that handled those requests,
reporting median, average, and 90th-percentile figures because usage varies
with query complexity. It states this is the first industry study to report
both direct data-center water use and the water used to generate the
electricity consumed. Electricity per query: median 0.33 Wh, average 2.9 Wh,
90th percentile 2.7 Wh (the average exceeds the 90th percentile because a
small number of long, demanding jobs use much more power). Water at the
data center: median 0.002 mL, average 0.97 mL, 90th percentile 1.0 mL,
depending on cooling type (closed-loop systems use little ongoing water;
evaporative systems use more water but often less electricity). Indirect
water from electricity generation (U.S. sites only): median 0.91 mL,
average 11 mL, 90th percentile 11 mL. Emissions (U.S. sites only): median
0.15 g CO₂e, average 1.5 g, 90th percentile 1.5 g. From March to July 2026,
average electricity per query fell 27% and average data-center water use
fell 49%, mostly from software changes, even as queries used more tokens.
Stated limitations: the study covers about a quarter of OpenAI's inference
capacity, one month, U.S.-only grid water/emissions data, reflects local
grids rather than clean-energy purchases, and excludes model training
(about 2.43 Wh per query for one flagship model, separately), API traffic,
data-center construction, and chip manufacturing.

## Why it matters

Per-query resource figures with a measured efficiency trend (27%/49%
reduction in five months) give researchers and policy analysts a concrete,
citable quantity for AI's energy/water footprint as an economic input
(lens 3) rather than the usual directional claims — useful for anyone
modeling AI-data-center resource demand or arguing AI-and-climate policy
trade-offs (lens 1/4, complementing this week's separate arXiv finding on
the carbon cost of AI compute). For AI-engineering readers it is an example
of a vendor publishing resource-cost observability data at the per-query
level (lens 5), though the methodology and the efficiency-gain attribution
("mostly from software changes") are self-reported and not independently
verifiable from this source alone.

## Verification notes

Claims traced to OpenAI's own published page (source directly fetched); all
figures are self-reported by OpenAI about OpenAI's own infrastructure with
no independent audit available. The partial-fleet coverage (~25% of
inference capacity) and single-month window are stated by the source itself
and are retained here. Verification: `partial`; read every figure with the
vendor-source caveat in the rationale.

## Updates

None yet.

## Related entries

None yet.
