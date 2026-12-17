---
slug: 2026-munyikwa-agentic-task-ecosystem
title: "The Agentic Task Ecosystem: A Supply-Side Record of Agentic Automation"
status: accepted
domains: [social_science, ai_engineering]
source_type: academic
source_url: https://arxiv.org/abs/2612.17438
canonical_ids: ["arxiv:2612.17438"]
publisher_or_author: "Zanele Munyikwa, Campbell Lund, Thomas Euyang, Aidan Peppin, Marzieh Fadaee"
published: 2026-09-24
captured: 2026-12-17
relevance:
  social_science: high
  ai_engineering: medium
rationale: >-
  High on economic growth/automation measurement (lens 1) and AI applied to
  social-science research (lens 6): an open, 694,000-tool dataset built
  bottom-up from ~123,000 public MCP server listings and matched to O*NET
  occupational tasks, offering a genuine supply-side automation-exposure
  measure distinct from the usual demand-side task surveys. Medium on tool
  use/MCP (lens 3): the dataset itself is MCP-grounded but the paper's
  contribution is economic measurement, not MCP engineering practice.
verification: verified
---

# The Agentic Task Ecosystem: A Supply-Side Record of Agentic Automation

## Summary

Introduces the Agentic Task Ecosystem (ATE), an open dataset of roughly 694,000 deduplicated tools drawn from about 123,000 public MCP server listings, built as a supply-side signal of what work developers make available to AI agents — contrasting with the usual demand-side approach of asking which occupational tasks AI *could* do. The authors match tools to O*NET occupational tasks top-down and build a taxonomy of the full tool corpus bottom-up, then examine how tool coverage varies across 178 occupations.

Load-bearing findings: under a strict matching standard, only 2.6% of tools map cleanly onto a complete O*NET task — tool descriptions are often finer- or coarser-grained than recorded tasks, and granularity mismatches run in both directions. A small set of tool categories has no O*NET precedent at all, many involving managing agents themselves (agent-management as a new category of work). The authors argue task-level exposure measures therefore bound automation activity rather than measuring it directly. Matched tasks fall near the midpoint of an occupation's expertise distribution on average, with no relationship between coverage volume and where tasks fall on that distribution. Tool reach is relatively specialized in computing and healthcare but relatively routine in production and legal work, and reaches further into specialized work wherever digital information is central to an occupation's expertise.

## Why it matters

For growth and automation-measurement work, this supplies a supply-side complement to the many demand-side exposure indices already in this library (ATLAS, the Anthropic Economic Index, O*NET-exposure studies): it measures what capability has actually been built and published for agents to call, not what a model could plausibly do if asked. The 2.6% clean-match rate is a concrete caution against reading tool or capability counts as task-automation counts, and the finding that task-level exposure measures only bound (rather than measure) automation activity is directly applicable to interpreting any of the other usage-mapping entries in this library.

For AI-applied-to-social-science-research purposes, the top-down/bottom-up matching method against O*NET is a reusable template for future supply-side automation studies.

## Verification notes

Read via the arXiv abstract page (WebFetch), not the full 32-page PDF; claims above are as reported by the abstract/summary. Quantified figures (694,000 tools, ~123,000 MCP servers, 2.6% clean-match rate, 178 occupations) are the paper's own self-reported results, traced to the abstract text; no external corroboration is needed for the paper's own figures. Submission date (24 September 2026) and categories (cs.CY primary, cross-listed cs.AI and econ.GN) are confirmed from the arXiv page; the paper reappeared in today's econ.GN "recent" listing as a cross-list, which is this run's discovery path to it — the engine's current discovery-window rule (ENGINE.md P6.1, revised 2026-10-26) treats a cross-list as visible on the day it is listed and bars date-only rejection within the 7-day cap, so this is treated as new on the merits rather than rejected for its September submission date.

## Updates

None yet.

## Related entries

- [2026-google-atlas-v2-useful-uneven](2026-google-atlas-v2-useful-uneven.md) — demand-side usage mapping (what people ask AI to do) as a complement to this paper's supply-side tool-availability mapping.
- [2026-frank-rock-beane-ai-exposure-overread](2026-frank-rock-beane-ai-exposure-overread.md) — shares this paper's caution against overreading exposure/capability measures as direct automation measures.
