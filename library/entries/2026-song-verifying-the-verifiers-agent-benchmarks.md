---
slug: 2026-song-verifying-the-verifiers-agent-benchmarks
title: "Verifying the Verifiers: A Calibrated Audit of 15 Agent Benchmarks"
status: accepted
domains: [ai_engineering]
source_type: academic
source_url: https://arxiv.org/abs/2612.50941
canonical_ids: ["arxiv:2612.50941"]
publisher_or_author: "Dingjie Song, Yaoyao Qian, Lichao Sun, Tianyu Shi, Eric Yang"
published: 2026-12-31
captured: 2027-01-02
relevance:
  social_science: n/a
  ai_engineering: high
verification: verified
rationale: >-
  Lens 4 (evaluation, validation and deterministic guardrails): a
  calibrated audit method (a two-model flag-then-confirm pipeline) applied
  across 15 agent benchmarks cited in frontier-lab model releases, with
  quantified leaderboard-score impact — directly usable by anyone choosing
  or trusting an agent benchmark for model selection.
---

# Verifying the Verifiers: A Calibrated Audit of 15 Agent Benchmarks

## Summary

The paper argues that an agent benchmark score is only as reliable as the verifier that decides whether each task was solved, and that prior audits of benchmark grading used inconsistent methods. The authors introduce an audit pipeline (GPT-6.2 Sol in Codex auditing against a six-pass protocol; Opus 5.5 in Claude Code as an independent judge) that reviews a task's statement, verifier, reference solution, and agent runs to flag grading flaws, each finding citing a file/line and a direction (false pass or false fail). Calibrated against 1,778 known-flaw labels, the pipeline recalls 70% (95% CI 66-74) of known flaws versus 51% for the same model given only a one-sentence prompt, at roughly $0.51/task. Auditing 1,417 tasks across 15 benchmarks cited in releases from nine AI labs, the share of tasks with an upheld *serious* flaw ranges from 17% (SWE-sweep) to 96% (FrontierSWE) depending on the benchmark -- e.g., 93% for DeepSWE and OSWorld, 66% for the telecom-agent benchmark tau2-bench. Flipping judged-misgraded outcomes shifts average leaderboard scores by -5.0 (tau2 telecom) to +9.7 points (OSWorld) across eight leaderboards, though this flip-based estimate assumes every upheld issue is correct. A separate check -- re-grading the same runs with a corrected verifier -- found much smaller mean shifts (+/-0.3-0.8 points) but individual configurations moving by up to 2.9 points. Removing flagged tasks reorders models no more than removing random tasks on seven of eight leaderboards (one banking benchmark is the exception when only serious-flaw tasks are removed); the authors' own power simulations show this robustness check has low power to detect real bias unless it is large (8.8-16 points on most boards, no power at all on three boards). (Figures checked directly against the full paper; see caveats below.)

## Why it matters

A concrete calibration method for anyone relying on agent benchmark leaderboards to pick or compare models: it gives both a reusable audit technique and a quantified warning that benchmark-grading flaws can shift leaderboard scores by up to roughly 10 points under one estimation method -- evidence for treating single-benchmark leaderboard rankings with caution, for auditing graders before trusting them, and for not relying on the "removing flagged tasks doesn't reorder models" check as proof of robustness, since the paper's own simulations show it often lacks the power to detect real bias.

## Verification notes

Read the arXiv abstract and the paper's full HTML text (v1 submitted 31 Dec 2026, within the discovery window; primary category cs.AI, cross-listed cs.SE). All figures above were checked directly against the body, including the per-benchmark serious-flaw table and the leaderboard re-grading results. The authors' own stated limitations are carried through: precision/specificity is unmeasured (unlabeled tasks are not known to be clean), the severity rules were finalized after seeing the rate spread (a post-hoc choice), configuration tuning used the test split, two benchmarks were excluded after seeing results (too few tasks audited), and the authors explicitly do not claim any model was over- or under-rated or that any lab exploited these flaws. No load-bearing claim reported above is unverified. Consistent with `verification: verified`.

## Updates

None yet.

## Related entries

None yet.
