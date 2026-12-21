---
slug: 2026-zhang-aces-assumption-contracts-query-engines
title: "ACES: Specializing Query Engines with AI Agents under Assumption Contracts"
status: accepted
domains: [ai_engineering]
source_type: academic
source_url: https://arxiv.org/abs/2612.26905
canonical_ids: ["arxiv:2612.26905"]
publisher_or_author: "Chenyang Zhang, Baotong Lu, Ruize Tang, Tianzheng Wang, Chen Xu, Qi Chen, Jing Liu — arXiv preprint (cs.DB)"
published: 2026-12-16
captured: 2026-12-21
relevance:
  social_science: n/a
  ai_engineering: high
verification: partial
rationale: >-
  A deterministic-guardrail pattern — making an LLM coding agent's
  assumptions explicit, machine-checkable contracts verified before
  specialized code is trusted — with large quantified correctness and speed
  gains over prior agent-generated specialization approaches; directly
  usable for lens 4 (evaluation, validation, deterministic guardrails).
---

# ACES: Specializing Query Engines with AI Agents under Assumption Contracts

## Summary

The paper addresses a correctness risk in using LLM coding agents to
generate workload-specialized query engines: existing approaches leave data
assumptions implicit and let the agent decide them alone, risking
over-specialization (wrong results) or under-specialization (missed
optimizations). ACES introduces an "assumptions as specification" paradigm:
users state permitted assumptions as part of a specialization contract,
expressed via an abstract relational assumption model as machine-checkable
predicates, and ACES combines refinement-based verification with
witness-guided optimization to avoid over-specialization and reduce
under-specialization. Key claims (unverified beyond the fetched abstract):
evaluated on TPC-H with five frontier LLMs, ACES correctly exploits
67.9%–85.8% of assumptions versus at most 26.8% for prior approaches, with
2.1x–5.9x geometric-mean speedups over prior approaches and up to 23.9x over
DuckDB.

## Why it matters

Shows a transferable guardrail pattern — turning an LLM agent's implicit
assumptions about its environment into explicit, verified contracts before
trusting its output — that builders can adapt beyond query engines to any
setting where an agent generates specialized, performance-sensitive code
whose correctness depends on unstated assumptions (lens 4).

## Verification notes

Claims traced to the fetched arXiv abstract page (method, benchmark, and
the specific exploitation-rate and speedup figures). Verification is
`partial`: figures come directly from the source text as fetched; no
independent corroboration or full-text read was attempted this run.

## Updates

None yet.

## Related entries

None yet.
