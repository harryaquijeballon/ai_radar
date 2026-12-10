---
slug: 2026-epoch-ebr-bench-learning-from-practice
title: "AI can now learn from practice almost as much as humans on EBR-bench"
status: accepted
domains: [ai_engineering]
source_type: academic
source_url: https://epoch.ai/data-insights/ebr-bench-learning-from-practice
canonical_ids: ["epoch.ai/data-insights/ebr-bench-learning-from-practice"]
publisher_or_author: "Epoch AI"
published: 2026-12-07
captured: 2026-12-10
relevance:
  ai_engineering: medium
  social_science: n/a
verification: verified
rationale: >-
  Medium on lens 2 (harness and context engineering): a capability
  benchmark, but the mechanism behind the top models' gains — more
  efficient note-taking and reliably re-reading notes after context
  compaction — is a concrete, transferable context-management lesson.
---

# AI can now learn from practice almost as much as humans on EBR-bench

## Summary
EBR-bench (Earthborne Rangers) is Epoch AI's board-game benchmark testing
whether AI systems improve with repeated practice at a long-horizon task
requiring discovery of 21 hidden objectives. Models get 8 unscored practice
playthroughs then 2 scored ones (default), versus 2 scored playthroughs run
cold (ablated); the gap is the learning gain, tested for significance with a
90% confidence interval. Humans' top participant gained 12 objectives from
practice (9 to 21), median human gain about 9. Gemini 4 Carbon gained 7.2
objectives (11.2 to 18.4, ~80% of median human gain), Gemini 4 Neon gained
5.0, Claude Fable 5.2 gained 4.4, GPT-5.6 Sol gained 2.4, and Claude Fable 5
gained 1.3 — only these five models showed statistically significant gains,
and the first three are described as the first to learn substantially from
practice. The stronger models found hidden objectives about 62% more
efficiently, revised their notes roughly four times as often, and almost
always re-read their notes after context compaction; earlier models
cluttered notes with trivial details and failed to re-read them after
compaction about 15% of the time. The authors note the benchmark mainly
captures declarative knowledge and is nearing saturation for frontier
models.

## Why it matters
Behind the capability headline is a specific, actionable context-engineering
finding: the models that learned fastest did so by taking better notes and
reliably re-reading them after context compaction — a concrete design
target for anyone building long-running agents that must retain and reuse
information across a compacted context window.

## Verification notes
Read from the Epoch AI data-insights post
(epoch.ai/data-insights/ebr-bench-learning-from-practice, dated 2026-12-07).
The per-model gain figures, significance criterion, and the note-taking/
compaction mechanism are stated directly in the post and traceable to it.
Verification: `verified` for the stated figures; Epoch AI is an independent
measurement organization, but no independent reproduction of this specific
benchmark run was attempted this run.

## Updates

- None yet.

## Related entries
None yet.
