---
slug: 2026-chen-permission-requests-automated-approval
title: "Who Is Watching Now, LLM or Human? How People Supervise AI Agents Once Approval Is Automated"
status: accepted
domains: [ai_engineering]
source_type: academic
source_url: https://arxiv.org/abs/2612.36092
canonical_ids: ["arxiv:2612.36092"]
publisher_or_author: "Zihan Chen et al."
published: 2026-12-23
captured: 2026-12-24
relevance:
  social_science: n/a
  ai_engineering: high
verification: partial
rationale: >-
  Lens 6 (reproducibility, security and governance): a large-scale study of
  real Claude Code sessions (88,787 tasks, 1.14M tool calls) quantifying how
  developers use permission requests to redirect agent work, and how an
  automated LLM-classifier approval gate changes that — a concrete, measured
  look at what is lost when human-in-the-loop approval is automated away.
---

# Who Is Watching Now, LLM or Human? How People Supervise AI Agents Once Approval Is Automated

## Summary

AI coding agents ask developers for permission before acting, and
developers approve nearly all such requests — a pattern one vendor calls
"approval fatigue," prompting a shift to an LLM-based classifier that
decides instead. The authors study real Claude Code sessions around the
launch of its auto mode (88,787 tasks, 1,142,417 tool calls) to ask what
developers actually did with permission requests beyond approve/decline,
and how behavior changed once decisions were automated.

About 3.5% of inferred file-edit requests were refused. Of refusals in
default mode, 29% included typed text; of 437 such typed texts, 64% told
the agent to change its approach, scope, or sequence (5% mentioned a
danger), 88% introduced a requirement the developer hadn't stated before,
69% chose among options that would have worked, and the agent's next
relevant action followed the instruction in 86% of cases. Where the system
didn't ask for approval, developers rarely refused. The LLM classifier
blocked ordinary commands 5.7 times less often than people had declined
them, and its blocks carried no new instruction. Among 47 developers who
switched from ask-first modes to auto mode, the refusal rate fell by 2.3
percentage points from a 4.0% baseline; interruptions and plan feedback
showed no clear change. The authors argue a permission request is also an
opportunity to specify the work, and that evaluations of automated approval
should measure the chances people keep to guide work before it happens.

## Why it matters

A direct, quantified cost of automating away human approval gates: people
use permission prompts not just to block bad actions but to *redirect* and
*add requirements* to agent work in real time, and an automated classifier
preserves neither the refusal rate nor that redirection channel — a concrete
trade-off for anyone deciding whether to move from ask-first to auto-approve
agent modes.

## Verification notes

Read via the arXiv abstract page only (full PDF not fetched); the fetch
tool paraphrased rather than quoted the abstract verbatim. All figures above
(3.5%, 29%, 64%, 88%, 69%, 86%, 5.7x, 2.3pp/4.0%) are as stated in the
abstract and were not independently corroborated against the paper body, so
verification is partial.

## Updates

None yet.

## Related entries

None yet.
