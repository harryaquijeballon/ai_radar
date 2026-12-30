---
slug: 2026-udrescu-agent-work-recorded-as-human
title: "Who Verifies the Agent? Agent Work Recorded as Human Inflates the Measured Effects of Coding-Agent Adoption"
status: accepted
domains: [social_science, ai_engineering]
source_type: academic
source_url: https://arxiv.org/abs/2612.41889
canonical_ids: ["arxiv:2612.41889"]
publisher_or_author: "Elena Udrescu, Alexandru Udrescu, Ana-Maria Suduc, Mihai Bîzoi — arXiv preprint (cs.SE, cross-listed cs.AI)"
published: 2026-12-25
captured: 2026-12-30
relevance:
  social_science: high
  ai_engineering: high
verification: partial
rationale: >-
  Cross-domain: high on causal inference/empirical methods (lens 5,
  social_science) as a quantified, preregistered demonstration that
  attribution-measurement error inflates estimated effects of coding-agent
  adoption in staggered diff-in-diff designs; high on AI-assisted software
  development (lens 7, ai_engineering) for the same reason, plus a named,
  open-source correction tool (FOUR-EYES) builders and researchers can
  apply directly.
---

# Who Verifies the Agent? Agent Work Recorded as Human Inflates the Measured Effects of Coding-Agent Adoption

## Summary

Studies of what coding agents change on GitHub need to separate human
work from agent work, but excluding bot accounts is not enough: tools
like Claude Code, Codex, and Cursor open pull requests under the account
of the person running them. The authors measured this distortion across
more than 1,600 projects followed through agent adoption using a
preregistered staggered difference-in-differences design, then confirmed
it in a separately preregistered stage of 1,106 new projects (unverified
beyond the fetched abstract, not independently corroborated).

With only bot accounts excluded, adoption appears to raise the share of
pull requests merged without a second reviewer by 3.1 percentage points;
removing agent pull requests identified in a public dataset reduces this
to 1.8 points (95% CI [0.4, 3.1]), and the preregistered confirmation in
new projects finds 1.5 points — 57% of the apparent rise was attribution
error. The same error distorts agent-vs-human comparisons (an apparent 5.4
point single-person-merge gap vs. a true 8.7 points) and is undetectable
by pre-trend tests because it begins exactly at adoption. The authors
discovered the problem via an identifier mismatch in their own
preregistered scripts, and propose FOUR-EYES, a decomposition and
verification toolkit splitting changes in a project's unverified-merge
share into "how the same authors' work is reviewed" vs. "whose work gets
merged" — in an exploratory analysis, 2.1 of a 2.2-point rise traced to
the latter.

## Why it matters

A direct, quantified warning for any empirical study — in either domain —
that estimates AI/coding-agent effects from platform activity logs
(GitHub, PRs, commits): identity attribution itself is a confound that
standard bot-filtering does not catch, and the bias is largest exactly
where adoption is being measured, invisible to pre-trend checks (lens 5).
For AI-engineering researchers and teams measuring their own coding-agent
adoption internally, FOUR-EYES is a directly applicable, open-source
correction method (lens 7).

## Verification notes

Read via the fetched arXiv abstract page (WebFetch), not the full paper.
The design, sample sizes, and all quantitative figures (3.1/1.8/1.5
points, the 5.4-vs-8.7 gap, the 2.1/2.2-point decomposition) are traced to
the fetched abstract/summary text. Verification is `partial`: no
independent corroboration was attempted and the full paper (FOUR-EYES
implementation details, robustness checks) was not read.

## Updates

None yet.

## Related entries

- [2026-li-engineering-signals-vllm-sglang-prs](2026-li-engineering-signals-vllm-sglang-prs.md) — related pull-request-level measurement of human-AI collaboration this attribution-error finding bears on.
