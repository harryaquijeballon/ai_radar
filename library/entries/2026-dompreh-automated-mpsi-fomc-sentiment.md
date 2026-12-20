---
slug: 2026-dompreh-automated-mpsi-fomc-sentiment
title: "Automated Monetary Policy Sentiment Index (MPSI): A FinBERT-Driven Framework for Interpreting Central Bank Communications in the United States"
status: accepted
domains: [social_science]
source_type: academic
source_url: https://arxiv.org/abs/2612.23469
canonical_ids: ["arxiv:2612.23469"]
publisher_or_author: "Foster B. Dompreh — arXiv preprint (econ.GN)"
published: 2026-12-14
captured: 2026-12-20
relevance:
  social_science: high
  ai_engineering: low
verification: partial
rationale: >-
  An open-source, FinBERT-driven index that scores FOMC communications from
  dovish to hawkish, validated against the federal funds rate and tied to
  dollar-scale policy stakes — lens 5 (LLMs as research instruments for
  text-as-data measurement) with a concrete, reusable, publicly replicable
  method.
---

# Automated Monetary Policy Sentiment Index (MPSI): A FinBERT-Driven Framework for Interpreting Central Bank Communications in the United States

## Summary

The paper introduces the Monetary Policy Sentiment Index (MPSI), an
open-source measure that scores each FOMC communication from -100 (dovish)
to +100 (hawkish), combining a keyword lexicon grounded in the Taylor rule
with the FinBERT language model (weights 0.70/0.30 from a precision-weighting
rule in signal-extraction theory). Applied to 119 FOMC documents from
January 2020 to January 2026, the monthly index correlates at r = 0.689 with
the federal funds rate, averaging -21.4 during pandemic easing and +7.5
during the 2022–2023 tightening. A general-purpose financial language model
scores only 46.6% accuracy on held-out FOMC sentences; domain training
raises this to 64.1%. The author estimates that a five-basis-point change in
borrowing rates is worth about $16.5 billion a year on ~$33 trillion of
federal debt held by the public, and about $7.0 billion a year on ~$14
trillion of home mortgage debt. All results are regenerable from a public
replication package, with the index published at fedmpsi.com. (unverified:
the full calibration and regression specification beyond what the
abstract/HTML states.)

## Why it matters

A concrete, open, replicable measurement instrument for a core applied-macro
task (quantifying central-bank communication) with a stated validation
against an independent benchmark (the federal funds rate) and dollar-scale
policy stakes attached — directly usable by anyone doing text-as-data
research on monetary policy (lens 5), and a template for domain-adapting a
general LLM to a narrow measurement task.

## Verification notes

Claims traced to the arXiv abstract/HTML page content as fetched (method,
weights, correlation coefficient, accuracy figures, dollar estimates).
Verification is `partial`: the headline figures (r = 0.689, 46.6%/64.1%
accuracy, dollar-impact estimates) come directly from the fetched source
text, but no independent corroboration of the underlying regression or
replication package was attempted — a single, newly posted working paper
(submitted 14 Dec 2026) with no independent replication yet.

## Updates

None yet.

## Related entries

None yet.
