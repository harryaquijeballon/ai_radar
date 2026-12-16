---
slug: 2026-legate-yang-economic-index-undercurrents
title: "Anthropic Economic Index report: Undercurrents"
status: accepted
domains: [social_science]
source_type: primary
source_url: https://www.anthropic.com/research/economic-index-december-2026-report
canonical_ids: []
publisher_or_author: "Legate-Yang, Eva Lyubich, Ryan Heller, Maxim Massenkoff, Peter McCrory — Anthropic Economic Index"
published: 2026-12-15
captured: 2026-12-16
relevance:
  social_science: high
  ai_engineering: low
rationale: >-
  Lens 1 (growth/productivity): a difference-in-differences estimate linking
  Claude task-exposure to measured industry productivity growth (BEA/BLS
  data, 63 industries) with a quantified, cautious AI contribution range
  (0.3-1 pp/year), plus matched CPS unemployment/wage and enrollment evidence
  — a citable, methodologically explicit instalment of the recurring
  Economic Index series this library already tracks.
verification: verified
---

# Anthropic Economic Index report: Undercurrents

## Summary

The December 2026 instalment of Anthropic's recurring Economic Index
report series. Using the observed share of Claude tasks mapped to
occupations, industries and college majors as an "exposure" measure, the
report compares productivity, employment, pay and enrollment trends in
more- versus less-exposed segments of the US economy.

**Findings:**
- Output per hour in the most AI-exposed industries is up over 20% since
  late 2022, versus about 3% in less-exposed industries; a 10-point rise in
  industry exposure is associated with 2.4 points more annual productivity
  growth (95% CI: 1.2-3.5), using BEA output and BLS hours data for 63
  industries in a difference-in-differences design against 2020-2024
  trends.
- The report's own cautious estimate is that AI has added 0.3-1 percentage
  point per year to US labor productivity growth since 2025; it states AI is
  likely not the only cause of the exposed-industry divergence.
- "AI has not visibly affected unemployment or wages" (CPS data): the
  unemployment gap between more- and less-exposed workers has held at about
  one percentage point since 2022, with real pay trends moving together.
- Among a re-interviewed panel of ~650 Claude users, the share in
  more-exposed jobs reporting AI raises their productivity "a lot" or
  "enormously" rose from 73% to 84% (April to October 2026); estimated
  AI-handleable task share rose from 36% to 44% over the same period.
- A 10-point rise in major-level exposure predicts a 3.1% drop in
  enrollment; computing-major enrollment is down almost 20% from its 2024
  peak (National Student Clearinghouse data), after rising 54% from 2017 to
  2024.
- The labor share has resumed declining since 2025.
- Alongside the report, Anthropic published a December 2026 Economic Index
  data release (standardized monthly Chat/Cowork, API and Claude Code
  datasets through October 2026, on Hugging Face) — a "fresh baseline" the
  report notes is not a direct continuation of earlier pipeline versions.

**Stated limitations (unverified claims carried as the report's own
caveats, not independently checked):** findings are correlational — remote
work, interest-rate and trade shocks may explain part of the divergence,
and the authors suspect simple estimates overstate AI's contribution;
survey respondents are personal-plan Claude users only, with small,
unweighted sub-samples; CPS unemployment misses first-time job seekers, and
young graduates are ~2% of the labor force; industry data ends Q2 2026 and
Fall 2026 enrollment figures are preliminary; tariffs may distort wholesale
trade productivity; total factor productivity has not clearly risen since
2025; the Clearinghouse did not review or endorse the report.

## Why it matters

A recurring, increasingly methodologically explicit vendor-side measure of
where AI usage and economic outcomes move together — now with an actual
quantified productivity-growth range (0.3-1 pp/year) researchers can cite,
compare against independent estimates (e.g. OECD's G7 productivity-gains
work already in this library), or challenge. The unemployment/wage
null-result and the enrollment decline are both citable as counter-evidence
to stronger claims made elsewhere about AI's current labor-market impact.
Publisher caveat: Anthropic has a direct stake in how AI's economic effects
are perceived; treat the usage-based exposure measure as describing
Claude's own user base first, and the self-reported productivity-perception
figures as subject to the same personal-plan sampling limits noted above.

## Verification notes

Claims traced to the Anthropic research page (source directly fetched
2026-12-16) and its companion data-release page; both pages' prose matches
the figures summarized above. No independent corroboration attempted for
first-party productivity/survey figures (a vendor cannot self-corroborate);
the BEA/BLS/CPS/National Student Clearinghouse data sources are named by
the report but not independently re-pulled. Verification: `verified` —
every claim summarized above traces directly to the fetched source text;
the report's own causal caveats (correlational, not causal) are carried
into the Summary rather than asserted as fact.

## Updates

None yet.

## Related entries

[2026-massenkoff-economic-index-cadences](2026-massenkoff-economic-index-cadences.md) — the prior (June 2026) instalment of the same Economic Index report series.
