---
slug: 2026-song-elg-lineage-aware-governance
title: "ELG: Lineage-Aware Governance for Intent Fidelity in Multi-Agent Systems"
status: accepted
domains: [ai_engineering]
source_type: academic
source_url: https://arxiv.org/abs/2612.22093
canonical_ids: ["arxiv:2612.22093"]
publisher_or_author: "Chen Song, Jing Li, Tao Xie — arXiv preprint (cs.MA)"
published: 2026-12-14
captured: 2026-12-21
relevance:
  social_science: n/a
  ai_engineering: high
verification: partial
rationale: >-
  A concrete monitoring architecture and benchmark for detecting delegated
  multi-agent workflows drifting from a user's original intent, with
  quantified precision gains over simpler baselines and an honest report of
  degraded generalization under distribution shift — directly on lens 5/6
  (observability, governance).
---

# ELG: Lineage-Aware Governance for Intent Fidelity in Multi-Agent Systems

## Summary

The paper addresses "root-conditioned failure": delegated multi-agent
workflows drifting from a user's original request even when each
downstream output looks locally reasonable. It proposes Execution Lineage
Governance (ELG), a monitoring framework whose Neural-Symbolic Divergence
Estimator combines a frozen semantic representation, predicate-status
evidence from a non-oracle judge, and relation-aware propagation across
recorded delegation edges. Key claims (unverified beyond the fetched
abstract): on ILD-Bench, a controlled four-domain benchmark, the full model
reaches 86.8% average precision versus 77.6% for direct-parent context alone
and 70.5% for semantic evidence alone; on an external test of 100
independently generated workflows with human-adjudicated labels, lineage
information retains relative predictive value but absolute discrimination
drops substantially under distribution and evaluation-target shift.

## Why it matters

Gives builders a concrete pattern — treating delegation history as
monitoring evidence via a lineage graph — for catching multi-agent intent
drift before it reaches users, plus an honest, quantified account of where
the approach's generalization breaks down, usable for lens 5/6
(observability and governance) this quarter.

## Verification notes

Claims traced to the fetched arXiv abstract page (architecture, benchmark
name, and the specific precision figures from ILD-Bench and the external
test). Verification is `partial`: figures come directly from the source
text as fetched; no independent corroboration or full-text read was
attempted this run.

## Updates

None yet.

## Related entries

None yet.
