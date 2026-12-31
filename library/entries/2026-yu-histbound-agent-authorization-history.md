---
slug: 2026-yu-histbound-agent-authorization-history
title: "HistBound: Checking and Enforcing Authorization History Scopes for Persistent LLM Agents"
status: accepted
domains: [ai_engineering]
source_type: academic
source_url: https://arxiv.org/abs/2612.45906
canonical_ids: ["arxiv:2612.45906"]
publisher_or_author: "Yinbo Yu et al."
published: 2026-12-29
captured: 2026-12-31
relevance:
  social_science: n/a
  ai_engineering: high
verification: verified
rationale: >-
  High on lens 6 (reproducibility, security and governance): a concrete
  runtime framework and benchmark for a named failure mode in persistent
  agent systems — authorization history scoped too narrowly (fragmenting
  shared histories) or too broadly (merging unrelated ones) across
  sessions, worker handoffs, and failures — with quantified before/after
  results on unsafe-commit prevention.
---

# HistBound: Checking and Enforcing Authorization History Scopes for Persistent LLM Agents

## Summary

Persistent LLM agents take consequential actions across tasks, sessions,
worker handoffs, and failures, so correct authorization depends on
tracking prior approvals, protected-data accesses, and cumulative resource
use against the *right* history — which may not align with the runtime
session or principal identity. A scope drawn too narrowly fragments shared
histories and can permit unauthorized actions; one drawn too broadly
merges unrelated histories and can wrongly deny legitimate requests.
HistBound makes each policy's history owner explicit, verifies that
events, storage keys, and lifecycle transitions preserve that scope,
applies domain-specific scope invariants, and uses transactional gates at
runtime to mediate external effects and coordinate concurrent reservations.

Reported results: on a 2,304-episode synthetic benchmark (288 author-
specified base policies across four monitor families, six application
domains, and six logical owner scopes, isolating history-key selection
from policy logic and agent behavior), HistBound matches a full-history
oracle on all 2,304 episodes, while fixed-key baselines produce 3,456 false
allows and 5,760 false denials across 16,128 evaluations. A 312-input
contract-compiler test correctly rejects all 160 structural contradictions,
returns UNRESOLVED on all 88 evidence-deficient inputs, and accepts all 40
consistent, correctly scoped contracts (24 coherent-but-wrong-scope
contracts pass structural checks alone, requiring the separate domain
check). In a runtime test, HistBound prevents 0/80 unsafe commits when one
owner crosses an identity-changing boundary, versus 80/80 unsafe commits
under runtime-local state, with no duplicate effects across 360 recovery
trials. Against LLM-driven workloads (792 intervention trials), it blocked
all 85 unauthorized tool attempts and admitted all 395 authorized ones.

## Why it matters

Names and benchmarks a specific, underexamined authorization failure mode
in long-lived agent deployments — picking the wrong *history scope*, not
just the wrong permission — and gives builders a concrete mechanism
(explicit scope ownership, transactional gates, domain invariants) plus a
benchmark to test their own agent-authorization systems against the same
failure class.

## Verification notes

Read in full (HTML). All reported counts (2,304-episode oracle match,
16,128 fixed-key evaluations, the 312-input and 96-input mutation tests,
the 80/80-vs-0/80 runtime comparison, 360 recovery trials, and the 792
LLM-workload trials) were checked directly against the paper's text; none
is a single aggregate "detection rate" and the different test sets should
not be combined, which the entry's Summary preserves. The authors
themselves note real limitations: structural consistency does not prove
the declared owner matches the intended business scope; domain-scope
invariants are demonstrated only for the supported policy families, with
only one native domain-check case (MasuGate C5) tested; the benchmark's
expected decisions depend on the authors' own policy specifications;
AgentCore results are local replays of documented semantics, not a
deployed service; the approach assumes complete mediation and trustworthy
identity/lifecycle evidence; non-idempotent, non-queryable providers can
stall unresolved dispatches indefinitely; several test sets are small (20
MasuGate cells, 5 native cases, 100 crash runs), so reported rates carry
wide uncertainty; and no false-positive rate or precision/recall is given
for domain checks. Consistent with `verification: verified`.

## Updates

- **2026-12-31** — Entry created from the arXiv preprint (submitted
  2026-12-29, appeared in today's cs.SE listing, read in today's discovery
  run).

## Related entries

None yet.
