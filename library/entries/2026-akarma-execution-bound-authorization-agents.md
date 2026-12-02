---
slug: 2026-akarma-execution-bound-authorization-agents
title: "Execution-Bound Authorization for Delegated AI Agents"
status: accepted
domains: [ai_engineering]
source_type: academic
source_url: https://arxiv.org/abs/2612.00103
canonical_ids: ["arxiv:2612.00103"]
publisher_or_author: "Akarma et al. — arXiv preprint"
published: 2026-11-30
captured: 2026-12-02
relevance:
  social_science: n/a
  ai_engineering: high
verification: verified
rationale: >-
  Squarely on lens 3/6 (tool-permission models; concrete security controls):
  a named protocol with a working prototype and quantified attack-success
  reduction on a standard benchmark (AgentDojo).
---

# Execution-Bound Authorization for Delegated AI Agents

## Summary

The authors describe an "authorization-execution substitution attack": an
injected agent keeps its valid identity, credential, and permissions but
changes the recipient, resource, or amount of an approved action, so a
credential check alone does not catch the substitution. They propose the
Execution-Bound Delegation Protocol (EBDP): delegations are hash-linked and
cannot widen scope; a separate authorization service issues a single-use
permit tied to the cryptographic hash of one exact call, together with the
delegation chain, policy version, epoch, and optionally resource state; a
gateway re-verifies the chain, allows only the approved call, and records
signed, hash-chained receipts. Under stated assumptions — including an
adversary who controls every agent's model — a trusted gateway is claimed to
enforce execution binding, holder binding, scope containment, chain
integrity, single use, and freshness of expiry/epoch/policy/state; if the
authorization service's signing key is stolen, execution binding fails but
scope containment still holds. EBDP supports both automatic approval (the
planner fixes each call before the agent reads untrusted content) and
confirmed approval (a human approves the exact call), and enforces approvals
without judging their merits.

Reported results: the prototype rejected every tested attack within its
stated guarantees, and a gateway-side policy monitor admitted every
in-policy substitute call. On AgentDojo with a ground-truth oracle, confirmed
approval cut attack success from 47.7% to 0%, at a utility cost (task success
dropping from 68.0% to 60.8%). Automatic approval left attack success nearly
unchanged (46.3%), since it does not involve a human checking the specific
call. Admission (the gateway's per-call check) took 0.60–3.28 ms at
delegation depths 1 to 20 on a single laptop.

## Why it matters

A concrete, measured control against a specific and plausible agent-security
failure mode — an injected agent reusing valid credentials to redirect an
approved action — directly relevant to anyone deploying delegated agents
with real-world side effects (payments, resource allocation, data access).
The explicit trade-off (confirmed approval blocks the attack but costs 7.2
points of utility; automatic approval preserves utility but does not stop
the attack) is itself a usable design input, not just a headline number.

## Verification notes

Fetched the arXiv abstract page directly (v1, submitted 30 Nov 2026). The
summary traces to its stated protocol design and AgentDojo results; no
independent corroboration was attempted beyond the source text — first-
reported result. The security guarantees are stated under the authors' own
threat model and assumptions, which are not independently audited here.

## Updates

None yet.

## Related entries

None yet.
