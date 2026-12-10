---
slug: 2026-huggingface-recall-eval-agent-memory
title: "Can Your Agent's Memory Find the Answer? Introducing recall-eval"
status: accepted
domains: [ai_engineering]
source_type: primary
source_url: https://huggingface.co/blog/recall-eval
canonical_ids: ["huggingface.co/blog/recall-eval"]
publisher_or_author: "Hugging Face"
published: 2026-12-09
captured: 2026-12-10
relevance:
  ai_engineering: high
  social_science: n/a
verification: verified
rationale: >-
  High on lens 4/5 (evaluation and observability): an open dataset, scorer,
  and baseline specifically for coding-agent memory recall — a gap the
  authors identify in existing chat-history memory benchmarks — with
  quantified baseline results and transferable design choices.
---

# Can Your Agent's Memory Find the Answer? Introducing recall-eval

## Summary
`recall-eval` is an open dataset and scoring kit testing whether memory
tools can find past answers in real coding-agent transcripts, built because
existing memory benchmarks (e.g. LongMemEval) use chat histories while
coding-agent sessions are mostly tool calls and results. It has 676
questions across six sets (four coding-agent sets in English/Chinese/
Portuguese plus two plain-chat control sets), with questions phrased as
someone would ask weeks later, omitting the answer and sharing no verbatim
run with it. The scorer reports hit@1, hit@5, found@8, MRR, and median reply
size (to penalize dumping whole transcripts). Baseline BM25 reaches 96%
found@8 on plain chats but misses 19-33% of coding-transcript questions
even with reranking; a tuned memory tool (funes 1.14.0) reaches 82-92%
found@8 on coding sets. Component analysis shows hybrid semantic+keyword
search alone reaches 71-86% found@8 on coding sets, "exchange framing" adds
15-30 points on coding sets (vs. at most 1 on plain chat), and local
reranking raises hit@1 by up to 22 points on one set.

## Why it matters
Supplies a concrete, open, reusable evaluation instrument for a gap builders
of coding/tool-using agents actually face — memory benchmarks built for
chat history don't transfer to tool-call-heavy sessions — with a
dependency-free scorer any memory tool can be run against, directly
actionable for anyone building or choosing an agent memory system.

## Verification notes
Read from the Hugging Face blog post (huggingface.co/blog/recall-eval,
dated 2026-12-09). The dataset composition, scorer metrics, and quantified
baseline/component results are stated directly in the post and traceable to
it. Verification: `verified` for the stated figures; the post itself flags
that funes was tuned on this dataset (optimistic result) and that the
Portuguese set is small (36 questions), both reflected in this summary; no
independent reproduction attempted this run.

## Updates

- None yet.

## Related entries
None yet.
