---
slug: 2026-liu-harness-transferability-llm-agents
title: "Harness Transferability in LLM Agents: What Transfers, Across What, and How Should We Measure It?"
status: accepted
domains: [ai_engineering]
source_type: academic
source_url: https://arxiv.org/abs/2612.33451
canonical_ids: ["arxiv:2612.33451"]
publisher_or_author: "Qi Liu, Yao Yu, Yulin Wang, Xiaoyang Yuan, Zhi Huang, et al. — arXiv preprint (cs.SE)"
published: 2026-12-20
captured: 2026-12-22
relevance:
  social_science: n/a
  ai_engineering: high
verification: partial
rationale: >-
  High on agent architecture and orchestration (lens 1): a systematic
  review (35 studies, 22 extracted target comparisons) of whether and how
  much of an agent's harness should be reused when swapping the
  underlying model, with quantified transfer effects (3.4-10.1pp task-
  success gains from full-harness transfer in coding studies; reuse of
  search history alongside the harness beating independent development in
  all four tested domains) and a proposed matched-budget comparison method
  (FT-Eval) — directly usable by anyone deciding how much harness to carry
  over on a model swap.
---

# Harness Transferability in LLM Agents: What Transfers, Across What, and How Should We Measure It?

## Summary

Asks how much of an agent's surrounding harness developers should keep
when replacing the underlying model, and under what conditions reuse
pays off. The authors reviewed 35 studies, extracting 22 target
comparisons from 17 of them (15 evaluating frozen artifacts). Key findings
(unverified beyond the fetched abstract): in two coding studies, moving a
complete harness to a different model family raised task success by 3.4
to 10.1 percentage points, though neither isolated the contribution of
individual tools or middleware; paired comparisons across three other
studies show the chosen baseline affects whether reuse looks beneficial;
in video-agent planner transfers, a transferred harness beat the initial
configuration in 5 of 6 cases, while a harness developed specifically for
the target planner won in all 6; and in a four-domain study, adapting a
transferred harness beat independent development in only one domain,
while reusing and updating the search history alongside the harness beat
independent development in all four. The authors propose FT-Eval, a
method for comparing harness-reuse strategies under matched adaptation
and inference budgets.

## Why it matters

Gives agent builders a quantified, condition-dependent answer (not a flat
"reuse" or "rebuild" rule) to a decision made every time a frontier model
is swapped: which harness components transfer, which need adaptation, and
specifically that carrying over accumulated search/interaction history
appears to matter more than the harness code itself in the cited
four-domain result — directly actionable, with a proposed matched-budget
evaluation method (FT-Eval) for testing it on a specific stack (lens 1).

## Verification notes

Read via the fetched arXiv abstract page (WebFetch), not the full paper.
The review's scope (35 studies, 22 comparisons), the quantified transfer
effects, and the FT-Eval proposal are traced to the fetched abstract text.
Verification is `partial`: no independent corroboration was attempted,
and the full paper (FT-Eval's design details, the underlying 17 source
studies) was not read.

## Updates

None yet.

## Related entries

None yet.
