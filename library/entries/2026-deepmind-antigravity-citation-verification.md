---
slug: 2026-deepmind-antigravity-citation-verification
title: "Accurate scientific data curation and citation verification with Google Antigravity"
status: accepted
domains: [ai_engineering]
source_type: primary
source_url: https://deepmind.google/blog/scientific-data-curation-citation-verification-with-google-antigravity/
canonical_ids: []
publisher_or_author: "Google DeepMind"
published: 2026-12-01
captured: 2026-12-02
relevance:
  social_science: low
  ai_engineering: high
verification: verified
rationale: >-
  Squarely on lens 8 (reliable research products): a deterministic,
  source-anchored verification mechanism for both data extraction and
  citation claims, with quantified precision/recall evaluation — the
  specific lesson lens 8 names (citation verification, document-grounding
  done rigorously).
---

# Accurate scientific data curation and citation verification with Google Antigravity

## Summary

Google DeepMind describes two Antigravity agent workflows. **Dataset
Curator**: a scientist and agent jointly design a target JSON schema
(measurements, units, experimental conditions, ontology mappings); an
orchestrator fetches full texts and supplements (open-access or
user-uploaded) and runs parallel subagents over batches of papers. Each
extracted value is stored with its verbatim source string and exact
location (page, table, figure, or spreadsheet cell). A viewer streams
extracted rows and lets a user click a cell to open the source with a
bounding box around the original data; the post states that built-in
verification deterministically checks that every curated item matches its
assigned source text or figure. **Citation Checker**: each bibliography
entry is matched against CrossRef, OpenAlex, and web search and flagged for
major or minor inconsistencies (reference-existence check); open-access full
texts of matched references are then retrieved and tested for whether they
actually support the claim attributed to them (claim-entailment check),
with unclear cases marked "Inconclusive" for human review. A companion
**Paper Finder** retrieves open-access PDFs/XMLs/figures by DOI, PMID,
PMCID, arXiv ID, or title, respecting rate limits and never accessing
paywalled content.

Reported evaluation: on 12 expert-curated benchmarks (1,036 papers),
Dataset Curator scored 0.65 mean F1 with Gemini 4 Carbon (~$1.05/paper) and
0.63 F1 with Gemini 4 Neon (~$0.38/paper), scored by precision/recall/F1
without LLM auto-raters. Citation Checker's reference-existence check, on
17 papers (969 references) with Gemini 4 Argon, reached 90.2% precision
(±0.7%) and 70.1% recall (±1.8%). Its claim-entailment check (Gemini 4
Carbon) reached 74.1% precision / 90.8% recall / 89.1% groundedness for
identifying attributed claims, and 95.1% precision / 76.2% recall / 86.0%
accuracy for verifying them.

## Why it matters

A directly transferable pattern for anyone building research or policy AI
products that must ground outputs in sources: anchor every extracted value
or claim to a verbatim source location, run a deterministic match check
rather than relying on the model to self-report confidence, and route
unclear cases to a human reviewer instead of resolving them automatically.
The quantified precision/recall figures give a concrete baseline for how
far such a pipeline is from fully automatic, source-grounded verification
today. Vendor source: this is Google DeepMind's own evaluation of its own
product; treat the reported precision/recall figures as a vendor-measured
ceiling rather than an independently audited benchmark.

## Verification notes

Fetched the DeepMind blog post directly — the primary source. The summary
traces to its stated mechanisms and quantified evaluation figures; no
independent corroboration was attempted beyond the source text — first-
reported result. As a vendor-published evaluation of the vendor's own
product, the benchmark construction and the "without LLM auto-raters"
scoring methodology are not independently audited here.

## Updates

None yet.

## Related entries

None yet.
