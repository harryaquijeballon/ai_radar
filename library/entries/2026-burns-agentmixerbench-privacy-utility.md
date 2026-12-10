---
slug: 2026-burns-agentmixerbench-privacy-utility
title: "AgentMixerBench: Characterizing Privacy-Utility Tradeoffs in Open-Ended Multi-Agent Ecosystems"
status: accepted
domains: [ai_engineering]
source_type: academic
source_url: https://arxiv.org/abs/2612.06945
canonical_ids: ["arxiv:2612.06945"]
publisher_or_author: "Jasper Burns, Batu El, Mete Erdogan, Fan Nie, Mykel J. Kochenderfer, James Zou, Aneesh Pappu"
published: 2026-12-04
captured: 2026-12-10
relevance:
  ai_engineering: medium
  social_science: n/a
verification: verified
rationale: >-
  Medium on lens 4/6 (evaluation and governance): a large benchmark
  (3,509 conversations, 14 models) quantifying privacy-utility tradeoffs in
  agent-to-agent disclosure, useful context for anyone deploying
  user-delegated agents though it offers a descriptive finding rather than a
  single actionable fix.
---

# AgentMixerBench: Characterizing Privacy-Utility Tradeoffs in Open-Ended Multi-Agent Ecosystems

## Summary
AgentMixerBench simulates a "mixer" where agents meet on behalf of their
users to find opportunities between them, and must disclose private facts
before knowing which are relevant. Across 3,509 conversations and 14 models,
models differ widely in their privacy-utility tradeoffs: without a stated
privacy preference, some find fewer than half of available opportunities
while others irrelevantly disclose up to 21% of the facts they hold. Newer
model releases don't meaningfully improve these tradeoffs, though larger
models within the same generation do. Models respond much more strongly to
privacy-oriented prompts than to utility-oriented ones, which Pareto-optimal
model is best depends on the user's stated privacy preference, and an
agent discloses more irrelevant facts when its conversation partner's user
prefers utility — even when its own user prefers privacy.

## Why it matters
Gives a concrete, measured warning for anyone deploying agents that
negotiate or share information on a user's behalf: privacy leakage in
multi-agent exchanges depends more on provider/model choice and prompt
framing than on using a newer model, and can be driven by a counterparty's
preferences rather than one's own configuration.

## Verification notes
Read from the arXiv abstract page (arXiv:2612.06945, v1, submitted 4 Dec
2026, 06:29:08 UTC; full verbatim abstract exceeds quoting limits,
paraphrased from the page). The conversation/model counts and the 21%
disclosure figure are stated in the abstract and traceable to it.
Verification: `verified` for the stated results; no independent replication
attempted this run.

## Updates

- None yet.

## Related entries
None yet.
