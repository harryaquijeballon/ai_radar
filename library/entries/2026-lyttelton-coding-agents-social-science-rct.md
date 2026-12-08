---
slug: 2026-lyttelton-coding-agents-social-science-rct
title: "Can coding agents accelerate social science?"
status: accepted
domains: [social_science, ai_engineering]
source_type: academic
source_url: https://www.anthropic.com/research/social-science-rct
canonical_ids: ["anthropic:research/working-papers/2026-03"]
publisher_or_author: "Thomas Lyttelton, Maxim Massenkoff, Nathan Wilmers — The Anthropic Institute"
published: 2026-12-07
captured: 2026-12-08
relevance:
  social_science: high
  ai_engineering: high
verification: partial
rationale: >-
  A preregistered RCT (960 researchers, March-October 2026) directly measuring
  whether coding agents change social-science research output and quality —
  the concrete, evaluable application lens 6 asks for, and a measured result
  on AI-assisted development (ai_engineering lens 7) applied to a research
  workflow rather than conventional SDLC (lens 8). Claims traced to the
  publisher's own report; no independent corroboration available yet given
  same-day publication, and it is a vendor-run evaluation of the vendor's own
  product.
---

# Can coding agents accelerate social science?

## Summary

A randomized controlled trial by The Anthropic Institute (Thomas Lyttelton,
Maxim Massenkoff, and Nathan Wilmers — the project began as MIT research by
Wilmers and Lyttelton, with Anthropic providing accounts via a collaboration
with Massenkoff) tests whether coding-agent access changes quantitative
social-science researchers' output and quality. Of 1,208 qualifying
researchers, 248 were already regular coding-agent users and were excluded
from randomization (followed up separately); the remaining 960 were
randomized, with 400 given two months of free Claude Max (including Claude
Code) and 560 forming the control group. Outcomes and model specifications
were preregistered, and surveys ran at baseline, three months, and six
months (response rates 82% treated, 79% control, 70% early-adopter group).

Adoption effects were large and persistent: regular coding-agent use rose
from 20% to 40% among untreated researchers over the study period, while
treated researchers peaked at 80% during the free period and settled at 46%
by month six, versus 27% in the control group; 31% of treated researchers
converted to a paid plan afterward versus 14% of controls. Treated
researchers used AI more for data cleaning (34% vs. 25%), analysis (42% vs.
35%), and robustness checks (39% vs. 28%), with no detectable difference for
ideation or research design. Treated researchers started 14% more empirical
projects, but paper submissions/postings rose only about 4%, a difference not
statistically distinguishable from zero, and an automated LLM-based grader
(Claude Opus 5.5) found treated and control papers scored comparably on
quality (early adopters, who were not randomized, scored higher: +0.28 SD).
Adoption gaps by field and institution were large and did not close:
economists' use rose from 39% to 72%, versus lower levels in other
disciplines, and researchers at top-25 institutions reached 66% treated-group
use versus 41% elsewhere. Researchers broadly expected AI to match top
humans at data analysis by 2030 (89%) but not at full research cycles (36%)
or breakthrough findings (29%), and exposure to coding agents did not move
these expectations much (unverified: exact pre/post comparison figures for
expectations are not given in the fetched summary).

## Why it matters

This is a rare preregistered causal estimate of coding agents' effect on a
knowledge-work pipeline (research production) rather than on an engineering
benchmark. For social-science readers: a six-month RCT found no detectable
effect on paper output or quality despite a large, sustained adoption
increase — a caution against assuming AI access translates mechanically into
more or better research, and evidence that adoption gaps by field/institution
persist even when access is randomized. For AI-engineering readers: it is
direct evidence that coding-agent gains concentrate in coding/analysis tasks
(the part these tools are built for) and do not by themselves relieve
bottlenecks the authors identify elsewhere in the workflow — data
availability and writing — a concrete data point for anyone evaluating where
"agentic acceleration" claims for research and policy products should and
should not be expected to show up.

## Verification notes

Claims above are traced to the publisher's own report page and its summary,
fetched directly (title, author/affiliation statement, sample sizes,
randomization description, and headline percentages all appear in the
fetched text). No independent corroboration was possible: the report was
published the same day it was captured and no secondary coverage exists yet.
This is a vendor-run RCT of the vendor's own product (Claude Code via Claude
Max) conducted on self-selected volunteer researchers in the US and Canada
who knew they were in a study involving a free Claude account — per this
project's standing vendor-source caveat, this limits generalizability beyond
Anthropic's own tool and user base, which the authors themselves flag as a
limitation (along with the six-month window possibly being too short). No
data/materials release or licence is stated on the page. Verification is
`partial` rather than `verified`: traceable to source text, but the headline
null-result and adoption figures are not yet independently corroborated.

## Updates

None yet.

## Related entries

[2026-wilmers-working-with-ai-enterprise-adoption](2026-wilmers-working-with-ai-enterprise-adoption.md) — same Anthropic Institute research line (Wilmers, Massenkoff) on AI adoption patterns, different population (firms vs. researchers).
