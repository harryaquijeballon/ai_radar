---
slug: 2026-kim-finbert-fomc-aspects
title: "FinBERT-FOMC-Aspects: An Aspect-Conditioned Sentiment Model for the Central Bank's Growth-Employment-Inflation Dilemma"
status: accepted
domains: [social_science]
source_type: academic
source_url: https://arxiv.org/abs/2612.18072
canonical_ids: ["arxiv:2612.18072"]
publisher_or_author: "Wonseong Kim — arXiv preprint"
published: 2026-12-11
captured: 2026-12-15
relevance:
  social_science: medium
  ai_engineering: n/a
verification: verified
rationale: >-
  Medium on lens 5 (LLMs as research instruments — text-as-data): a single
  fine-tuned FinBERT model conditioned on aspect (growth, employment,
  inflation) applied to FOMC minutes, with a reported accuracy/F1 figure and
  an external corroboration check against the Cleveland Fed's inflation-
  expectations series. Medium rather than high because it is a
  single-author, non-peer-reviewed preprint applying an incremental
  aspect-conditioning idea to an already-studied genre (central-bank tone
  classification), not a new capability.
---

# FinBERT-FOMC-Aspects: An Aspect-Conditioned Sentiment Model for the Central Bank's Growth-Employment-Inflation Dilemma

## Summary

Reframes FOMC sentiment classification as aspect-conditioned rather than
single-label: one fine-tuned FinBERT model takes an aspect name (growth,
employment, or inflation) paired with a sentence and returns that sentence's
sentiment for that specific aspect, rather than one sentiment score per
sentence. The model is trained on a labeled workbook of 10,500 sentence rows
(9,581 unique FOMC sentences), of which 1,405 rows are human-labeled and
9,095 are LLM-labeled in zero-shot mode. The trained model is then applied
to FOMC minutes from 2025-2026. On a sentence-grouped holdout set it reaches
0.879 accuracy and 0.798 macro F1 across the three aspects. The author
reports that the resulting inflation-aspect index tracks the Cleveland Fed's
inflation-expectations measure more closely than three widely used
aggregate sentiment models (unverified which three, beyond what the abstract
states).

## Why it matters

Gives researchers measuring central-bank communication a concrete,
lower-cost aspect-conditioning recipe — one model, prompted or input-tagged
by aspect, instead of training separate classifiers per dimension — plus a
usable external-validity check (comparison against a published
inflation-expectations series) that other text-as-data central-bank
projects could reuse as a benchmark.

## Verification notes

arXiv abstract page fetched directly (2026-12-15); author (Wonseong Kim),
submission date (11 Dec 2026, v1), and category (econ.GN) confirmed. Every
claim in the Summary — the aspect-conditioning method, the labeled-data
composition (10,500 rows, 1,405 human-labeled, 9,095 LLM-labeled), the
holdout accuracy/F1 figures, and the Cleveland Fed corroboration claim —
traces directly to the fetched abstract text. Full paper PDF not read at
capture. No independent corroboration attempted beyond the abstract itself:
single-author, not-yet-peer-reviewed preprint reporting its own method's
output; recorded as `verified` consistent with this project's treatment of
other abstract-traceable preprint captures.

## Updates

None yet.

## Related entries

[2026-macedosantos-copom-tone-llm](2026-macedosantos-copom-tone-llm.md) —
same genre (LLM-based central-bank communication tone measurement), applied
to a different central bank (US Fed vs Brazil's Copom) with a different
architecture (aspect-conditioned classifier vs weighted LLM framework).
