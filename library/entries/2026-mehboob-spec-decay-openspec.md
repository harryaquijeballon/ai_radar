---
slug: 2026-mehboob-spec-decay-openspec
title: "Spec Decay in OpenSpec: An Empirical Study of Spec-Code Contradictions"
status: accepted
domains: [ai_engineering]
source_type: academic
source_url: https://arxiv.org/abs/2612.40537
canonical_ids: ["arxiv:2612.40537"]
publisher_or_author: "Samra Mehboob, Yannic Noller — arXiv working paper"
published: 2026-12-24
captured: 2026-12-28
relevance:
  social_science: n/a
  ai_engineering: high
verification: partial
rationale: >-
  Clears lens 7 (AI-assisted software development): a quantified,
  manually-validated empirical study showing specifications drift out of
  sync with code and tests even under spec-driven development, with most
  contradictions left unresolved at the data cutoff — a measured failure
  mode for anyone relying on specs as a ground truth for agentic coding.
---

# Spec Decay in OpenSpec: An Empirical Study of Spec-Code Contradictions

## Summary

The paper studies spec-code contradictions in spec-driven development
(SDD), where software is implemented from written specifications — a
workflow increasingly used to direct coding agents, though the measured
phenomenon itself (specification drift against tests and code) is not
attributed specifically to AI-agent-authored changes versus human-authored
ones. The authors study 257 OpenSpec repositories (Python, Java,
TypeScript) from the SpecMine dataset: a jury of three LLMs links
specification scenarios to tests, then tracks later test edits and
failures against those scenarios. Results: 10.1% of 2,258 scenario-test
pairs with a later test edit show a contradiction (Python and TypeScript;
none found in Java); 7.7% of 981 checked scenarios show a scenario-code
contradiction (Python and TypeScript). Manual validation of 143 reported
contradictions estimated about 61% of scenario-test and about 53% of
scenario-code contradictions are real. 69.8% of pairs with a scenario-test
contradiction still had an unchanged scenario at the data cutoff
(unverified beyond the abstract: the full manual-validation protocol and
per-language breakdown).

## Why it matters

A directly measured warning for anyone treating specifications as a
reliable ground truth for agentic or spec-driven coding: specs
meaningfully drift out of sync with the code and tests that are supposed
to satisfy them, the contradictions are mostly real on manual check (over
half), and most are never reconciled. This is an actionable signal to
builders of spec-first agent workflows that automated
specification-consistency checking (in the spirit of the jury-of-LLMs
method used here) is needed, not assumed.

## Verification notes

Checked via the arXiv abstract page (arXiv:2612.40537, submitted 24 Dec
2026 07:59:50 UTC, v1). Title, authors, method, and the quantified results
above are traced to the abstract text. Whether the underlying code changes
were agent- or human-authored is explicitly not determinable from the
abstract — the Summary notes this. The full manual-validation
methodology was not independently confirmed — verification is partial. No
secondary coverage found.

## Updates

None yet.

## Related entries

None yet.
