---
slug: 2026-zhu-whoa-abstention-attribution
title: "Can't Be Done or Can't Do? Attributing Abstention in Decentralized Heterogeneous Multi-Agent Systems"
status: accepted
domains: [ai_engineering]
source_type: academic
source_url: https://arxiv.org/abs/2612.10746
canonical_ids: ["arxiv:2612.10746"]
publisher_or_author: "Guojun Zhu, Zhi Zhang, Xinyou Chen, Doudou Zhou"
published: 2026-12-07
captured: 2026-12-10
relevance:
  ai_engineering: high
  social_science: n/a
verification: verified
rationale: >-
  High on lens 5 (observability and debugging): a benchmarked method with a
  theoretical guarantee for distinguishing "task is unanswerable" from "agent
  can't answer" in multi-agent abstention, beating eight baselines with
  public code and data.
---

# Can't Be Done or Can't Do? Attributing Abstention in Decentralized Heterogeneous Multi-Agent Systems

## Summary
When an agent in a multi-agent system abstains, the others must decide
whether the task is unanswerable or the agent simply failed. Existing
approaches either trust self-reported causes (which tend to blame the task)
or count abstentions (which trades one error type for another). The authors
observe that in a heterogeneous system, which specific agents abstained
reveals the cause, since agents differ in how often they abstain on
answerable tasks. WHOA (WHO Abstained) builds a per-agent abstention profile
from a few labeled tasks using a latent-class model; at deployment, each
agent estimates the probability a task is unanswerable from which agents
abstained, then answers, abstains, or keeps asking. The authors prove that
using abstainer identity outperforms counting abstentions, and on the
MuSiQue benchmark WHOA reduces both error types and beats eight baselines on
error rate, accuracy, and paired accuracy. Code and data are public.

## Why it matters
A concrete, theoretically grounded and empirically validated technique for a
common multi-agent reliability problem — telling genuine task-impossibility
apart from agent capability failure — directly usable by anyone building
systems where agents can abstain and downstream routing decisions depend on
knowing why.

## Verification notes
Read from the arXiv abstract page (arXiv:2612.10746, v1, submitted 7 Dec
2026, 10:04 UTC; full verbatim abstract exceeds quoting limits, summarized
from the page). The MuSiQue results and baseline comparison are stated in
the abstract and traceable to it. Verification: `verified` for the stated
results; no independent replication attempted this run.

## Updates

- None yet.

## Related entries
None yet.
