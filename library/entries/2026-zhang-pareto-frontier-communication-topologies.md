---
slug: 2026-zhang-pareto-frontier-communication-topologies
title: "Retaining Truth while Correcting Errors: Pareto-Frontier Communication Topologies for LLM-Based Multi-Agent Systems"
status: accepted
domains: [ai_engineering]
source_type: academic
source_url: https://arxiv.org/abs/2612.16188
canonical_ids: ["arxiv:2612.16188"]
publisher_or_author: "Qingquan Zhang, Biao Liu, Zheng Tan, Wenxing Lan, Zhongxiang Dai, Bo Yuan — arXiv preprint"
published: 2026-12-10
captured: 2026-12-14
relevance:
  social_science: n/a
  ai_engineering: high
verification: partial
rationale: >-
  High on lens 1 (agent architecture and orchestration): introduces two
  fine-grained process metrics (Truth Retention, Error Correction) that
  explain why final-answer accuracy alone is a poor signal for choosing a
  multi-agent communication topology, with a quantified best-strategy gain
  (up to 36.4% over baselines across 12 datasets) a builder could act on.
---

# Retaining Truth while Correcting Errors: Pareto-Frontier Communication Topologies for LLM-Based Multi-Agent Systems

## Summary

LLM-based multi-agent systems improve reasoning by having agents exchange
answers, critiques, and revisions over some communication topology (a
directed graph of who talks to whom). The authors argue that final-answer
accuracy alone is too coarse a signal for choosing among topologies: two
topologies with similar accuracy can differ sharply in how well they
*retain* already-correct group decisions versus how well they *recover*
from wrong ones. They introduce two fine-grained process metrics — Truth
Retention (TR) and Error Correction (EC) — measured along communication
trajectories, and show that optimizing TR and EC together produces an
empirical Pareto frontier of communication DAGs, each with a distinct
retention/correction profile. They give a theoretical argument that
selecting from a complementary set of frontier topologies (rather than a
single fixed one) can raise final accuracy beyond what any single topology
achieves, and propose four usage paradigms trading off observation and
compute budget. Across 12 datasets, the best such strategy reportedly
improves overall accuracy by up to 36.4% over general baselines
(unverified exact baseline set; figure as stated in the abstract).

## Why it matters

Gives multi-agent system builders a concrete reason to stop treating
communication topology as a single fixed design choice validated only by
end-task accuracy, and a named pair of process metrics (TR/EC) to
diagnose *why* a topology under- or over-performs — directly usable when
designing or auditing an agent-debate or agent-review pipeline (lens 1).

## Verification notes

Claims traced to the arXiv abstract page (arXiv:2612.16188, v1 submitted
10 December 2026, cs.MA). The full abstract could not be quoted verbatim
due to tool quoting limits, so the summary above is a close paraphrase;
the headline 36.4% figure and the "12 datasets" / "state-of-the-art"
claims are as stated by the authors in the abstract itself. No independent
corroboration was available or attempted beyond the source text; this is
the paper's own first-reported result. Verification: `partial`.

## Updates

None yet.

## Related entries

None yet.
