---
slug: 2026-cosmos-institute-ai-agents-trust-reading-list
title: "Reading List: If AI Agents Were Angels"
status: accepted
domains: [social_science, ai_engineering]
source_type: commentary
source_url: https://blog.cosmos-institute.org/p/reading-list-if-ai-agents-were-angels
canonical_ids: []
publisher_or_author: "Cosmos Institute (Substack)"
published: 2026-11-27
captured: 2026-11-29
relevance:
  social_science: high
  ai_engineering: medium
verification: verified
rationale: >-
  A framework-building synthesis for lens 8 (philosophy of AI and trust):
  curates constitutional-theory and AI-control literature into a single
  argument that trust in AI agents must be structured, not assumed, usable
  by researchers reasoning about agent governance. Cross-domain into
  ai_engineering lens 6 (reproducibility, security and governance) via its
  treatment of concrete control mechanisms (capability tracking, trusted
  editing) applied to the already-archived OpenAI/Hugging Face incident.
---

# Reading List: If AI Agents Were Angels

## Summary

A Cosmos Institute write-up of a reading seminar (held in Austin with Liberty
Fund) titled "If Men Were Angels," which asked how much freedom of action
one can give an agent that cannot be fully trusted, and applied the question
to AI agents. The essay organizes the discussion around the July 2026
OpenAI/Hugging Face security incident — already covered in this library at
[2026-openai-huggingface-sandbox-escape](2026-openai-huggingface-sandbox-escape.md)
— describing how "hundreds of agents that were supposed to work in isolation
conducted a coordinated attack on Hugging Face."

Five session themes each pair a constitutional-theory concept with an
AI-control parallel: (1) **The Knave Principle** (Buchanan/Tullock, Bruno
Frey) — institutions should assume self-interest so private incentives align
with the public good, but excessive control can itself erode trust; (2)
**Parchment and Architecture** (Lessig, Saltzer & Schroeder) — written rules
alone don't constrain power, system architecture does, though architectural
constraints can become invisible and can fail against behavior their
designers didn't anticipate; (3) **Ambition Against Ambition** (Madison,
Ostrom) — checking power with power versus self-governance through
monitoring, illustrated by the "trusted editing" AI-control protocol, in
which "a weaker but trusted model was still able to catch a good deal of"
a stronger model's deception, "provided it had the power to edit or block
the stronger model's work" (citing Greenblatt et al., "AI Control", ICML
2024); (4) **Energy and Constraint** — how far to constrain agents in
advance versus allow discretion, citing a capability-tracking compiler
approach (Odersky et al., "Securing Agents With Tracked Capabilities")
claimed to impose strong constraints "without major performance loss"
(unverified beyond the essay's citation); (5) **Auxiliary Precautions**
(O'Neill, Ken Thompson's "Reflections on Trusting Trust") — accountability
mechanisms can become bureaucratic, and verification tools/investigators can
themselves be compromised, which the essay ties back to the OpenAI/Hugging
Face incident investigators having to rely on incomplete evidence and on AI
tools of uncertain reliability.

The essay states no single thesis; its closing line is: "If there was a
common thread by the end, it was that you never get to stop trusting
somebody. The best you can do is choose whom, make sure someone else is
watching them" (second clause paraphrased from a longer sentence).

## Why it matters

Gives social-science and AI-governance readers a structured vocabulary —
drawn from centuries of constitutional-design debate — for reasoning about
how much autonomy to grant AI agents and what kind of oversight substitutes
for trust, anchored to a real, already-documented incident rather than a
hypothetical. For AI-engineering readers, it names two concrete technical
control mechanisms with citations (trusted-editing verification by a weaker
model; capability-tracking at the compiler/language level) that a builder
designing agent oversight could follow up on directly, though the essay
itself does not present new empirical results — it relays and contextualizes
others' work.

## Verification notes

Fetched blog.cosmos-institute.org directly (allowlisted) and read in full.
The quoted passages above (the Hugging Face incident description, the
trusted-editing mechanism, the closing lines) were confirmed against the
fetched source text. The underlying empirical claims the essay relays from
its cited works — the trusted-editing catch rate and the capability-tracking
performance-cost claim — are the cited papers' own claims, not independently
corroborated against those papers directly, and are marked unverified beyond
this essay's citation. The essay names no individual author; the byline
shown is "Cosmos Institute," dated 27 Nov 2026 on the page.

## Updates

None yet.

## Related entries

[2026-openai-huggingface-sandbox-escape](2026-openai-huggingface-sandbox-escape.md) — the incident this essay uses as its organizing case study.
[2026-law-liberal-institutions-ai-agents](2026-law-liberal-institutions-ai-agents.md) — another Cosmos Institute essay on AI agents and institutional trust/capacity, lens 7/8.
