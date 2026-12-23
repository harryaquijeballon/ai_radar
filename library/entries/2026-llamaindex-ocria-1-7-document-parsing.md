---
slug: 2026-llamaindex-ocria-1-7-document-parsing
title: "Introducing OCRia-1.7"
status: accepted
domains: [ai_engineering]
source_type: primary
source_url: https://www.llamaindex.ai/blog/introducing-ocria-1-7
canonical_ids: []
publisher_or_author: "LlamaIndex"
published: 2026-12-17
captured: 2026-12-23
relevance:
  social_science: n/a
  ai_engineering: medium
verification: verified
rationale: >-
  Medium on lens 8 (reliable research products: document-grounding done
  rigorously): two concrete, named error-correction techniques for
  document parsing (merged-cell re-reading, gridline-based axis
  correction) with quantified before/after benchmark gains. Discounted
  per the framework-vendor-promotion policy, but the specific failure
  modes and fixes generalize beyond this one product.
---

# Introducing OCRia-1.7

## Summary

LlamaIndex released OCRia-1.7, its newest document-parsing model family, in two sizes powering LlamaParse's Agentic (4B) and Cost Effective (2B) tiers. The release names two concrete error-correction techniques: an error-detection step that checks tables for columns merged into one cell and re-reads the table to recover the separate columns when this is found, and a chart-correction step that uses a PDF's own gridlines and axis labels to correct small offsets in vertical-axis values that would otherwise distort every extracted data point. On the authors' ParseBench-2 (0–100), the Agentic tier's overall score rose from 87.49 to 90.09 (first time crossing 90), with charts rising from 77.33 to 83.60 and tables from 89.94 to 92.36; the Cost Effective tier rose from 86.02 to 88.22 overall, now scoring 0.73 points above the previous Agentic generation at 70% fewer credits per page. The post claims both tiers outperform every general-purpose vision model on its leaderboard in overall accuracy.

## Why it matters

The two named techniques are transferable regardless of which parsing model a team uses: (1) detecting a specific, mechanically identifiable failure signature (merged columns) and triggering a targeted re-read rather than accepting the first pass, and (2) using a document's own structural metadata (gridlines, axis labels) as a correction signal for numeric extraction rather than trusting the vision model's raw read. Both are concrete instances of the general "validate and correct, don't just extract" pattern lens 8 asks for in document-grounded research/data pipelines. The quantified gains being concentrated in charts (the hardest, most error-prone category) rather than evenly spread is a useful prioritization signal for anyone building their own document-parsing evaluation.

## Verification notes

Fetched and read directly from the LlamaIndex post. All quantified figures (ParseBench-2 scores, credit costs) are as stated; ParseBench-2 is the vendor's own benchmark, not independently reproduced, and the "outperforms every general-purpose vision model" claim is the vendor's leaderboard framing, not independently checked. Vendor/framework-promotion discount applies per `profiles/ai_engineering/sources.md`.

## Updates

None yet.

## Related entries

- [2026-jetwani-vlm-parsing-reward-design](2026-jetwani-vlm-parsing-reward-design.md) — companion LlamaIndex post, three days earlier, on the training methodology behind this model family's VLM parsing capability.
