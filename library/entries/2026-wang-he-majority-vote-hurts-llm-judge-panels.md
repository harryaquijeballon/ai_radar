---
slug: 2026-wang-he-majority-vote-hurts-llm-judge-panels
title: "When Majority Vote Hurts: LLM-Judge Panels Can Trail a Single Judge under Frozen Evaluation Protocols"
status: accepted
domains: [ai_engineering]
source_type: academic
source_url: https://arxiv.org/abs/2612.11523
canonical_ids: ["arxiv:2612.11523"]
publisher_or_author: "Zijia Wang, Linfeng He, Wenhao Hui, Haoran Liu, Yufei Luo"
published: 2026-12-07
captured: 2026-12-09
relevance:
  ai_engineering: high
  social_science: n/a
verification: verified
rationale: >-
  High on lens 4 (evaluation, validation and deterministic guardrails):
  pre-registered, quantified evidence directly against the common
  assumption that LLM-judge majority panels beat a single judge, with a
  worst-case regret bound and a concrete labeled-audit mitigation —
  immediately usable by anyone designing LLM-as-judge pipelines.
---

# When Majority Vote Hurts: LLM-Judge Panels Can Trail a Single Judge under Frozen Evaluation Protocols

## Summary
The paper tests the common assumption that majority voting across several
LLM judges ("LLM-as-a-jury") outperforms any single judge, using adversarial
AgentDojo agent-trace evaluations with the judge panel, prompts, and
aggregation rule fixed before scoring. The result is the reverse: a
five-vendor frontier-model majority underperforms a single judge selected on
labeled data by 0.084 balanced accuracy (cluster CI [-0.008, 0.155]), and by
0.110 (CI [0.032, 0.185]) against a judge frozen before the final batch, on
fresh injections of previously seen tasks. On a separate, task-disjoint
injection benchmark with a pre-committed analysis plan, the frozen single
judge again beats the same majority by 0.099 (CI [0.083, 0.115]) — but an
open-weight panel shows almost no gap (0.007), indicating the effect depends
on panel composition. The authors show that majority votes alone cannot
reveal judge accuracy or error correlation, so choosing between a majority
and a single judge from unlabeled votes alone is provably hard in the worst
case (for K=3 judges, machine-checked worst-case regret is at least 1/20). A
small labeled audit set improves average accuracy but can still hurt in
deployments with very few labels; a gate designed to limit that harm failed
its own prespecified criterion under stricter re-analysis. The authors
conclude that panels need labeled auditing, not trust in agreement, and
release a reproducibility package.

## Why it matters
A direct, quantified challenge to a widely assumed best practice
(multi-judge majority voting beats a single judge) in LLM-based evaluation
pipelines. Anyone building or trusting an LLM-as-judge system — for agent
evaluation, content moderation, or research-output grading — gets a
concrete warning (panels can be worse, and composition matters) plus an
actionable fix (a labeled audit set to choose between a panel and a single
judge, with an honest accounting of when even that gate can fail).

## Verification notes
Read from the arXiv abstract page (arXiv:2612.11523, v1, submitted 7 Dec
2026, 17:18 UTC). All quantified figures (the balanced-accuracy gaps and
confidence intervals, the open-weight-panel contrast, the minimax regret
bound) are stated directly in the abstract and traceable to it.
Verification: `verified` — pre-registered design with a released
reproducibility package, though independent replication was not attempted
this run.

## Updates

- None yet.

## Related entries
None yet.
