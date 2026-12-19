---
slug: 2026-chen-kay-openai-intelligent-ui
title: "How we built Intelligent UI in ChatGPT"
status: accepted
domains: [ai_engineering]
source_type: primary
source_url: https://openai.com/index/how-we-built-intelligent-ui/
canonical_ids: []
publisher_or_author: "Andrew Chen, Ethan Kay — OpenAI"
published: 2026-12-18
captured: 2026-12-19
relevance:
  ai_engineering: medium
  social_science: n/a
verification: partial
rationale: >-
  Names a reusable three-part architecture (server-side compiler, sandboxed
  client runtime, platform-native renderers) for model-generated interactive
  UI, with one semi-quantified performance claim and a described security-
  hardening process — on-lens (2, 3) but mostly qualitative/demonstrative
  evidence from the vendor that built it, so medium rather than high.
---

# How we built Intelligent UI in ChatGPT

## Summary

OpenAI describes "Intelligent UI," a ChatGPT response format where the
model answers with a small interactive interface (built from Markdown,
JSX, and JavaScript using OpenAI's own low-level components) instead of
plain text. The system has three parts: a server-side compiler that turns
model output into a JavaScript program, a sandboxed client runtime that
runs it and preserves state while streaming, and platform-native renderers
that display it. The stated motivation: Markdown is limited to text/basic
formatting, HTML is slow to generate and feels like an embedded web page on
mobile, and prebuilt answer cards can't cover the range of user requests —
the goal is "a user interface designed just for that answer." Streaming is
supported via auto-closing tags, letting partial answers render and
interactive controls be used before the response finishes. Early load
testing showed the new stack more than doubled server CPU usage; after
Codex-assisted profiling and optimization, the incremental cost was reduced
to a "low single-digit percentage" (the post does not give the baseline or
exact post-optimization number). Security hardening used automated
red-teaming with "Daybreak-enabled" models, including attempts to send data
to a honeypot endpoint. The post gives several illustrative demos (weather
comparison, sunset-direction simulator, wristwatch measurement guide,
recipe scaler) but no user studies, latency benchmarks beyond the CPU
figure, or head-to-head comparisons against alternative approaches.

## Why it matters

Names a concrete, reusable architecture pattern (compile model output to a
sandboxed, stateful client program rather than static HTML or fixed
answer-card templates) for teams building model-generated interactive UI —
a specific instance of harness/tool-interface design (lenses 2, 3) — though
the evidence for its claimed efficiency improvement is a single
before/after qualitative statement rather than a reported baseline number,
and there is no independent or comparative validation.

## Verification notes

Fetched and read in full from openai.com; the architecture description and
the CPU-overhead claim are traced directly to the fetched source text, as
is the explicit absence of user studies or comparative benchmarks.
Verification is `partial`: the one quantified claim ("low single-digit
percentage" overhead) lacks a stated baseline and is self-reported by the
vendor that built the system, with no independent corroboration.

## Updates

None yet.

## Related entries

None yet.
