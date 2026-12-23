---
slug: 2026-wang-openteam-small-agent-coordination
title: "Scaling Up While Scaling Down: Enabling Coordination for Teams of Smaller Open-Weight Agents"
status: accepted
domains: [ai_engineering]
source_type: academic
source_url: https://arxiv.org/abs/2612.31619
canonical_ids: ["arxiv:2612.31619"]
publisher_or_author: "Liaoyaqi Wang, Yang Shen, Lihe Li, Joydeep Biswas, Peter Stone, Elias Stengel-Eskin"
published: 2026-12-18
captured: 2026-12-23
relevance:
  social_science: n/a
  ai_engineering: high
verification: partial
rationale: >-
  High on lens 1 (agent architecture and orchestration): a decentralized
  coordination harness for teams of small open-weight agents, with a
  stated, quantified head-to-head result against a single frontier
  closed-weight model — directly actionable evidence for a cost/latency
  tradeoff builders actually face.
---

# Scaling Up While Scaling Down: Enabling Coordination for Teams of Smaller Open-Weight Agents

## Summary

The authors present OPENTEAM, a decentralized coordination harness for teams of smaller open-weight agents, as an alternative to the costly proprietary frontier models most prior multi-agent work relies on. OPENTEAM works across model sizes and families, combining parallel agent execution with sequential replacement of agents that quit, per-agent context management, and coordination through messages and shared-repository artifacts. Across 8 tasks in 6 domains, OPENTEAM improves performance on 6 tasks as the team of Qwen3.8-27B agents grows, while baseline coordination harnesses stagnate. On ProgramBench pandoc tasks, a team of 8 OPENTEAM agents outperforms a single Claude Opus 5.5, and a 128-agent team passes 53% of hidden tests versus 35% for a single Opus 5.5 agent in Claude Code. The approach is also shown to work with DeepSeek-V4.1-Flash. Log analysis suggests the small agents self-organize, establish their own coordination rules, and take on specialized roles without being explicitly assigned them.

## Why it matters

This is a directly actionable data point for the cost/capability tradeoff every agent-system builder faces: a coordinated team of small, cheap, open-weight agents can beat a single frontier closed-weight model on a concrete coding benchmark (53% vs. 35% hidden-test pass rate at 128 agents), provided the coordination harness (parallel execution, agent replacement, shared-artifact communication) is designed to actually benefit from added team size — the paper's explicit contrast is that baseline harnesses do not improve as team size grows, while OPENTEAM does. For anyone deciding between "one expensive model" and "many cheap ones," this supplies a specific harness design and a specific benchmark result to weigh that decision against, rather than an abstract claim that scaling agent count helps.

## Verification notes

Claims traced to the arXiv abstract via direct fetch, including a verified "[Submitted on 18 Dec 2026]" line confirming the visibility date is within this run's 7-day eligibility window. The full paper (the 8 tasks/6 domains, the exact coordination protocol, and the self-organization log analysis) was not read; the quantified comparisons above (6-of-8 task improvement, 53% vs. 35% hidden-test pass rate) are as stated in the abstract. No independent corroboration attempted — this is a new working paper and the Opus 5.5 comparison is the authors' own benchmark setup, not independently reproduced.

## Updates

None yet.

## Related entries

None yet.
