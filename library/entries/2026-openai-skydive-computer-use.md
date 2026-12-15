---
slug: 2026-openai-skydive-computer-use
title: "Skydive: A Streaming-Perception Architecture for Computer-Use Agents"
status: accepted
domains: [ai_engineering]
source_type: primary
source_url: https://openai.com/index/meet-skydive/
canonical_ids: []
publisher_or_author: "OpenAI"
published: 2026-12-14
captured: 2026-12-15
relevance:
  social_science: n/a
  ai_engineering: medium
verification: partial
rationale: >-
  Medium on lens 1 (agent architecture): replaces the standard screenshot-
  request-act polling loop with a continuous video-feed-plus-streaming-audio
  architecture for computer-use agents, with quantified latency gains
  (17-26x faster response, ~5x faster OSWorld 2.1 task completion at similar
  accuracy) and a concrete real-time safety-check mechanism. Medium rather
  than high: a first-party vendor product announcement with self-reported
  benchmarks, not an independently replicated research result.
---

# Skydive: A Streaming-Perception Architecture for Computer-Use Agents

## Summary

OpenAI's Skydive is a computer-use interface (voice/text control of a Mac,
in the ChatGPT desktop app) built on an architectural change to the
underlying computer-use loop: instead of the earlier cycle of
request-screenshot, send-screenshot, act, Skydive streams a continuous live
video feed to the model, so it perceives the screen while actions are still
running, and voice input streams directly as audio tokens rather than being
transcribed first. The model can overlay on-screen annotations and text
responses. Real-time safety checks review outputs and actions as they
happen and can block a response or stop an action; moving the mouse
overrides the agent, cursor speed is adjustable, and the system pauses
briefly before consequential actions (sending messages, permanent
deletion). OpenAI reports response time — how quickly the model perceives
new screen information and acts on it — as 17x faster (Default tier) and
26x faster (Fastest tier) than the prior ChatGPT computer-use feature (GPT-
6.1 Terra, Fast tier). On OSWorld 2.1, accuracy was similar to the prior
feature but average task time fell from ~11 minutes to ~2 minutes (over
5x faster); median human time on the same tasks is reported as 1.6 hours.
Screen images, video, and microphone audio are not saved during use, though
flagged-safety transcripts/summaries/action records may be retained. Rollout
is to Pro users (excluding EEA/UK/Switzerland) and Business Premium users
globally, with Windows support planned.

## Why it matters

Gives agent builders a concrete, quantified case for moving computer-use
(and more broadly, any agent that must perceive and act on a changing
environment) away from a discrete poll-screenshot-act loop toward
continuous streaming perception, plus a worked example of layering
real-time, mid-action safety intervention (not just pre-action approval)
onto that architecture. The explicit human-override mechanisms (mouse
takeover, pause-before-consequential-action) are a transferable pattern for
any computer-use or embedded-agent product needing a cheap, low-latency
human-in-the-loop safety valve.

## Verification notes

OpenAI announcement page fetched directly (2026-12-15); publication date
(14 Dec 2026) confirmed. Every claim in the Summary — the architectural
description, the response-time multipliers, the OSWorld 2.1 accuracy/time
figures, the safety and override mechanisms, the privacy/retention
statement, and the rollout scope — traces directly to the fetched page
text. No independent corroboration attempted: all performance figures are
OpenAI's own self-reported benchmarks (including its characterization of
OSWorld 2.1 results), not independently replicated; recorded as `partial`
on that basis, with the vendor-source caveat that these are first-party
performance claims about OpenAI's own product.

## Updates

None yet.

## Related entries

None yet.
