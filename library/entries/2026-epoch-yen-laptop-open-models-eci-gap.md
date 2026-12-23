---
slug: 2026-epoch-yen-laptop-open-models-eci-gap
title: "Frontier AI performance arrives in laptop-sized open models approximately 11 months later"
status: accepted
domains: [ai_engineering]
source_type: academic
source_url: https://epoch.ai/data-insights/laptop-open-models-eci-gap
canonical_ids: []
publisher_or_author: "Avery Yen — Epoch AI"
published: 2026-12-22
captured: 2026-12-23
relevance:
  social_science: n/a
  ai_engineering: high
verification: verified
rationale: >-
  High on lens 4/6 (independent measurement, antidote to vendor
  benchmarks): a quantified, methodologically transparent trend analysis
  of the open-vs-frontier capability gap for laptop-sized models, with a
  stated confidence interval, a dated projection, and a direct hands-on
  device test.
---

# Frontier AI performance arrives in laptop-sized open models approximately 11 months later

## Summary

Epoch AI finds that, since January 2024, the best open-weight models under 40 billion parameters have matched frontier capability on Epoch's Capabilities Index (ECI) an average of 11.2 months later (90% CI: 9.8–12.2 months) — meaning open models that fit on a 48GB MacBook Pro run roughly a year behind cloud-hosted frontier models. This lag has been widening: from 6.3 months in January 2024 to 16.2 months in December 2026, as under-40B open models' ECI trend (≈13.5 points/year) grows more slowly than the frontier's (≈17.2 points/year). Extrapolating the trend, the authors project a laptop-sized open model could match Claude Fable 5 around mid-2027 (90% CI: May–November 2027). Per-benchmark lags vary widely: ~6.4 months on Terminal-Bench 4.1, ~5.0 on FrontierCode 2.0, ~6.7 on CritPt v2, but ~28.5 months on SimpleQA Verified (offline factual recall). The authors also ran a roughly one-hour coding-agent task on a real 48GB M5 Pro MacBook Pro with three top small open models, all of which completed the task with generation speeds of 38.3–157.4 tokens/s, and checked quantization effects (e.g., Gemma 4 31B: 145.9 full precision vs. 145.4 at 4-bit QAT).

## Why it matters

This gives a concrete, uncertainty-quantified number for a question that matters directly to cost/deployment decisions: how far behind is a model you can actually run locally, and is that gap closing or widening? The answer here is widening, not closing (6.3 → 16.2 months since 2024), which cuts against a common "open models are catching up" assumption — but the per-benchmark breakdown matters more than the headline average: the gap is much smaller for coding/agentic tasks (5–7 months) than for offline factual recall (28.5 months), meaning the right conclusion depends heavily on what the laptop-sized model would actually be used for. The hands-on device test (real generation speeds, real quantization comparison) is a second, independent layer of evidence beyond the benchmark-trend extrapolation.

## Verification notes

Fetched and read directly from the Epoch AI post. All figures above (trend rates, confidence intervals, per-benchmark lags, device-test numbers) are as stated in the post; Epoch's own methodology (linear trend fitting through record-setting models) is disclosed in the post itself and is treated as transparent but not independently re-derived here. The authors themselves flag the trend-rate uncertainty (90% CI: 10.9–14.9 points/year) and the single-task limitation of the device test.

## Updates

None yet.

## Related entries

None yet.
