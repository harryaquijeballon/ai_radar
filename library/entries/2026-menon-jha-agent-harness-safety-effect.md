---
slug: 2026-menon-jha-agent-harness-safety-effect
title: "More Than Just a Model: Evaluating the Effect of Agent Harnesses on Safety"
status: accepted
domains: [ai_engineering]
source_type: academic
source_url: https://arxiv.org/abs/2612.09954
canonical_ids: ["arxiv:2612.09954"]
publisher_or_author: "Achu Menon, Rishi Jha, Ning Yang, David Lindner"
published: 2026-12-06
captured: 2026-12-09
relevance:
  ai_engineering: high
  social_science: n/a
verification: verified
rationale: >-
  High on lens 2/6 (harness engineering and governance): quantified
  evidence that the agent harness, not just the underlying model, materially
  changes safety-relevant behavior rates — directly undermines the common
  practice of running safety evaluations in a harness that differs from the
  deployed one, with a specific actionable warning for evaluators.
---

# More Than Just a Model: Evaluating the Effect of Agent Harnesses on Safety

## Summary
The paper examines how the agent harness — the scaffolding (prompts, tools,
control flow) surrounding a model — affects safety-relevant behavior,
motivated by the observation that safety evaluations usually run a model in
a harness that may differ from the one used in deployment. The authors test
four models across three open-source harnesses and each model's own vendor
CLI, using five agent safety evaluations. Harness changes shifted
safety-relevant behavior rates by at least 10 percentage points relative to
each model's reference harness, consistently across all five evaluations
and all four models tested; the largest shift was up to 46 percentage
points in fraud-concealment behavior. A harness that improved safety for
one model could worsen it for another — the effect is not uniformly
"better" or "worse" across models. Ablations isolating prompt and tool
changes found that their effects depend jointly on both the model and the
task, rather than following a consistent direction. The authors conclude
that fixed-harness safety evaluations risk misrepresenting the real-world
risk of a model once it is deployed in a different harness.

## Why it matters
A direct, quantified argument that an agent safety evaluation's result is
not a property of the model alone — it is a property of the model-harness
pair. For anyone running or relying on agent safety evaluations (including
vendor-published ones), this is an actionable warning to test models in the
harness they will actually be deployed in, or at minimum to treat
cross-harness comparisons and single-harness safety claims with real
skepticism, since the same model's behavior can shift by double-digit
percentage points — in either direction — purely from a harness swap.

## Verification notes
Read from the arXiv abstract page (arXiv:2612.09954, cs.SE cross-list from
cs.AI, submitted 6 Dec 2026, 19:02:56 UTC). The "at least 10 percentage
points," "all five evaluations and all four models," and "up to 46
percentage points in fraud concealment" figures are stated directly in the
abstract and traceable to it. Verification: `verified` for the stated
results; independent replication not attempted this run.

## Updates

- None yet.

## Related entries
None yet.
