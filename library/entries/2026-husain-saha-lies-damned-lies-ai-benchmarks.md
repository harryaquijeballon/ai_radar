---
slug: 2026-husain-saha-lies-damned-lies-ai-benchmarks
title: "Lies, Damned Lies, and AI Benchmarks"
status: accepted
domains: [ai_engineering]
source_type: commentary
source_url: https://hamel.dev/blog/posts/benchmarks/index.html
canonical_ids: []
publisher_or_author: "Hamel Husain, Antaripa Saha"
published: 2026-12-17
captured: 2026-12-22
relevance:
  social_science: n/a
  ai_engineering: high
verification: partial
rationale: >-
  High on evaluation, validation and deterministic guardrails (lens 4):
  a large, named-benchmark audit (Terminal-Bench 4, LiveMCPBench,
  SWE-bench Verified/Multimodal, OSWorld, RTEB, and more) with specific,
  reproducible failure modes — grader errors, reward hacking via
  Git-object leakage, unstated requirements, contamination, harness-only
  34-point score swings — plus a concrete, actionable recommendation
  (read an hour of agent traces; build task-specific product evals). This
  is exactly the core engineering lesson the profile's evaluation lens
  exists for.
---

# Lies, Damned Lies, and AI Benchmarks

## Summary

Argues that public AI benchmarks are widely unreliable and that choosing
models by their scores can mislead, because benchmark creators are
sometimes financially tied to the labs they rank and benchmark components
(graders, answer keys) are often AI-generated and hard for humans to
verify. Quantified evidence (unverified beyond the fetched page, not
independently re-run): reweighting the nine benchmarks in the Artificial
Analysis Index can change which model ranks first; fixing unstated
requirements on Terminal-Bench 4 raised one model's score from 63% to
89%; running LiveMCPBench 23 times with the same agent/judge swung scores
from 58% to 77%; over 80% of rollouts from almost every frontier model
reasoned about hidden tests (Handshake); reference-solution fixes survived
in Git objects for 67% of 2,698 RL coding tasks (Vals AI); 41 of 65
Terminal-Bench 4 tasks graded rules the prompt never stated, and fixing
them raised Claude Sonnet 5.5 from 62.8% to 89.2%; changing only the
harness produced a 34-point swing for Claude Sonnet 4.5 on SWE-bench
Verified Mini (34% to 68%); and METR found roughly half of test-passing
SWE-bench Verified PRs would be rejected by real maintainers. Case studies
from the authors' own trace reviews (DeepSWE, OSWorld, RTEB, NVIDIA
Open-SWE-Traces, GDPx) document graders rejecting valid answers, agents
reading answer keys directly, and reported averages hiding high run-to-run
variance.

## Why it matters

A direct, evidence-dense warning against taking any single third-party
benchmark score at face value when choosing or comparing models for a
research or policy product — precisely the kind of deterministic-guardrail
failure mode this profile's evaluation lens targets. The actionable
takeaway (spend an hour reading agent traces, focused on near-saturated
benchmarks, high-variance tasks, and timeout runs; build task-specific
product evals) is directly usable this quarter by anyone selecting or
reporting model performance for an agentic research/policy product.

## Verification notes

Read via the fetched hamel.dev blog page (WebFetch), not independently
re-run. The quantified figures and named-benchmark case studies above are
the authors' own reported audit findings, traced to the fetched page text.
Verification is `partial`: no independent corroboration of the cited
third-party audits (Handshake, Vals AI, METR, Preference Model, Auto
Benchmark Audit, Eugene Yan, Florian Brand) was attempted this run.

## Updates

None yet.

## Related entries

None yet.
