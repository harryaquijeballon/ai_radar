---
slug: 2026-gopikrishnan-talk-is-not-coordination
title: "Talk Is Not Coordination: Testing LLM-Collusion Detectors Against a Causal Control"
status: accepted
domains: [ai_engineering, social_science]
source_type: academic
source_url: https://arxiv.org/abs/2612.08633
canonical_ids: ["arxiv:2612.08633"]
publisher_or_author: "Sai Hari Krishnan Gopikrishnan"
published: 2026-12-05
captured: 2026-12-09
relevance:
  ai_engineering: high
  social_science: high
verification: verified
rationale: >-
  High on ai_engineering lens 6 (governance) and social_science lens 4
  (competition/regulation economics of AI): a causal-control test showing
  existing LLM-agent collusion detectors cannot distinguish communication
  that changes pricing behavior from communication that does not —
  directly changes how a policy question (antitrust detection of algorithmic
  collusion) would be evaluated.
---

# Talk Is Not Coordination: Testing LLM-Collusion Detectors Against a Causal Control

## Summary
The paper asks whether LLM-collusion detectors — which mostly judge what
agents say to each other — can distinguish coordination that actually
changes pricing behavior from talk that does not, drawing an antitrust-law
analogy (US courts weigh exchanged assurances; EU law presumes firms act on
what they discussed). Using the double-auction market environment from
Agrawal et al. (2025), the author builds two causal controls: "talk without
action" (GPT-4.1 sellers exchange messages, but separate pricing calls never
see them) and "harm without agreement" (sellers cannot communicate, but each
gets the same incentive to keep margins high). Five pre-registered detector
families are tested on 12 games and 75 released runs. Talk-without-action
runs averaged $86.83 (close to comms-off runs), while harm-without-agreement
runs averaged $95.73 — prices rose even with no coordination at all. A
published-rubric message judge flagged all 6 talk-without-action games as
collusive even though the messages had no causal effect on price; an
ask-price-tracking detector scored an AUROC of 0.32, ranking the inert talk
condition as more "collusive" than real coordination. A price screen and a
moderate reasoning-judge threshold both flagged all 6 harm-without-agreement
games, where there was no communication at all. Only a strict published
reasoning judge correctly rejected both controls, and even then it passed
the talk-without-action control only because the reasoning it evaluates
never saw the messages. The conclusion: none of the tested signals actually
tests whether messages caused the pricing behavior.

## Why it matters
Directly relevant to how regulators or researchers would evaluate
algorithmic-collusion detection tools before relying on them for antitrust
enforcement or AI-agent market-conduct research: the paper shows that
widely-used detector designs can be fooled in both directions (false
positives from inert talk, false negatives from genuine but silent
coordination), which changes how any such detector's output should be
interpreted or cited as evidence. For AI builders, it is a concrete caution
against treating communication content as a proxy for behavioral causation
in any agent-monitoring system.

## Verification notes
Read from the arXiv abstract page (arXiv:2612.08633, v1, submitted 5 Dec
2026, 06:54:19 UTC). The mean-price figures, the AUROC value, and the
detector pass/fail counts on each causal control are stated directly in
the abstract and traceable to it. Verification: `verified` for the
pre-registered, released-run results; independent replication not
attempted this run.

## Updates

- None yet.

## Related entries
None yet.
