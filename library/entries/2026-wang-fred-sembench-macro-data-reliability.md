---
slug: 2026-wang-fred-sembench-macro-data-reliability
title: "FRED-SemBench: Evaluating Semantic Reliability in LLM Access to Macroeconomic Data"
status: accepted
domains: [social_science, ai_engineering]
source_type: academic
source_url: https://arxiv.org/abs/2612.38919
canonical_ids: ["arxiv:2612.38919"]
publisher_or_author: "Wilson Wang, Chandler Han, Peter Zhang — arXiv preprint (cs.CL)"
published: 2026-12-23
captured: 2026-12-25
relevance:
  social_science: high
  ai_engineering: high
verification: partial
rationale: >-
  Cross-domain. Social science lens 6 (AI applied to research): a concrete,
  evaluable benchmark and reliability finding for using LLMs to retrieve
  macroeconomic (FRED) data, directly usable by economists doing
  AI-assisted empirical work. ai_engineering lens 4 (evaluation/validation):
  separates retrieval failure from semantic data-access failure (wrong
  series/transformation/unit/time interpretation) and proposes a concept-
  contract layer that restores abstention behaviour raw retrieval suppresses.
---

# FRED-SemBench: Evaluating Semantic Reliability in LLM Access to Macroeconomic Data

## Summary

The authors introduce FRED-SemBench, a 200-question benchmark candidate
built on independently selected Federal Reserve Economic Data (FRED)
concepts, designed to separate plain retrieval failures from "semantic"
data-access failures — retrieving a technically valid value for the wrong
series, transformation, unit, or time interpretation. They also present
Iris, an ontology-backed semantic layer using versioned "concept contracts"
to link a user's intent to the correct provider series and metadata. In a
controlled comparison of an unaided model, the model with FRED/web access,
and the model with Iris, the authors report a reliability trade-off: raw
retrieval substantially improves numerical answering while suppressing the
model's willingness to abstain or ask for clarification when a question is
ambiguous. Within its pre-declared support set, Iris is reported to keep
the numerical gains, restore clarification behaviour, and achieve the
highest strict accuracy of the three conditions (unverified beyond the
fetched abstract). The authors argue macroeconomic data access should be
evaluated jointly on semantic correctness, boundary behaviour, coverage,
and operational cost — not numerical accuracy alone.

## Why it matters

For social-science readers: a directly usable warning and benchmark for
anyone using LLMs to pull macroeconomic series for research — plain web/API
retrieval looks more accurate but quietly suppresses the "I'm not sure which
series you mean" behaviour that catches misinterpretation (lens 6). For
ai_engineering readers: a concrete instance of the general RAG/tool-use
evaluation lesson that grounding access can trade accuracy for silent
misinterpretation, with a named architectural fix (concept contracts) a
builder could adapt to other structured-data domains (lens 4).

## Verification notes

Read via the fetched arXiv abstract page (WebFetch), not the full paper.
The 200-question benchmark design, the three-condition comparison, and the
accuracy/abstention trade-off finding are traced to the fetched abstract
text. Verification is `partial`: the benchmark's question set and the
"pre-declared support set" scoping for Iris were not independently checked
against the full paper.

## Updates

None yet.

## Related entries

None yet.
