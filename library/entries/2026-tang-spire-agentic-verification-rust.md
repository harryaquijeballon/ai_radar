---
slug: 2026-tang-spire-agentic-verification-rust
title: "Spire: Agentic Verification for Stronger Guarantees in Real-World Rust Systems"
status: accepted
domains: [ai_engineering]
source_type: academic
source_url: https://arxiv.org/abs/2612.49650
canonical_ids: ["arxiv:2612.49650"]
publisher_or_author: "Ruize Tang, Tianyu Chen, Chris Hawblitzel, Jacob R. Lorch, Shan Lu, Pedro Henrique Penna, Jinlang Wang, Fan Yang, Xian Zhang, Lidong Zhou"
published: 2026-12-31
captured: 2027-01-02
relevance:
  social_science: n/a
  ai_engineering: high
verification: partial
license: "CC BY 4.0"
rationale: >-
  Lens 6 (reproducibility, security and governance): an agentic framework
  that iterates on both problem specification and proof quality (not just
  proof-passing) for formal verification, evaluated on nine real-world Rust
  systems with concrete bug-finding results including soundness bugs in the
  verifier itself — a transferable lesson for any team using agents to
  produce formally verified guarantees rather than merely verifier-passing
  code.
---

# Spire: Agentic Verification for Stronger Guarantees in Real-World Rust Systems

## Summary

The authors argue that system verification is really about defining the right problem, not just getting a proof past the verifier: verifier feedback is essentially pass/fail, so an agent can satisfy it with weak specifications, flawed trusted-computing-base assumptions, code workarounds, or partial proofs. They present Spire, an agentic framework that iterates on both the problem definition and the proofs without human supervision, pairing fast agent iteration with mechanical checks that produce machine-checkable evidence across problem definition, bug fixes, and proof development. Evaluated on nine real-world Rust systems in Verus — seven of which had never been specified or verified before — Spire reports high verified-code coverage, stronger specifications, and robust proofs, and found over 200 previously unknown bugs, plus specification and trusted-computing-base flaws in the expert-verified Anvil and Verified Storage systems, and soundness bugs in Verus itself. (Figures as stated in the paraphrased abstract; not independently re-derived from the full paper.)

## Why it matters

A transferable lesson beyond Rust/Verus specifically: when using an AI agent to produce "verified" guarantees, verifier-passing is not the same as a good problem specification — Spire's core finding that a dedicated agentic loop correcting specification and trusted-computing-base quality (not just proof search) surfaces real bugs, including in the verifier itself, is directly relevant to anyone building agentic pipelines for deterministic guardrails around stochastic components.

## Verification notes

Fetched directly from arXiv; abstract and metadata confirmed (v1 submitted 31 Dec 2026, within the discovery window; primary category cs.SE, cross-listed cs.OS; CC BY 4.0 licensed). The "200+ bugs" and soundness-bug claims are as stated in the abstract; the full evaluation methodology across the nine systems was not independently re-derived from the full paper, hence `partial` verification.

## Updates

None yet.

## Related entries

None yet.
