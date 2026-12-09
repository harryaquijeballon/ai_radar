---
slug: 2026-dan-failures-treated-as-successes
title: "When Failures Are Treated as Successes: A Contract-Guided Study of Agent Integrations"
status: accepted
domains: [ai_engineering]
source_type: academic
source_url: https://arxiv.org/abs/2612.10809
canonical_ids: ["arxiv:2612.10809"]
publisher_or_author: "Tairan Dan"
published: 2026-12-07
captured: 2026-12-09
relevance:
  ai_engineering: high
  social_science: n/a
verification: verified
rationale: >-
  High on lens 4/5 (evaluation and deterministic guardrails; observability
  and debugging): names and locates a specific, reproducible class of
  silent failure-masking defects in widely used agent-framework tool-result
  conversion paths, with a concrete, testable fix recommendation.
---

# When Failures Are Treated as Successes: A Contract-Guided Study of Agent Integrations

## Summary
The paper studies what happens when an agent framework converts a failed
tool result between protocol and runtime formats: the converted object can
retain its error text while the host framework still treats the call as
successful. The author examines nine conversion paths across five
open-source implementations — Microsoft Agent Framework (Python and Go),
Google ADK, LlamaIndex, and BeeAI (TypeScript) — combining contract analysis
with three matched executions per case (a failed tool call through the
original converter, the same failure routed through the host's error
channel, and a successful control), plus targeted converter edits and
public-API reruns to isolate effects on outgoing requests and runtime
policies. In Microsoft Agent Framework's Python implementation, two
adjacent serializers independently drop failure status: fixing only one
restores the error on the wire but leaves the outgoing Bedrock request
marked successful, and an empty error string survives both fixes while
still evaluating as success at the consumer. In the Go implementation, full
MCP failure payloads survive, but an alternative error-channel mapping
changes how the consecutive-error budget behaves, so identical "continue"
decisions can hide divergent internal failure counters. Across the nine
conversion paths, the contract analysis found one directly supported
defect, five conditional cases, two unresolved ordinary-return paths, and
one permitted policy contrast; a sequence-limit experiment on the Go
implementation ran 90 combinations across 270 directly instrumented matched
executions. The author concludes that some conversions must preserve
failure status end-to-end, that regression tests must span composed
conversions and inspect step-level policy state (not just the final
decision), and that contracts should determine expected consumer behavior.

## Why it matters
Names a specific, reproducible, cross-framework defect class — silent
tool-failure status loss across protocol/runtime conversion boundaries —
in five widely used open-source agent frameworks, with the exact conversion
paths where it occurs. For anyone building or debugging tool-using agents
on these frameworks, this gives a concrete thing to test for (does a
converted failure still register as a failure at every downstream
consumer?) rather than trusting that "the error text is still there"
means the error was actually handled as one.

## Verification notes
Read from the arXiv abstract page (arXiv:2612.10809, submitted 7 Dec 2026,
10:43 UTC). The specific framework names, the MAF Python double-serializer
defect, the Go error-channel/budget interaction, and the scope figures
(9 conversion paths, 5 implementations, 90 combinations, 270 instrumented
runs) are stated directly in the abstract and traceable to it.
Verification: `verified` for the stated findings; independent replication
not attempted this run.

## Updates

- None yet.

## Related entries
[2026-li-quotebench-command-path-failures](2026-li-quotebench-command-path-failures.md) — related: another study of automated evaluation/scoring hiding genuine command/tool-path failures behind a passing signal.
