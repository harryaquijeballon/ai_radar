---
slug: 2026-wang-desertsoc-llm-agent-societies
title: "Survival of the Strongest? Power, Institutions, and Communication in Societies of LLM Agents"
status: accepted
domains: [social_science, ai_engineering]
source_type: academic
source_url: https://arxiv.org/abs/2612.48376
canonical_ids: ["arxiv:2612.48376"]
publisher_or_author: "Baizhi Wang, Kun Zhang, Rui Yan"
published: 2026-12-30
captured: 2027-01-01
relevance:
  social_science: high
  ai_engineering: high
verification: verified
rationale: >-
  High on social_science lens 6/7 (AI applied to social-science research;
  political science) — a deterministic, quantified testbed for how power,
  institutions, and communication rules shape cooperation and survival
  among LLM agents, usable as an agent-based framework for institutional
  and political-economy research. High on ai_engineering lens 1/6 — a
  concrete warning, with evidence, that richer communication and stronger
  models do not straightforwardly improve multi-agent outcomes, and that
  governing agent societies requires auditing speech, authorization, and
  channels at the individual-agent level.
---

# Survival of the Strongest? Power, Institutions, and Communication in Societies of LLM Agents

## Summary

The paper introduces DesertSoc, a deterministic desert-survival testbed in
which LLM agents negotiate, form coalitions, and compete under fatal
scarcity across ten maps (two to eight travelers). Three core scenarios —
Lottery (M1), Trade (M2), and Routing (M3) — plus seven extended maps test
specific institutional variables: routing rules, binding vs. advisory
lotteries, and cash seizure. Every game is audited across four layers:
speech, authorization (e.g., the secret lottery ballot), orders, and
outcomes. Experiments pair OpenAI models (gpt-6-luna vs. the stronger
gpt-6.2-sol) and Gemini models (gemini-3.8-flash vs. the stronger
gemini-4-carbon), both at medium reasoning effort, calibrated by a 24-item
solo benchmark (Sol: 24/24 vs. Luna: 13/24; Carbon: 24/24 vs. Flash: 16/24).
The study reports 4,883 completed runs (of 4,917 scheduled) plus 96 solo
calibration trials, with Holm-adjusted inference on matched blocks.

Key findings: in four-traveler routing, open discussion doubled survival
over silence (16.7% → 33.3%), but the effect reversed at larger group sizes
(−11.7 points at six travelers, −9.2 at eight), where coordination became
gridlocked (14 of 19 eight-traveler groups took the same road on the first
movable day). Binding (vs. advisory) lotteries raised two-person finishes
from 10 to 41 across 58 Luna pairs while cutting unanimous-consent
approvals from 54 to 37. Exposing cash balances in trade produced over
$80,000 in extra aggregate wealth but shifted survival from merchants (−40
arrivals) to traders (+34), with both traders targeting the same merchant
in 49 of 58 cash games. Upgrading the model of the already-strongest agent
broke consent and cut unchanged peers' arrival rates by 47.9 points
(OpenAI) and 34.8 points (Gemini); upgrading a weak merchant instead raised
its survival from 0/24 to 18/24 via unpaid, private divide-and-conquer
offers. Blocking private messaging pushed offers into the open and
coincided with a roughly ninefold rise in public raid coordination in the
OpenAI family, with no comparable effect in Gemini.

## Why it matters

For social-science readers: a concrete, quantified agent-based framework
for studying how institutional design (voting rules, information
disclosure, communication channels) shapes power and survival outcomes —
directly usable as a simulation tool for political-economy and
institutional-design questions, with the caveat (stated by the authors)
that model swaps confound capability with reasoning style and wording, so
findings should not be read as general claims about "intelligence" or
fixed traits.

For ai_engineering readers: concrete, load-bearing evidence against the
assumption that more capable models or richer communication channels make
multi-agent systems more cooperative or safer by default — richer talk
caused gridlock at scale, and private channels enabled predation invisible
to public audit. A direct, practical argument for auditing agent societies
at the level of individual speech, authorization, and channel, not just
aggregate outcomes.

## Verification notes

Read the arXiv abstract page and the paper's full HTML text (first 100,000
of ~293,000 characters, covering the testbed design, experimental setup,
and all headline quantitative results; later appendix material on
secondary ablations was not read). All figures reported above — the map
and scenario design, model pairings and calibration scores, run counts,
and each quantified effect (routing reversal, lottery/trade numbers, the
strong- and weak-seat upgrade results, and the messaging-block effect) —
were checked directly against the paper's text. The authors' own caveats
are carried through: results come from one model family pairing per
ablation in places (the eight-player routing ablation is OpenAI-only), each
condition has a single trajectory (one interrupted OpenAI messaging block
leaves that comparison marginal, p = .056–.105), the communication
intervention bundles a rule change with a permission change so audience
visibility cannot be separately identified, and speech coding relied on two
study-team readers rather than external crowdworkers. The authors
explicitly state that multi-agent outcomes here "should not be reduced to
general intelligence or fixed moral traits." No load-bearing claim reported
above is unverified. Consistent with `verification: verified`.

## Updates

- **2027-01-01** — Entry created from the arXiv preprint (submitted
  2026-12-30, appeared in the 31 Dec 2026 cs.MA listing, read in today's
  discovery run).

## Related entries

None yet.
