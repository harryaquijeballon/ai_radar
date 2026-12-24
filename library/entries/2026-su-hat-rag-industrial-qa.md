---
slug: 2026-su-hat-rag-industrial-qa
title: "HAT-RAG: A Hierarchical Agentic Retrieval-Augmented Generation Framework for Reliable Industrial Knowledge Question Answering"
status: accepted
domains: [ai_engineering]
source_type: academic
source_url: https://arxiv.org/abs/2612.37492
canonical_ids: ["arxiv:2612.37492"]
publisher_or_author: "Hanqi Su et al."
published: 2026-12-23
captured: 2026-12-24
relevance:
  social_science: n/a
  ai_engineering: high
verification: partial
rationale: >-
  Lens 8 (reliable research/policy products; RAG done rigorously): a
  training-free, four-agent hierarchical RAG pipeline with quantified
  accuracy/precision gains over baselines on two held-out benchmarks, plus
  its own LLM-driven benchmark-generation-and-audit pipeline — a concrete,
  transferable pattern a builder could apply this quarter.
---

# HAT-RAG: A Hierarchical Agentic Retrieval-Augmented Generation Framework for Reliable Industrial Knowledge Question Answering

## Summary

HAT-RAG addresses a common industrial problem: engineers spend significant
time searching large technical-document collections, and general LLMs
underperform on specialized queries, lack access to proprietary domain data,
and hallucinate. The framework turns unstructured documents into a queryable
knowledge base using four specialized LLM agents that organize documents,
interpret queries, retrieve content through coarse-to-fine filtering, and
synthesize answers through iterative, evidence-accumulating reasoning across
documents. It requires no additional training or fine-tuning, which the
authors argue eases adaptation to new industrial domains (unverified beyond
the abstract: the ease-of-adaptation claim was not independently tested
across new domains in what was read). The authors also built an LLM-driven
benchmark-generation pipeline with automated quality assessment and
human-in-the-loop refinement specifically to measure reliability.

On two benchmarks — IndustrialQA (diverse industrial systems) and
BioPrintQA (3D bioprinting) — HAT-RAG outperforms existing RAG baselines:
96.00% accuracy / 97.06% precision on IndustrialQA, and 87.65% accuracy /
92.25% precision on BioPrintQA.

## Why it matters

A concrete, no-fine-tuning-required architecture for turning a pile of
unstructured technical documents into a reliable question-answering system,
with its own benchmark-construction methodology (LLM-generated,
human-refined) that other teams building document-grounded agents could
reuse to measure their own reliability rather than taking vendor claims on
faith.

## Verification notes

Read via the arXiv abstract page only (full PDF not fetched); the fetch
tool paraphrased rather than quoted the abstract verbatim. The two
benchmarks' accuracy/precision figures are as stated in the abstract and
were not independently corroborated against the paper body, so verification
is partial; the adaptation-ease claim is flagged unverified above.

## Updates

None yet.

## Related entries

None yet.
