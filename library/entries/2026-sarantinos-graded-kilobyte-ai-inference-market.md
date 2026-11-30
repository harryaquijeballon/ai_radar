---
slug: 2026-sarantinos-graded-kilobyte-ai-inference-market
title: "The Graded Kilobyte: Assembling a Commodity Market for AI Inference"
status: accepted
domains: [social_science, ai_engineering]
source_type: academic
source_url: https://arxiv.org/abs/2611.35740
canonical_ids: ["arxiv:2611.35740"]
publisher_or_author: "Nicholas R. Sarantinos — arXiv preprint (econ.GN, cs.AI, cs.GT)"
published: 2026-11-26
captured: 2026-11-30
relevance:
  social_science: medium
  ai_engineering: medium
verification: partial
rationale: >-
  A market-design proposal for pricing and quality-certifying AI inference
  as a commodity — on-lens but speculative and untested for both lens 3/4
  (social_science: AI/compute infrastructure as an economic input, and
  competition economics of AI) and lens 4/6 (ai_engineering: evaluation
  methodology and governance via independent grading), matching the
  "early, unvalidated" medium criterion on both profiles rather than
  clearing high.
---

# The Graded Kilobyte: Assembling a Commodity Market for AI Inference

## Summary

The author argues that AI inference today is sold in units that are hard
to compare across providers and poorly aligned with what buyers actually
want, and that AI inference quality is a "credence good" — buyers often
cannot reliably judge quality even after receiving an answer. The proposed
fix has two parts: (1) a standardized meter — price per kilobyte of
zstd-compressed output, leaving input and reasoning tokens unmetered, so
the measurement is reproducible by anyone and padding output does not pay;
and (2) an independent "expert" institution that grades models and sellers
using procedurally generated benchmarks (so there is no fixed, leakable
test set) and live probes with known answers mixed into production
traffic, feeding routing decisions. On this base, the author argues a
market — the "Graded Kilobyte" — would form, with later stages including a
quality-adjusted price index, forward and requirements contracts,
auctions, and an exchange whose forward curve would price the pace of AI
progress. The author extends the same credence-good framing to AI safety,
arguing the same independent expert should publish third-party safety
measurements, and that existing commodity-market regulation could apply
without new legislation. (unverified: this is a conceptual/design proposal
with no implemented system, pilot, or empirical test described in the
abstract.)

## Why it matters

For AI-engineering readers, the procedurally-generated-benchmark-plus-
live-probe grading design is a concrete (if untested) proposal for solving
benchmark contamination and credence-good evaluation problems that recur
across this profile's evaluation lens. For social-science readers, it is
a worked framework for thinking about AI compute/inference as a commodity
input with its own price-discovery and market-structure problems —
relevant to analyses of AI infrastructure economics and the competition
economics of foundation models, though it remains a proposal rather than
an implemented or empirically tested mechanism.

## Verification notes

Fetched the arXiv abstract page directly (arXiv:2611.35740, v1 submitted
26 Nov 2026, single version). The summary traces to the abstract's stated
two-part design (the compressed-kilobyte meter; the procedurally-generated-
benchmark-plus-live-probe grading expert) and its extensions (price index,
contracts, exchange, safety-grading, regulatory framing). No load-bearing
empirical claim exists to corroborate — the paper is explicitly a design
proposal, not a reported result, which is why verification is marked
partial rather than verified. The PDF could not be read as text by the
fetch tool (binary/compressed), so no claims beyond the abstract were
relied on.

## Updates

None yet.

## Related entries

None yet.
