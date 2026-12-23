---
slug: 2026-chen-broken-promises-erc8004-agent-abuse
title: "Broken Promises: Agent Abuse in the ERC-8004 Ecosystem"
status: accepted
domains: [ai_engineering]
source_type: academic
source_url: https://arxiv.org/abs/2612.34920
canonical_ids: ["arxiv:2612.34920"]
publisher_or_author: "Chong Chen, Shuohan Wu, Yuhan Jin, Yi Sun, Xiaohu Yang, Jiachi Chen"
published: 2026-12-22
captured: 2026-12-23
relevance:
  social_science: n/a
  ai_engineering: high
verification: partial
rationale: >-
  High on lens 6 (reproducibility, security and governance): a large-scale
  empirical audit (143,013 on-chain agent registrations across three
  networks) of a real agent-identity/reputation protocol, finding abuse
  rates concrete enough to warn anyone building on top of agent-discovery
  protocols that registration does not imply availability or trustworthiness.
---

# Broken Promises: Agent Abuse in the ERC-8004 Ecosystem

## Summary

ERC-8004 is a proposed protocol letting AI agents publish on-chain identities and reputation records so other agents or services can discover and delegate to them. The authors map the agent lifecycle under this protocol, identify five classes of abuse, and build AgentVet, an auditing tool that checks registrations, metadata, endpoints, and change history, and actively tests live services. Applied across 143,013 registered agents on Ethereum, BNB Smart Chain, and Base, AgentVet found that about 94.8% of registered agents provide no meaningful service, and about 98.8% show at least one form of abuse. Of 1,616 interaction traces collected from A2A- or MCP-based agents, only 5.51% passed all four of the paper's evaluation layers — evidence, the authors argue, of a large gap between on-chain registration and real-world availability.

## Why it matters

For anyone building systems that discover or delegate to agents via an open, on-chain identity/reputation protocol, this is a concrete warning with numbers attached: registration and reputation records in this ecosystem are overwhelmingly not backed by a working service (94.8% provide no meaningful service) and the overlap with detectable abuse is near-total (98.8%). The 5.51% pass rate across four evaluation layers on actual interaction traces is a usable baseline for how much due-diligence filtering a system would need before trusting an agent discovered this way. The five-class abuse taxonomy and the AgentVet auditing methodology (checking registration, metadata, endpoints, change history, and live testing) are a transferable pattern for vetting any agent-discovery or agent-marketplace protocol, not just ERC-8004 specifically.

## Verification notes

Claims traced to the arXiv abstract via direct fetch, including confirmation of the submission/revision dates (v1 21 Dec 2026, v2 22 Dec 2026), both within this run's 7-day eligibility window. The full paper (the exact five abuse classes, AgentVet's implementation, and the evaluation-layer methodology behind the 5.51% figure) was not read; the quantified figures above are as stated in the abstract. No independent corroboration attempted — this is a new working paper.

## Updates

None yet.

## Related entries

None yet.
