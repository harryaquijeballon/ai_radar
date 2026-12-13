---
slug: 2026-li-epoch-context-cache-efficiency
title: "Open-weight models store 2.3× more context tokens per GB of memory per layer each year"
status: accepted
domains: [ai_engineering]
source_type: academic
source_url: https://epoch.ai/data-insights/context-cache-efficiency-open-models
canonical_ids: []
publisher_or_author: "Jason Li — Epoch AI"
published: 2026-12-10
captured: 2026-12-13
relevance:
  social_science: n/a
  ai_engineering: high
verification: verified
rationale: >-
  High on lens 2 (harness and context engineering): an independent,
  methodologically explicit measurement (79 models, explicit exclusions,
  a fitted trend with confidence intervals) naming the specific
  architectural lever (attention design, not parameter count) that drives
  long-context memory cost, with direct implications for model and
  precision choice in long-context serving — not a vendor benchmark.
---

# Open-weight models store 2.3× more context tokens per GB of memory per layer each year

## Summary

Epoch AI measured how many context tokens a single transformer layer can
store per GB of GPU memory, at 8-bit precision, for a 131,072-token
request (or a model's maximum context if shorter), across 79 open-weight
models with at least 10 billion parameters released since 18 July 2023.
Data came from Hugging Face model configuration files and reference code;
only the main text model's KV-cache is counted (vision/audio/
speculative-decoding components excluded), cache shared across layers is
counted once, and sliding-window/recurrent layers count only their
retained window or fixed state. Fitting a line to the log of tokens per
GB per layer against release date gives an overall trend of about 2.3x
improvement per year (90% bootstrap CI: 1.9x-2.7x); the six record-setting
"frontier" releases improve at about 3.2x per year; China-based developers
improve at about 2.7x per year versus 2.0x for others (falling to about
2.1x for the China group if two older Alibaba multi-head-attention models
are excluded). The gain is attributed mainly to attention design: in 2024
most sampled models used grouped-query attention, versus only two of 32
in 2026. As a loose, non-measured corroborating signal, the post also
notes that closed-model cached-input pricing has fallen at a comparable
pace (Anthropic's Opus cached-input price from $0.50 to $0.20 per million
tokens; OpenAI's cache-read price from 50% to roughly 5% of its uncached
input price, about 3x per year).

## Why it matters

Gives builders choosing a model for long-context agent or RAG workloads a
concrete, architecture-level variable to compare (cache bytes per token
per layer, not just parameter count or headline context length) and a
quantified base rate (~2.3x/year) against which to judge whether a
specific model's long-context efficiency claim is ahead of, at, or behind
trend — directly actionable for context/memory engineering (lens 2) and a
counterweight to vendor-stated context-window numbers that don't disclose
memory cost.

## Verification notes

Claims traced directly to the fetched Epoch AI data-insight post (by
Jason Li, published 10 December 2026). The methodology (79-model sample,
inclusion/exclusion rules, the log-linear trend fit with a 90% bootstrap
CI), the headline and sub-group growth rates, the attention-design
breakdown (grouped-query-attention adoption counts), and the closed-model
pricing figures are all stated directly on the page by Epoch AI, an
independent measurement organization with no commercial stake in any
single model's result; no further independent corroboration was
available or needed beyond the page's own disclosed methodology and
confidence interval. Verification: `verified`.

## Updates

None yet.

## Related entries

None yet.
