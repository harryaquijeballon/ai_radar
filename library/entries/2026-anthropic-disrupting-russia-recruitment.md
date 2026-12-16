---
slug: 2026-anthropic-disrupting-russia-recruitment
title: "Disrupting the use of Claude in a deceptive recruitment operation for Russia's war in Ukraine"
status: accepted
domains: [ai_engineering, social_science]
source_type: primary
source_url: https://www.anthropic.com/news/disrupting-deceptive-recruitment-russia
canonical_ids: []
publisher_or_author: "Anthropic Threat Intelligence"
published: 2026-12-15
captured: 2026-12-16
relevance:
  ai_engineering: high
  social_science: medium
rationale: >-
  Lens 6 (ai_engineering: security and abuse detection): a detailed,
  quantified real-world misuse case with named detection trigger, response
  process, and published indicators of compromise/YARA rule — concrete
  material for abuse-detection practice. Lens 7 (social_science: political
  science/geopolitics): a documented case of AI-enabled deceptive
  recruitment feeding a state's war effort, with cross-platform response
  evidence (Meta, OpenAI).
verification: partial
---

# Disrupting the use of Claude in a deceptive recruitment operation for Russia's war in Ukraine

## Summary

Anthropic reported disrupting an operation (internally labelled GTG-23003)
that used deceptive job offers to recruit foreign nationals into one-year
contracts with Russia's Armed Forces. The operation was run by Skala
Technologies LLC, a Moscow software firm the investigation assessed as a
front for recruitment, targeting economically vulnerable job seekers in
countries including Zimbabwe, the DRC, and Ecuador with offers of
noncombat jobs paying roughly $15,000 up front and $2,500/month. Anthropic
states the reviewed records indicate the advertised bonus was never
intended to be paid in full, and that recruits were in fact meant for
combat roles.

Claude was used as the operation's "back office": building a recruitment
CRM, drafting recruiter scripts, building and maintaining a visa-processing
app ("OneClickVisa") that the report says doubled as a surveillance tool,
producing payroll sheets and dashboards, and planning travel routes. Claude
refused some requests, including falsifying a bank statement, copying a
travel voucher, creating fake guarantee letters, and adding military
content to promotional materials.

**Detection and response:** An automated usage-policy-violation flag in
September 2026 (after an account had been active roughly 3.5 months) led
Threat Intelligence to find at least 12 accounts supporting the larger
operation. Anthropic banned the accounts, built new detection methods
already used to ban replacement accounts, created a dedicated
policy/detection/review process for deceptive recruitment, and shared
indicators with other platforms, governments, and partners (including
INPACT and human-rights organizations) without contacting targeted
individuals directly. It published indicators of compromise and a YARA
rule. Meta removed the network and banned associated WhatsApp accounts;
OpenAI published its own report on the same operation.

**Quantified details:** at least 52 operation staff (about 30 salaried)
across five Moscow offices; ads ran in at least nine countries, with one
day's spend ($390 on 2026-08-27) generating 1,153 leads (~$0.34 each);
about 190 people entered the pipeline in September 2026, with at least 61
processed for visas, at least 15 recorded arriving in Russia, and one
recorded as enlisted; managers were quota-bound (30 leads/day, 3
recruits/month); the operation charged recruits roughly RUB 2.4-3.4 million
(~$29,000-$41,500) and paid a $1,000 referral bonus; the surveillance app
responded to 35 commands triggering 26 actions; staff used at least 40
proxy servers.

## Why it matters

A specific, well-evidenced template for how a state-linked abuse operation
structured its use of an LLM (CRM/script-generation/dashboard/surveillance
tooling) and where the model refused — directly useful for anyone building
abuse-detection heuristics or usage-policy enforcement (lens 6). It is also
a concrete, sourced data point for research on AI's role in
state-sponsored coercive recruitment and the information ecosystem around
an active war (lens 7), with corroborating action from two other platforms
cited as cross-checks.

## Verification notes

Claims traced to the Anthropic report (source directly fetched
2026-12-16); the quantified figures above (staff counts, lead costs,
pipeline counts, pricing, proxy count, app command count) match the report
text. Partial independent corroboration: the report itself states that
Meta and OpenAI took corresponding action and that indicators were shared
with INPACT and government partners, but those parties' own accounts were
not independently fetched or cross-checked here. The underlying
investigative claims (e.g., recruits' true intended role, non-payment of
bonuses) rely on Anthropic's own review of account activity and cannot be
independently verified from this source alone. Verification: `partial`.

## Updates

None yet.

## Related entries

None yet.
