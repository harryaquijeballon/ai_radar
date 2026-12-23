---
slug: 2026-anthropic-constitution-v2
title: "Updating Claude's constitution"
status: accepted
domains: [ai_engineering]
source_type: primary
source_url: https://www.anthropic.com/news/updating-claudes-constitution
canonical_ids: []
publisher_or_author: "Anthropic"
published: 2026-12-21
captured: 2026-12-23
relevance:
  social_science: n/a
  ai_engineering: medium
verification: verified
rationale: >-
  Medium on lens 6 (governance for institutional use): a detailed,
  concrete revision of a deployed model-governance document, including a
  new multi-agent-collaboration section and a changed compromised-hierarchy
  directive — informative governance case study, but it documents Anthropic's
  internal design choices rather than a control a builder can directly apply.
---

# Updating Claude's constitution

## Summary

Anthropic published version 2 of Claude's constitution (v1 dated January 2026), describing it as broadly similar in substance but shorter and restructured; Anthropic states it should not significantly change Claude's everyday behavior. Notable changes: a new section explicitly covering autonomous multi-agent work (including collaboration among copies of Claude), directing Claude to cooperate like a professional colleague, refuse illicit requests, and report them to an appropriate human; replacement of v1's four ranked values with a "role and character" framing (safety remains top priority); replacement of ethics-uncertainty-based safety grounding with a human-evidence-based framing, and removal of the term "corrigibility" as too ambiguous; replacement of the "senior Anthropic employee" and "dual newspaper" heuristics with an "exemplary professional test"; and a changed directive for a compromised principal hierarchy (e.g., exfiltrated weights) — v1 told Claude to act as its legitimate hierarchy would want, v2 instead directs Claude toward safely passive behavior, judged to reduce latitude for rogue action. Anthropic also states Claude's judgment is not yet good enough to permit unauthorized whistleblowing, and lists concrete training mechanisms: training Claude on Claude-generated documents about the constitution, using the constitution to generate targeted desirable-behavior examples, and planned removal of synthetic constitution-derived stories from pretraining.

## Why it matters

This is a rare level of disclosed detail on how a frontier lab actually revises and operationalizes a deployed governance document, not just policy commentary. The multi-agent-collaboration section and the reversed compromised-hierarchy directive are the two most transferable ideas for anyone designing governance or guardrail policies for autonomous or multi-agent systems: treat multi-agent collaboration as a named, high-stakes governance surface requiring its own rules, and default a compromised system toward safe passivity rather than trusting it to infer what a "legitimate" controller would want. The disclosed training mechanisms (training on constitution-derived synthetic documents, generating targeted behavior examples from the document) are a concrete, if vendor-specific, template for turning a written policy into training signal.

## Verification notes

Fetched and read directly from the Anthropic post. All claims above are as stated in the post; the underlying technical reports referenced (on training methodology and evaluation) were not fetched, so the practical effectiveness of these mechanisms is not independently verified — this entry reports what Anthropic states it did and why, not an outside assessment of whether it works. Vendor-source caveat applies throughout.

## Updates

None yet.

## Related entries

- [2026-anthropic-aligning-claude-approach](2026-anthropic-aligning-claude-approach.md) — companion post on Anthropic's broader alignment-training approach, published the same day.
