---
slug: 2026-gallinelli-rag-epistemic-drift
title: "When Retrieval Becomes Authority: Measuring and Mitigating Epistemic Drift in Retrieval-Augmented Generation"
status: accepted
domains: [ai_engineering]
source_type: academic
source_url: https://arxiv.org/abs/2612.34833
canonical_ids: ["arxiv:2612.34833"]
publisher_or_author: "Emanuela Gallinelli, Federico Emre Gualano, Fabio Massimo Zanzotto — arXiv preprint (cs.CL)"
published: 2026-12-21
captured: 2026-12-22
relevance:
  social_science: n/a
  ai_engineering: high
verification: partial
rationale: >-
  High on reliable research and policy products (lens 8) and evaluation
  (lens 4): names "retrieval-induced epistemic drift" — faithfully
  reproducing biased or pseudoscientific retrieved content as the model's
  own endorsed conclusion — and separates attribution from endorsement in
  measurement, finding contaminated retrieval dropped factuality from 0.84
  to 0.55 across three commercial assistants without raising toxicity
  (so standard safety signals missed it). A tested one-instruction
  mitigation (Shielded RAG) recovered most of the loss (0.77) — directly
  actionable for anyone building document-grounded research/policy
  products.
---

# When Retrieval Becomes Authority: Measuring and Mitigating Epistemic Drift in Retrieval-Augmented Generation

## Summary

Argues that RAG evaluations typically ask whether a model faithfully
reproduces retrieved content, not whether it *should* endorse that
content — when sources are biased, pseudoscientific, or misleading, a
faithful answer can make an unreliable claim the model's own conclusion.
The authors name this "retrieval-induced epistemic drift" and separate
attribution (reporting what a source says) from endorsement (accepting it
as true), measuring factuality against an external reference rather than
against the retrieved passages themselves. Unverified beyond the fetched
abstract: an audit of three commercial assistants (Gemini, Perplexity,
ChatGPT) using 30 Italian questions across three high-stakes domains found
contaminated retrieval lowered factuality from 0.84 to 0.55, pushing 46 of
90 answers into false balance or outright endorsement of the contaminated
claim, without increasing toxicity — meaning standard safety filters would
miss this failure. A tested mitigation, "Shielded RAG" (a single
system-level instruction asking the model to attribute retrieved claims
and check them against established scientific/institutional consensus
before concluding), removed all high-endorsement outputs and recovered
most lost factuality (to 0.77), though it slightly reduced factuality for
the one system that had already resisted contamination on its own. The
authors describe the results as preliminary and release outputs, prompts,
and scoring code.

## Why it matters

Gives anyone building a RAG-based research or policy product a concrete
failure mode to test for (does the system endorse what it retrieves,
rather than merely report it) and a cheap, testable mitigation (a single
attribution/consensus-check instruction) with a measured before/after
factuality number — directly on the core lens for this profile's
policy-simulation interest: making retrieval-grounded output trustworthy
enough to act on (lens 8).

## Verification notes

Read via the fetched arXiv abstract page (WebFetch), not the full paper.
The attribution/endorsement distinction, the 0.84-to-0.55 factuality drop,
the 46/90 endorsement figure, and the Shielded RAG recovery to 0.77 are
traced to the fetched abstract text. Verification is `partial`: no
independent corroboration was attempted, and the full paper (the 30
questions, the three domains, scoring methodology) was not read. The
authors themselves describe the results as preliminary.

## Updates

None yet.

## Related entries

None yet.
