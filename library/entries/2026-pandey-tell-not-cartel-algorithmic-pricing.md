---
slug: 2026-pandey-tell-not-cartel-algorithmic-pricing
title: "A Tell Is Not a Cartel: When Informative Prices Look Like Algorithmic Collusion"
status: accepted
domains: [social_science]
source_type: academic
source_url: https://arxiv.org/abs/2612.37828
canonical_ids: ["arxiv:2612.37828"]
publisher_or_author: "Rohan Pandey, Shree Murthy — arXiv preprint (cs.LG, cross-listed econ.GN)"
published: 2026-12-22
captured: 2026-12-25
relevance:
  social_science: high
  ai_engineering: low
rationale: >-
  High on competition, regulation and public policy (lens 4): uses
  deep-RL pricing agents in a controlled duopoly to show that one-sided
  informational advantage can look like algorithmic collusion in a price
  "tell" without any coordination, with a named control (agents designed
  to be unable to collude) that regulators' signalling tests currently lack.
verification: partial
---

# A Tell Is Not a Cartel: When Informative Prices Look Like Algorithmic Collusion

## Summary

The authors examine whether a pricing algorithm with better demand
information than its rival reveals that information through its prices in a
way that looks like coordination. Using deep reinforcement-learning pricing
agents in a continuous-time logit duopoly, they derive analytical results on
price pass-through under competitive vs. joint-monopoly settings, then train
"zero-patience" learners explicitly designed to be incapable of collusion.
These zero-patience learners are reported to reveal *more* information in
the uninformed firm's price than patient learners do, while earning less
than competitive profits; altering only what the rival observes is reported
to barely change a standard collusion index. The authors' stated conclusion
is that informative prices alone are not evidence of collusion, and that
collusion-signalling tests need a control group that is structurally
incapable of colluding (unverified beyond the fetched abstract).

## Why it matters

Gives competition-economics and AI-regulation readers a concrete
methodological warning directly usable in antitrust analysis of algorithmic
pricing: a price pattern that looks like a collusive "tell" can arise purely
from one firm's informational advantage, so signalling-based collusion tests
need a no-collusion control baseline — changing how such evidence should be
argued or evaluated (lens 4's "high" bar).

## Verification notes

Read via the fetched arXiv abstract page (WebFetch), not the full paper.
The zero-patience-learner design, the information/profit findings, and the
authors' own stated conclusion are traced to the fetched abstract text.
Verification is `partial`: the simulation's robustness (stated as fragile
under fresh random seeds, per the abstract) and the general applicability
of the continuous-time logit duopoly setup were not independently checked.
ai_engineering relevance is `low`, not `n/a`: the paper uses RL agents as an
economic-modelling device rather than demonstrating a transferable AI
engineering or reliability practice.

## Updates

None yet.

## Related entries

None yet.
