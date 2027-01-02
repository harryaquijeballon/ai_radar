---
slug: 2026-huang-graphmeta-agent-handoff-testing
title: "Can We Catch Silent Handoff Failures in Agent Teams Before Code Exists? A Metamorphic Testing Approach"
status: accepted
domains: [ai_engineering]
source_type: academic
source_url: https://arxiv.org/abs/2612.51150
canonical_ids: ["arxiv:2612.51150"]
publisher_or_author: "Ruiyang Huang, Chenxi Wang, Lei Wei, Fengrui Liu, Haoyu Wang, Junxiang Wu, Tinghe Zhang, Yifan Wu, Ying Li"
published: 2026-12-31
captured: 2027-01-02
relevance:
  social_science: n/a
  ai_engineering: high
verification: verified
rationale: >-
  Lens 4 (evaluation, validation and deterministic guardrails) and lens 5
  (observability and debugging): names a concrete mechanism (GraphMeta,
  metamorphic testing of pre-code agent handoffs via dependency-tracing
  under equivalent rephrasing/reordering) with quantified gains over the
  baseline of repeated prompting across five benchmark families and
  multiple models — directly usable for teams building multi-agent
  pipelines with interface/schema handoffs between specialized agents.
---

# Can We Catch Silent Handoff Failures in Agent Teams Before Code Exists? A Metamorphic Testing Approach

## Summary

Teams of LLM-based agents increasingly pass interfaces, schema mappings, and module designs to one another before any code is written; a subtle error in one handoff can silently corrupt data or break dependent modules once it becomes code, and existing checks (completeness checks, naming checks, repeated prompting) are shown to be insufficient at this pre-code stage. The authors propose GraphMeta: it treats a handoff as a producer/consumer interface, rewrites it in equivalent ways (renamed ports, reversed declaration order, or both), traces each output's dependency back to its public source under every rewrite, and flags disagreements — without needing a ground-truth oracle. Evaluated on GraphMeta-Bench (five task families: flat-schema SQL integration via MaDI-Bench, adapter/API schema mappings, class diagrams from MetaGPT runs on SWE-bench issues, Python import graphs, and stateful tool sequences), key results: on MaDI-Bench, GraphMeta flags 85 of 892 handoff positions and correctly predicts 51 of 152 later SQL failures, versus 8 for three repeated runs; at a 10% inspection budget it raises expected SQL fixes from 39.90 (repeats) to 142.75; on Python import graphs, pooled F1 across two reader models is 59.42% using transitive dependency tracing versus 44.00% for direct-link checks only (+15.42 points, finding 46 more faulty modules on balance); and on adapter schemas, GraphMeta reduces broken fields across views from 28 (a name-similarity-plus-query baseline) to 5. (Figures checked directly against the full paper.)

## Why it matters

A concrete, adoptable technique for anyone building multi-agent pipelines with an interface-handoff stage (architecture/design agents feeding implementation agents): catch silent handoff corruption before it becomes runnable code, using an automatic, metamorphic, oracle-free check that the paper shows consistently outperforms both naming/completeness heuristics and simple repeated-prompting baselines across five different task families and three model families.

## Verification notes

Read the arXiv abstract and the paper's full HTML text (v1 submitted 31 Dec 2026, within the discovery window; primary category cs.SE, cross-listed cs.MA; first ~100,000 of ~123,700 characters read, covering the method, benchmark, and all headline results; the final section was not read). All figures above were checked directly against the body. The authors' own stated limitations are carried through: the method flags instability but does not certify which reply is correct (92 flagged cases pooled across graph experiments were false alarms where the original reply was right); errors consistent across every rewritten view are invisible to this method by construction, and the authors recommend pairing it with a direct query or second model; and the authors explicitly flag an internal inconsistency in their own reporting (false-alarm and test-issue counts differ between the running text and a results table in places), which they say should be checked against the full paper — noted here rather than resolved, since resolving it requires the part of the paper not read in this session. No load-bearing claim reported above is unverified. Consistent with `verification: verified`.

## Updates

None yet.

## Related entries

None yet.
