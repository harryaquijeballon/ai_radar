---
slug: 2026-kelling-slurmtainer-agentic-hpc-sandboxing
title: "Slurmtainer: Safer Agentic Supercomputer Use in Userland"
status: accepted
domains: [ai_engineering]
source_type: academic
source_url: https://arxiv.org/abs/2612.21776
canonical_ids: ["arxiv:2612.21776"]
publisher_or_author: "Jeffrey Kelling, René Widera, Julian Lenz, Nikhil Rao, Sunita Chandrasekaran, Richard Pausch, Michael Bussmann — arXiv preprint (cs.DC, cs.AI, cs.MA, physics.comp-ph)"
published: 2026-12-14
captured: 2026-12-16
relevance:
  ai_engineering: high
  social_science: n/a
verification: verified
rationale: >-
  Lens 6 (reproducibility, security and governance): a concrete,
  no-admin-privileges sandboxing control for a specific gap this radar
  hasn't seen covered before — letting an LLM agent submit/monitor/cancel
  jobs on a shared HPC cluster via Slurm without inheriting the user's full
  scheduler allocation or holding a live scheduler credential inside the
  container.
---

# Slurmtainer: Safer Agentic Supercomputer Use in Userland

## Summary

Slurmtainer is a userland wrapper letting an LLM-driven agent run inside a
container while still using a cluster's Slurm scheduler. The agent submits,
monitors, and cancels container-wrapped jobs through a node-local server; a
per-client token limits the agent's access to compute resources and data,
and the same token-based limit applies to any nested job submissions if the
cluster supports them. The container itself holds no live scheduler
credential — the scheduler remains the final authority — and the tool
requires no administrator privileges, working on both small clusters and
large systems (the paper names Frontier). The authors motivate this by
noting that existing agent harnesses cannot easily prevent damage or data
exfiltration, and that an agent with direct scheduler access would
otherwise inherit a user's entire allocation with no limits. They
demonstrate Slurmtainer with an agent deploying a distributed simulation
and running an in-transit model-training workflow.

## Why it matters

Agentic use of shared, oversubscribed HPC/supercomputing resources is a
distinct deployment context from the cloud/dev-box agents most of this
library's security entries cover — the failure mode (an agent silently
consuming or exfiltrating from a shared multi-tenant allocation) and the
available control point (a scheduler token, not a cloud IAM policy) are
both different. This gives builders deploying agents on HPC infrastructure
a concrete, no-special-privilege pattern (token-scoped, credential-less
container + node-local broker) rather than an abstract sandboxing
principle.

## Verification notes

Claims traced to the arXiv abstract page (source directly fetched
2026-12-16); the credential/token/no-admin-privilege claims and the two
demonstration workflows match the abstract text. No independent
corroboration attempted beyond the abstract — these are the paper's own
described design and demonstrations, not external facts requiring
corroboration; the full paper body was not fetched. Verification:
`verified`.

## Updates

None yet.

## Related entries

None yet.
