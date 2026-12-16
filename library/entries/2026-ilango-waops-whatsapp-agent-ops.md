---
slug: 2026-ilango-waops-whatsapp-agent-ops
title: "Beyond Coding Agents: Deploying LLM Agents for Production Operations at WhatsApp"
status: accepted
domains: [ai_engineering]
source_type: academic
source_url: https://arxiv.org/abs/2612.21445
canonical_ids: ["arxiv:2612.21445"]
publisher_or_author: "Aravindan Ilango, Miriam Pena, Iurii Chuiko, Hanlong Zheng, Mike McCall, Aparup Banerjee, Syamla Bandla — arXiv preprint (cs.AI, cs.MA)"
published: 2026-12-14
captured: 2026-12-16
relevance:
  ai_engineering: high
  social_science: low
verification: verified
rationale: >-
  Lens 1/2 (agent architecture, harness design) and lens 5 (observability):
  a named production agent system (WaOps) for infrastructure-operations
  triage at scale, with a stated safeguard architecture (dedicated agent
  identity, audited execution environment, human approval for high-risk
  changes, skill-versioning feedback loop) and quantified before/after
  operational metrics against an independently built ground truth.
---

# Beyond Coding Agents: Deploying LLM Agents for Production Operations at WhatsApp

## Summary

The paper describes WaOps, an LLM-based agent system deployed at WhatsApp
to investigate infrastructure alerts and assist engineers with routine
operations, as a contrast case to coding agents. Operational knowledge is
stored as version-controlled "skills"; safeguards include a dedicated agent
identity, an audited execution environment, and human approval required
for high-risk changes. Recurring failures and engineer feedback are fed
back into reviewed skill improvements.

**Quantified findings:**
- In observational use, WaOps produced an initial alert analysis within a
  median of about five minutes; engineers consulted it on roughly a third
  of the alerts they opened.
- Against independently built ground-truth root causes, WaOps identified
  the exact root cause for 41% of alerts (65% including directionally
  correct diagnoses) and misled engineers on 4%, outperforming a
  general-purpose agent baseline on the same task.
- Alerts where engineers consulted WaOps cleared 32% sooner at the median.

## Why it matters

A named, metrics-backed production deployment of an agent for operational
(not coding) work, with an explicit safeguard stack (identity, audit,
human-approval gate, versioned-skill feedback loop) a builder of
reliability-critical agent systems could study directly — and a
ground-truth-based accuracy/misleading-rate methodology (41%/65%/4%)
usable as a template for evaluating other triage agents, rather than
relying on vaguer "helpfulness" claims.

## Verification notes

Claims traced to the arXiv abstract page (source directly fetched
2026-12-16); the quantified figures (median ~5 minutes, 41%/65%/4%, 32%
faster resolution, ~1/3 consultation rate) match the abstract text. No
independent corroboration attempted beyond the abstract — these are the paper's own
reported experimental results, not external facts requiring corroboration;
the full paper body (beyond the abstract) was not fetched. Verification:
`verified`.

## Updates

None yet.

## Related entries

None yet.
