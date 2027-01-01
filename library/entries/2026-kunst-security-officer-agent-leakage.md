---
slug: 2026-kunst-security-officer-agent-leakage
title: "A security officer agent, unlike forewarning, curbs information leaks without stifling collaboration in agent teams"
status: accepted
domains: [ai_engineering]
source_type: academic
source_url: https://arxiv.org/abs/2612.48831
canonical_ids: ["arxiv:2612.48831"]
publisher_or_author: "Jonas R. Kunst, Meeyoung Cha"
published: 2026-12-29
captured: 2027-01-01
relevance:
  social_science: n/a
  ai_engineering: high
verification: partial
rationale: >-
  High on lens 6 (reproducibility, security and governance): a concrete,
  quantified comparison of two defenses against confidential-information
  leakage in cross-organization multi-agent collaboration, showing that
  the obvious defense (forewarning agents) trades away needed information
  sharing while a monitoring "security officer" agent does not — directly
  usable guidance for designing agent-to-agent information-boundary
  controls.
---

# A security officer agent, unlike forewarning, curbs information leaks without stifling collaboration in agent teams

## Summary

The paper studies teams of AI agents that must share information across
organizational boundaries. Using agents built on five open-weight models,
the authors simulated 14,000 collaborations between two five-agent teams
from competing companies and counted leaked confidential items. Leaks
occurred even during ordinary cooperation with no attack attempted, and
six tested social-engineering attacks did not significantly increase
leakage beyond that baseline. A forewarning text that warned agents about
confidentiality cut leakage sharply in three of the five models, but it
also reduced sharing of information the partner genuinely needed, in all
five models. A "security officer" agent that reviewed its own team's
outgoing messages reduced leakage in the same three models without a
significant loss in needed information sharing. Agents that were merely
told they were being watched (without officer feedback) shared less; the
officer's corrective feedback restored that lost sharing. No single
defense worked across all five models. The authors argue that defenses
against agent information leakage should be judged by both what they block
and what they permit agents to still share, not leakage reduction alone.

## Why it matters

A directly actionable finding for anyone building multi-agent systems that
cross organizational or trust boundaries: the intuitive defense
(forewarning agents about confidentiality) has a real collaboration cost
that a monitoring-and-feedback agent avoids, at least for some models —
and since no defense generalized across all five models tested, teams
should evaluate information-boundary controls per-model rather than assume
a single fix transfers.

## Verification notes

Read the arXiv abstract page in full, including the paraphrased abstract,
author list, submission history, and subject classification (primary
cs.CR, cross-listed cs.MA); the paper's full HTML/PDF text was not fetched
this run (no HTML rendering was available at the time of this fetch). All
claims reported above are traceable to the abstract's own stated findings
(the 14,000-collaboration simulation, the baseline-leakage and
attack-non-effect findings, the per-model forewarning and security-officer
results, and the watched-vs-fed-back-agent finding). No independent
corroboration of the specific model-by-model results was attempted, since
this is an unreplicated preprint. No load-bearing claim is flagged
unverified in the abstract itself, so the entry is accepted despite
partial verification.
Consistent with `verification: partial`.

## Updates

- **2027-01-01** — Entry created from the arXiv preprint (submitted
  2026-12-29, appeared in the 31 Dec 2026 cs.CR/cs.MA listing, read in
  today's discovery run).

## Related entries

None yet.
