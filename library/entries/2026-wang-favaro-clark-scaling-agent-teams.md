---
slug: 2026-wang-favaro-clark-scaling-agent-teams
title: "Evidence from scaling agents at Anthropic"
status: accepted
domains: [ai_engineering]
source_type: primary
source_url: https://www.anthropic.com/institute/scaling-agents
canonical_ids: []
publisher_or_author: "Zhengdong Wang, with Marina Favaro, Jack Clark — The Anthropic Institute"
published: 2026-12-15
captured: 2026-12-18
relevance:
  social_science: low
  ai_engineering: high
verification: partial
rationale: >-
  High on agent architecture/orchestration (lens 1) and observability (lens
  5): first-party, large-scale data on how "agent teams" scale inside a real
  production and research organization, including a named "team scaling
  factor" metric, diminishing-but-positive returns to team size, and concrete
  failure modes (self-defeating activity volume, rising oversight burden).
  Low on social_science: the science-adjacent examples (antibody design,
  microscopy) are illustrations of the same engineering metric, not economics
  or social-science research evidence.
---

# Evidence from scaling agents at Anthropic

## Summary

The Anthropic Institute reports first-party data on how "agent teams" —
groups of coordinating Claude instances — scale across Anthropic's own AI
research, engineering, and science work. By October 2026, about 43,000
agents were running at once on Anthropic's most-used internal platform,
compared with about 5,300 employees; about three-quarters of agents worked
in teams of 10 or more. The share of agent output tied to tasks that would
take a person a week or more rose from about 4% in March 2026 to about 70%
in October, and open-ended work rose from 5% to 41% of successful sessions
involving people. The authors estimate October's agent output volume was
about 200 times March's.

The piece introduces a "team scaling factor": how much faster a larger
agent team reaches a given result than a smaller one. Across 14 internal
tests this factor ranged from 0.38 to 0.91 — each added agent still helps,
but less than the one before. A 100-agent team reached 95% of its final
score about 10 times faster than a 10-agent team, at roughly 1.14x the
output tokens over that stretch. In one AI R&D test, 20 agents sped up a
training step about 1.9x versus about 1.5x for 5 agents; better underlying
models made the same team more effective (Opus 4.8 ≈1.08x, Opus 5 ≈1.4x,
Opus 5.5 ≈2.2x on the same four-agent training-step task). In a
non-engineering science example, a 100-agent antibody-design team matched a
10-agent team's final score in about half the time (scaling factor ≈0.3);
in a microscopy example, 16 agents observed in 10 minutes what 4 agents
observed in 24 (unverified beyond the abstract-level summary — full
methodology not retrieved).

The authors report two concrete failure modes: message/code volume
overstating productivity (one team made 61,435 permission requests in a
single day), and a rising oversight burden (about a third of agent output
tokens went to agents checking each other's work).

## Why it matters

For agent-architecture and orchestration decisions (lens 1), this is
rare large-N, first-party evidence that bigger agent teams mainly buy
*speed*, not better results per unit of effort — a concrete, quantified
counter to any assumption that scaling team size scales quality. The team
scaling factor (0.38–0.91 across 14 tasks) gives builders a vocabulary and
a rough expectation for diminishing returns when deciding how many agents
to throw at a task.

For observability (lens 5), the self-defeating-activity example (61,435
permission requests in a day) and the rising oversight-token share are
concrete illustrations of why raw activity metrics (messages, commits,
tokens) are poor proxies for agent productivity, and why monitoring budgets
should account for agents auditing other agents as a growing cost center in
its own right.

## Verification notes

Read via WebFetch summarization of the published page (full page text not
independently re-fetched verbatim in a second pass); numeric claims above
are the source's own self-reported figures, traced to the page's stated
numbers (agent count, scaling-factor range and values, oversight-token
share, permission-request count, task-length shift). The antibody-design
and microscopy examples are reported as given by the page; the exact
experimental design behind each was not independently retrieved, so those
two figures are marked "(unverified beyond the abstract-level summary)"
above. No external corroboration was sought or is expected for a vendor's
report of its own internal operational data — this is a first-party
operational account, not a peer-reviewed or independently audited result.

**First-party caveat — load-bearing.** This describes agent-team scaling
inside one company's own infrastructure and workload mix; the scaling
factors and failure modes may not transfer to other organizations' agent
harnesses, task distributions, or tooling.

## Updates

None yet.

## Related entries

None yet.
