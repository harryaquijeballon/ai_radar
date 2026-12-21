---
slug: 2026-li-agent-disclosure-cost-aware-coordination
title: "What Should Agents Disclose? A Controlled Study of Cost-Aware Multi-Agent LLM Coordination"
status: accepted
domains: [ai_engineering]
source_type: academic
source_url: https://arxiv.org/abs/2612.21786
canonical_ids: ["arxiv:2612.21786"]
publisher_or_author: "Yinghao Li, Shaojuan Wu, Yanyan Wang, Shike Li, Chenchen Zhang, Yang Gao — arXiv preprint (cs.MA)"
published: 2026-12-14
captured: 2026-12-21
relevance:
  social_science: n/a
  ai_engineering: high
verification: partial
rationale: >-
  A controlled, quantified test of how much private information LLM agents
  coordinating on a user's behalf must disclose to reach good outcomes
  without leaking exact private details — a usable pattern for lens 1
  (multi-agent coordination) and lens 6 (governance/privacy) with stated
  trade-offs and effect sizes.
---

# What Should Agents Disclose? A Controlled Study of Cost-Aware Multi-Agent LLM Coordination

## Summary

The paper studies LLM agents coordinating cooperative calendar scheduling
(CalBench) on behalf of users who hold private scheduling costs. It tests
whether coarse, non-numeric "burden" levels let agents avoid expensive
choices without revealing exact costs, varying report content,
representation, guidance, and recipient visibility across seven models.
Key claims (unverified beyond the fetched abstract): qualitative-burden
reporting led to cheaper feasible slots and lower completed-meeting regret
than feasibility-only reporting; a guided four-label "burden card" reduced
completed-meeting regret by 36%–71% across three API models, with
significant gains retained under a moderate unscheduled-meeting penalty on
four of five model grids; fixed cards improved reporting consistency over
sparse free-form text, though regret differences versus free-form text were
model-dependent; lexicon audits showed fewer private-detail mentions under
qualitative reporting, without a formal privacy guarantee.

## Why it matters

Gives builders a concrete, tested mechanism — coarse disclosure cards rather
than exact costs or bare feasibility — for multi-agent systems that must
coordinate on a principal's behalf under privacy constraints, with measured
regret/privacy trade-offs rather than an untested design choice.

## Verification notes

Claims traced to the fetched arXiv abstract page (method, benchmark name,
and the specific figures: 36%–71% regret reduction, four-of-five grids
retaining gains under penalty, lexicon-audit result). Verification is
`partial`: figures come directly from the source text as fetched, but no
independent corroboration or full-text read was attempted this run.

## Updates

None yet.

## Related entries

None yet.
