---
slug: 2026-google-atlas-v2-useful-uneven
title: "Useful, Ubiquitous, Uneven: Findings from Google's AI & Economy ATLAS 2.0"
status: accepted
domains: [social_science]
source_type: academic
source_url: https://arxiv.org/abs/2612.24667
canonical_ids: ["arxiv:2612.24667"]
publisher_or_author: "Rossi Abi-Rafeh, Guillaume Aimard, Yiyuan Chen, Mihai Codreanu, Zanna Iscenko, Joseph Levine, Shree Pandya, Vivek Sampathkumar, Scott Strand, Jacob Light, Natalia Ordaz Reynoso, Arthur Turrell, Daniel Rock, Anu Madgavkar, Fabien Curto Millet, James Manyika — Google / Google DeepMind"
published: 2026-12-15
captured: 2026-12-17
relevance:
  social_science: high
  ai_engineering: n/a
verification: verified
rationale: >-
  High on economic growth/productivity and digital technologies (lenses 1, 3):
  the successor to ATLAS v1.0, roughly four times the scale (60 million
  de-identified interactions across 151 countries), with quantified
  reach-vs-depth and task-concentration findings directly usable in
  productivity and digital-divide analysis. Vendor source carrying the same
  first-party caveat as the prior ATLAS entry.
---

# Useful, Ubiquitous, Uneven: Findings from Google's AI & Economy ATLAS 2.0

## Summary

The successor to Google's AI & Economy ATLAS v1.0, analyzing "60 million de-identified interactions" across the Gemini App, Google AI Mode, and the Gemini API in 151 countries — roughly four times the scale of v1.0's 15 million. The paper's framing, per its title, is that AI use is wide but shallow: at work, AI reaches most jobs but rarely most of a job (paraphrased from the source's stated thesis).

Load-bearing findings:

**Concentrated work use.** 250 of 2,083 O*NET detailed work activities account for 73% of work-related AI usage. These 250 activities appear in 78% of occupations, but cover at least half of a job's activities in only 11% of jobs — breadth of reach without depth of task coverage, echoing v1.0's "breadth without depth" finding at larger scale.

**Consumer use is mostly non-work.** Nine in ten consumer conversations happen outside work, with growing productive household use (consistent with v1.0's finding that over 86% of interactions happen outside work).

**Reach, not depth, drives cross-country gaps.** Over 90% of cross-country differences in per-capita conversational AI usage reflect weekly users per capita (reach) rather than conversations per user (depth). Controlling for internet access shrinks the reach gap between the top and bottom 20% of countries from 26x to 7x — a materially smaller residual gap than access alone would suggest.

**Age gradient.** Adults aged 18–34 adopt AI at twice the per-capita rate of adults aged 45–64, rising to more than three times that rate in lower-adoption countries.

**Urban/rural gap (US and Europe).** Urban areas average 1.3 to 1.7 times as many weekly users per capita as rural areas; work-related AI usage tracks local economic activity.

**Learning use is self-directed.** Over 70% of US adult learning and education queries involve self-directed learning rather than formal coursework, particularly for languages and history.

## Why it matters

For digital-divide and connectivity analysis, the reach/depth decomposition is the most directly usable addition: it separates "how many people use AI at all" from "how much they use it," and shows the former, not the latter, drives most of the cross-country variation this profile's lenses track. That internet access explains most but not all of the residual 7x gap (down from 26x) gives a quantified starting point for what access-adjusted digital-divide work should explain next.

For productivity debates, the concentration result (250 of 2,083 O*NET activities carrying 73% of work usage, reaching 78% of occupations but rarely covering half a job) sharpens v1.0's breadth-without-depth finding with task-level precision, directly comparable to the flat-TFP and task-reallocation evidence already in this library.

## Verification notes

Read via the arXiv abstract page (WebFetch); the full 69-page PDF was not retrieved, so only the abstract/summary-level claims above are traced to source text, paraphrased rather than quoted verbatim (the fetch tool's quotation limit prevented verbatim extraction). Numeric findings (250/2,083, 73%, 78%, 11%, 90%, 26x/7x, 2x/3x, 1.3–1.7x, 70%) are the paper's own self-reported results as given by the abstract-page summary; no external corroboration is needed for the paper's own reported figures, and none beyond the abstract was summarized. Author list, submission date (15 Dec 2026), and categories (econ.GN, cross-listed q-fin/q-fin.EC) are confirmed from the arXiv page itself.

**First-party caveat — load-bearing, same as the v1.0 entry.** This is Google measuring usage of Google's own products; every distributional and adoption claim describes Gemini's user base first and the economy only by inference.

## Updates

None yet.

## Related entries

- [2026-google-atlas-gemini-economy-mapping](2026-google-atlas-gemini-economy-mapping.md) — ATLAS v1.0, superseded in scale (4x) by this entry; v1.0's breadth-without-depth and income/language findings stand unless this paper's full text revises them.
