---
slug: 2026-longobucco-procurement-corruption-llm-embeddings
title: "Open for All, Fit for One: LLM-Embeddings of Procurement Eligibility Requirements as Ex-Ante Corruption Risk Signal"
status: accepted
domains: [social_science, ai_engineering]
source_type: academic
source_url: https://arxiv.org/abs/2612.19432
canonical_ids: ["arxiv:2612.19432"]
publisher_or_author: "Andrea Longobucco, Federico Ravenda, Felix Alshut, Mihaly Fazekas, Javier Garcia-Bernardo, Daniele Montagnani, Andrea Raballo, Antonietta Mira, Joras Ferwerda"
published: 2026-12-11
captured: 2026-12-17
relevance:
  social_science: high
  ai_engineering: medium
rationale: >-
  High on competition, regulation and public policy (lens 4): a concrete,
  quantified method (LLM text embeddings of tender eligibility requirements)
  that detects corruption-risk signals before contract award rather than
  after, tested on 4,718 real Estonian procurement procedures with a
  measured ROC-AUC gain — directly usable by anti-corruption policy
  evaluation. Medium on AI-assisted research/reliable products (lens 8):
  a real embedding-based text-as-data application, though the engineering
  contribution is secondary to the policy result.
verification: verified
---

# Open for All, Fit for One: LLM-Embeddings of Procurement Eligibility Requirements as Ex-Ante Corruption Risk Signal

## Summary

Tests whether procurement corruption — specifically, eligibility requirements tailored to favor a particular firm, a common precursor to single bidding — can be detected before firms apply, rather than only after contract award as is standard practice. The authors use 4,718 Estonian open procurement procedures, combining structured tender metadata with the free text of eligibility requirements, encoded with the multilingual embedding model Qwen3-Embedding-8B. Structured, text-only, and combined feature sets are compared across five classifiers trained on earlier years and tested out-of-sample on 2020–2022.

Load-bearing findings: structured metadata alone cannot distinguish risky tenders from others in the same sector. Adding text embeddings of the eligibility requirements raises ROC-AUC substantially in that same-sector setting, by up to 0.25. The authors conclude tender documents carry early-warning signals usable to prioritize monitoring and audits before, not after, a contract is awarded.

## Why it matters

For competition and regulation research, this is a concrete, measured demonstration that unstructured procurement text contains detectable fraud/corruption signal that structured metadata misses — a +0.25 AUC gain is a large, actionable effect size, and the ex-ante framing (screening before award rather than auditing after) is the more policy-useful of the two. The out-of-sample, later-years test design (train on earlier years, test on 2020–2022) is a reasonable defense against overfitting, though it was not independently re-derived this run.

For AI-engineering purposes, this is a clean, real-world instance of embeddings-as-feature-engineering for a governance/anti-corruption application, reusable as a template for similar ex-ante risk-screening problems in other public-sector text corpora.

## Verification notes

Read via the arXiv abstract page (WebFetch), not the full paper. The dataset size (4,718 procedures), model (Qwen3-Embedding-8B), test design (train on earlier years, test 2020–2022), and the +0.25 AUC figure are the paper's own self-reported results, traced to the abstract text; no external corroboration is needed for the paper's own figures. Submission date (11 December 2026) and categories (cs.AI primary, cross-listed cs.CL, cs.CY, cs.LG, econ.GN) confirmed from the arXiv page.

## Updates

None yet.

## Related entries

None yet.
