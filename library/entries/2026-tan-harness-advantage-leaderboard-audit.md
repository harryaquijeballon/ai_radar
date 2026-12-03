---
slug: 2026-tan-harness-advantage-leaderboard-audit
title: "Can Coding-Agent Leaderboards Tell Whether a Harness Advantage Is Model-Specific? An Audit of Terminal-Bench and SWE-bench"
status: accepted
domains: [ai_engineering]
source_type: academic
source_url: https://arxiv.org/abs/2612.00693
canonical_ids: ["arxiv:2612.00693"]
publisher_or_author: "Yuanyuan Tan, Yingxin Jia, Youwen Zhu, Weijia Han, Shijin Wang, Jinming He"
published: 2026-12-01
captured: 2026-12-03
relevance:
  social_science: n/a
  ai_engineering: high
verification: verified
rationale: >-
  High on lens 2 (harness engineering) and lens 4 (evaluation validity): a
  concrete audit method (the "square" design-of-differences check) with a
  quantified finding that public coding-agent leaderboards cannot currently
  support claims that a harness advantage is model-specific — directly
  usable by anyone citing or designing such leaderboard comparisons.
---

# Can Coding-Agent Leaderboards Tell Whether a Harness Advantage Is Model-Specific? An Audit of Terminal-Bench and SWE-bench

## Summary

The paper audits the top-20 public leaderboard entries on Terminal-Bench 2.0
and SWE-bench Verified to test whether claimed "harness advantages" (a
coding-agent harness improving scores) can actually be attributed to the
harness rather than the underlying model. Its method: for a clean
comparison, two models must each be run under two harnesses, forming a
"square" of four comparable submissions; the authors check whether each
square's four submissions fall within 30 days of each other with matching
harness versions.

Findings as reported:
- 9 of 17 single-model Terminal-Bench 2.0 top-20 entries, and 8 of 13 on
  SWE-bench Verified, lie in a complete square.
- No entry's square has all four submissions within 30 days with matching
  harness versions — every per-task contrast the authors inspected mixes
  protocol versions.
- None of the six most recent single-model Terminal-Bench entries has a
  square, versus 9 of 11 older entries.
- Reusing submitted scores plus 5 additional model-harness runs on
  Terminal-Bench (6 under stricter vendor constraints) and 3 on SWE-bench
  Verified gives every single-model top-20 entry a square.
- The authors estimate a clean single-protocol comparison needs at least 28
  runs on Terminal-Bench and 20 on SWE-bench Verified.

Conclusion (as stated by the authors): the public leaderboard records
cannot currently certify, for any top-20 entry, whether a harness advantage
is model-specific or generalizes across models.

## Why it matters

A directly usable caution and method for anyone citing coding-agent
leaderboards as evidence that a particular harness design "works": the
paper gives both a quantified demonstration that current leaderboard
protocols don't support that inference, and a concrete recipe (the "square"
design plus a stated minimum run count) for building a comparison that
would. Relevant to this project's own practice of reading harness-design
papers for transferable lessons — a reminder to discount uncorroborated
harness-vs-model claims accordingly.

## Verification notes

Fetched and read directly at the arXiv abstract page. All figures above are
traced to the source; no independent corroboration of the specific run
counts was attempted (this is itself a methodological audit paper rather
than a load-bearing empirical claim needing third-party replication).

## Updates

None yet.

## Related entries

None yet.
