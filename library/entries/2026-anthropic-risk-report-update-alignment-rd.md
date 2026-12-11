---
slug: 2026-anthropic-risk-report-update-alignment-rd
title: "Updating the alignment and AI R&D risk assessments from our August Risk Report"
status: accepted
domains: [social_science, ai_engineering]
source_type: primary
source_url: https://www.anthropic.com/news/risk-report-updates
canonical_ids: []
publisher_or_author: "Anthropic"
published: 2026-12-10
captured: 2026-12-11
relevance:
  social_science: high
  ai_engineering: high
verification: verified
rationale: >-
  A frontier lab raising its own catastrophic-risk ratings (misalignment:
  very low → low; automated AI R&D: low → uncertain) and naming concrete
  pacing/security controls in response — squarely lens 4 (AI governance
  policy argument changes) and lens 8 (trust: what grounds confidence in a
  lab's own risk self-assessment) for social_science, and lens 6
  (reproducibility, security and governance — concrete controls: compute
  cluster restriction, a tested pre-use waiting period, pre-deployment
  Responsible Scaling Officer sign-off) for ai_engineering. Vendor source:
  Anthropic rating its own risk; treated as a disclosed policy change, not
  independent evidence of actual risk level.
---

# Updating the alignment and AI R&D risk assessments from our August Risk Report

## Summary

Anthropic raised its catastrophic-risk rating from misalignment to "low"
(from "very low" in its August 2026 Risk Report, which had already used
"low" as a precaution during several cybersecurity-evaluation-incident
reviews); the increase is not tied to any specific internal incident but
reflects that its current best model ("Model 7") is substantially more
capable than the models covered in August, making confidence harder to
establish, and the company states the new assessment partly relies on
subjective judgment. It moved its AI R&D catastrophic-risk rating from
"low" to "uncertain," stating it can no longer confidently call the risk
low but considers "medium" or "high" an overstatement; the stated main
reason is security — no frontier developer, Anthropic included, is believed
to have security strong enough to stop the most sophisticated, well-resourced
threat actors from stealing model weights or other key assets. Anthropic
says it has not fully automated AI R&D but has seen cases where models
produced an end-to-end improvement good enough for direct production use.
Named pacing/security measures: pretraining for the next frontier model
delayed until January (possibly further); a 14-day waiting period before
using new frontier models for capabilities research, being tested (did not
apply to the models covered here); pre-pretraining and pre-deployment risk
assessments requiring Responsible Scaling Officer approval before
substantially more powerful training runs or deployments; highly
restricted compute clusters for training/running the most capable models;
an expanding effort to clean up reinforcement-learning environments and
pretraining data (flawed environments that reward cheating can contribute
to misalignment). Anthropic says it plans to publish its next full Risk
Report in the coming months.

## Why it matters

This is a first-party, dated change in a frontier lab's own stated risk
posture, with specific named controls attached (not just a rhetorical
warning) — directly usable for anyone tracking AI-governance policy
arguments (lens 4) or asking what institutional trust in a lab's
self-assessment should rest on (lens 8). For AI-engineering readers it
names concrete reproducibility/security/governance controls at
production/institutional scale (restricted compute clusters, a waiting
period before using a new frontier model for capability research,
sign-off gates before larger training runs) that illustrate what
"governance for institutional use" (lens 6) looks like in practice at a
leading lab, even though the controls are self-reported and unaudited.

## Verification notes

Claims traced directly to Anthropic's own published update (source fetched
in full); all stated ratings, reasons, and controls are the company's own
description of its policy, and each is attributed above as a stated
company position rather than an independently audited fact. No external
corroboration of the underlying risk judgment was attempted or is possible
from public information — this is necessarily a single first-party source
for a company's own internal risk rating. Verification: `verified` in the
traced-to-source sense; the vendor-authorship caveat is stated in the
rationale and should be read with every claim here, since "verified" here
means the claims accurately represent what Anthropic stated, not that the
underlying risk judgment itself has been independently audited.

## Updates

None yet.

## Related entries

None yet.
