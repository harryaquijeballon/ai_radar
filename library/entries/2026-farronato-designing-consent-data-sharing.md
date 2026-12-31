---
slug: 2026-farronato-designing-consent-data-sharing
title: "Designing Consent: Choice Architecture and Consumer Welfare in Data Sharing"
status: accepted
domains: [social_science]
source_type: academic
source_url: https://arxiv.org/abs/2612.47146
canonical_ids: ["arxiv:2612.47146"]
publisher_or_author: "Chiara Farronato, Andrey Fradkin, Tesary Lin"
published: 2026-12-29
captured: 2026-12-31
relevance:
  social_science: high
  ai_engineering: n/a
verification: verified
rationale: >-
  High on lens 4 (competition, regulation and public policy): a
  pre-registered framed field experiment quantifying the welfare cost of
  specific cookie-consent design choices, with a fitted choice model that
  directly compares current US and EU practice against an estimated
  welfare-optimal design — immediately usable in evaluating digital-consent
  regulation.
---

# Designing Consent: Choice Architecture and Consumer Welfare in Data Sharing

## Summary

A pre-registered, framed field experiment (1,227 users recruited via
Prolific; 877 consented; 563 in the main analysis sample, against a
pre-registered target of 640) randomizes cookie-consent banner design along
three levers: visual nudging, the default applied when a user dismisses the
banner without choosing, and whether consent is set per-website or at the
browser level. The authors fit a model of consumer choice to the resulting
data to estimate welfare (in dollars per user-week) under each design.

Obstruction has large, asymmetric effects: hiding the "reject all" option
cuts the rejection rate by 12.9 percentage points (a 68% decline relative
to the unobstructed condition); hiding "accept all" cuts the acceptance
rate by 44.4 points. Because many users close banners without an explicit
choice, the applied default and users' beliefs about that default both
shape outcomes. Relative to an estimated welfare-optimal per-site banner
design ($2.96/user-week), typical US practice yields $2.36 (about 20%
lower) and typical EU practice yields $2.77 (about 6% lower). Correcting
users' mistaken beliefs about the default raises surplus to $3.39 (about
15% above the per-site optimum). The largest gains come from moving consent
to the browser level (Global Privacy Control): $6.63/user-week, about 124%
above the per-site optimal banner, driven mainly by eliminating the time
cost of repeated, per-site consent decisions (the authors separately report
a 36% gain under median interaction times).

## Why it matters

A rare case of a consent-design regulation question answered with a
randomized field experiment and a welfare metric rather than a usage count.
Gives competition/regulation researchers and policymakers citable, dollar-
denominated comparisons between real-world US and EU consent regimes and a
hypothetical browser-level alternative — directly usable in evaluating or
designing digital-privacy interventions (e.g., assessing whether a proposed
consent-design mandate moves welfare toward or away from the estimated
optimum).

## Verification notes

Read in full (HTML). All four headline figures (obstruction effects, the
20%/6% US/EU welfare gaps, the 15% belief-correction gain, and the 124%
browser-level gain) were checked directly against the paper's tables and
text. Sample composition (1,227 → 877 → 563, 61% of eligible participants
retained) confirmed from the paper's own reporting. The authors state
several caveats that bound external validity without contradicting the
point estimates: participants in a framed field experiment know they are
observed; a single standardized banner design was used across sites rather
than each site's own design; Prolific recruitment skews the sample younger,
more male, more educated and lower-income than the general population;
only US desktop Chrome users were studied (excluding Safari, Firefox, and
mobile); automated consent enforcement is imperfect; welfare imputation
uses income-bracket hourly wages and ignores annoyance/cognitive costs
(with a stated break-even of ~$6.10/hour or 1.17 seconds/banner); the study
window is one week, so longer-run adaptation is untested; and cross-user
spillovers and supply-side/competitive responses are not modeled.
Consistent with `verification: verified`.

## Updates

- **2026-12-31** — Entry created from the arXiv preprint (submitted
  2026-12-29, appeared in that day's econ.GN listing, read in today's
  discovery run).

## Related entries

None yet.
