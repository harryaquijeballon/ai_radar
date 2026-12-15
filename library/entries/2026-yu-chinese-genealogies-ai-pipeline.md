---
slug: 2026-yu-chinese-genealogies-ai-pipeline
title: "An Automated Pipeline for Building Family Trees from Scanned Chinese Genealogies"
status: accepted
domains: [social_science, ai_engineering]
source_type: academic
source_url: https://arxiv.org/abs/2612.18159
canonical_ids: ["arxiv:2612.18159"]
publisher_or_author: "Yue Yu, Carol H. Shiue, Wolfgang Keller — arXiv preprint"
published: 2026-12-11
captured: 2026-12-15
relevance:
  social_science: high
  ai_engineering: medium
verification: verified
rationale: >-
  High on lens 6 (AI applied to social-science research): a concrete,
  evaluable pipeline that recovers structured kinship data for over 250,000
  individuals from scanned historical documents, validated against manual
  transcription (97% agreement) rather than merely demonstrated. Medium on
  ai_engineering lens 8 (data-analysis agents/pipelines with validation):
  the extraction-and-reconstruction architecture and its validation-against-
  ground-truth approach are a transferable pattern, though the paper is
  domain-specific (historical demography) rather than a general tooling
  contribution.
---

# An Automated Pipeline for Building Family Trees from Scanned Chinese Genealogies

## Summary

Presents an end-to-end automated pipeline for extracting family-tree data
from scanned Chinese genealogies (zupu). The pipeline combines
layout-specific reading of genealogy pages, extraction of structured
records, and reconstruction of generational links, designed to handle
kinship relationships shown spatially on the page and biographical entries
that span pages or sections. Applied to a random sample of 120 scanned
genealogies, it recovers information on more than 250,000 men. Compared
against a manually transcribed genealogy, the pipeline agrees on 97% of
father-son links, including cases involving adoption conventions; the
authors also report internal consistency checks within each book and
comparisons against historical demographic evidence. (Cross-listed from
cs.CV to econ.GN.)

## Why it matters

Historical-demography and economic-history researchers currently depend on
slow, expensive manual transcription to turn genealogical records into
usable kinship/lineage datasets; a validated pipeline reaching 97% link
accuracy against manual transcription — including an explicit error check
against independent demographic evidence — gives a usable, benchmarked
recipe for building large structured-data panels from a historically
important but hard-to-digitize source class. The extraction-plus-validation
architecture is also a transferable pattern for any AI-assisted archival
digitization project that needs more than a plausible-looking output.

## Verification notes

arXiv abstract page fetched directly (2026-12-15); authors (Yue Yu, Carol H.
Shiue, Wolfgang Keller), submission date (11 Dec 2026, v1), and categories
(cs.CV, cross-listed econ.GN) confirmed. Every claim in the Summary — the
pipeline's components, the 120-genealogy sample, the 250,000+ individuals
recovered, and the 97% father-son link agreement against manual
transcription — traces directly to the fetched abstract text. Full paper
PDF not read at capture. No independent corroboration attempted beyond the
abstract: the 97% figure is the paper's own reported validation result
against its own manual-transcription benchmark, not an external fact
requiring separate corroboration.

## Updates

None yet.

## Related entries

None yet.
