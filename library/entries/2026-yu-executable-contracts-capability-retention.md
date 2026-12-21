---
slug: 2026-yu-executable-contracts-capability-retention
title: "Executable contracts and version selection govern capability retention in artificial intelligence agents"
status: accepted
domains: [ai_engineering]
source_type: academic
source_url: https://arxiv.org/abs/2612.29296
canonical_ids: ["arxiv:2612.29296"]
publisher_or_author: "Tianyi Yu, Lilin Wang — arXiv preprint (cs.AI, cross-listed cs.RO, cs.SE)"
published: 2026-12-17
captured: 2026-12-21
relevance:
  social_science: n/a
  ai_engineering: medium
verification: partial
rationale: >-
  A governance mechanism (typed executable contracts, dual-hash identity
  separation, deployment/rollback gating) for preventing capability loss
  when AI agents hand off programs between sessions, with large-scale
  quantified results — on lens 6, though validated only in a robot-arm
  simulation domain.
---

# Executable contracts and version selection govern capability retention in artificial intelligence agents

## Summary

The paper addresses capability loss when AI agents hand off control
software between isolated sessions: a full revision archive can still fail
to preserve verified physical capability. Building on OmniForge, the
authors formalize TENET, an executable-contract framework that ties each
transferable program to a typed six-tuple record, separates computational
identity from qualification authority via two independent cryptographic
hashes, and enforces deployment selection and rollback gating. Key claims
(unverified beyond the fetched abstract): across 1,753 frozen programs and
about 1.36 million simulated robot-arm replays, catalogue filtering alone
left almost no targets uninterrupted (1 of 1,824 across five generations);
validation-based selection narrowed TENET's lead over a tool-graph baseline
from 33.07 to 4.69 percentage points; per-handover continuity gating cut
mid-lineage losses from 419 to 7 across 3,770 endpoint-passing tasks.

## Why it matters

Offers a concrete governance pattern — typed contracts plus identity/
qualification separation and rollback gating — for any agent system that
must hand off generated artifacts across sessions without silently losing
verified capability; relevant to lens 6 (reproducibility, governance), with
the caveat that validation is confined to a simulated robot-arm domain.

## Verification notes

Claims traced to the fetched arXiv abstract page (framework description and
the specific scale and effect-size figures). Verification is `partial`:
figures come directly from the source text as fetched; no independent
corroboration or full-text read was attempted this run; the dense,
cross-listed (cs.AI/cs.RO/cs.SE) framing and robot-arm-only validation limit
confidence that the pattern generalizes beyond that domain, hence medium
rather than high relevance.

## Updates

None yet.

## Related entries

None yet.
