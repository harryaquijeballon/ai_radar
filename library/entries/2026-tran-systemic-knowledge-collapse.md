---
slug: 2026-tran-systemic-knowledge-collapse
title: "A Statistical Framework for Systemic Knowledge Collapse in Human and AI Collectives"
status: accepted
domains: [social_science, ai_engineering]
source_type: academic
source_url: https://arxiv.org/abs/2612.51111
canonical_ids: ["arxiv:2612.51111"]
publisher_or_author: "Hung-Nghiep Tran"
published: 2026-12-31
captured: 2027-01-02
relevance:
  social_science: high
  ai_engineering: high
rationale: >-
  Lens 8 (philosophy of AI and trust -- epistemology of AI-generated
  knowledge) for social_science, and lens 6 (reproducibility, security and
  governance -- multi-agent reliability) for ai_engineering: a formal
  statistical framework showing that error *placement* and verification
  *allocation*, not just individual accuracy, determine whether false
  majorities persist in mixed human/AI collectives -- directly relevant to
  both the epistemics of AI-assisted research and the design of
  verification budgets in multi-agent systems.
verification: verified
---

# A Statistical Framework for Systemic Knowledge Collapse in Human and AI Collectives

## Summary

The paper defines "systemic knowledge collapse" as uninterrupted majority endorsement of specified false claims across a prescribed share of topics a population once had mastered, and studies how such false majorities can persist in groups of humans and AI agents after an original error's source has been corrected, because peers keep passing the error along. In a five-topic placement model (a 64n-reader population with a 29n-reader unanimous-wrong core plus five paired communities), moving the *same* individual error pattern between communities -- with each reader's own accuracy record unchanged -- raises the large-population risk of collapse on at least three topics to 57.82% under one error-placement regime versus 42.18% under another; this elevated risk holds at every fixed horizon of five or more rounds, even though every *finite* population eventually recovers to the truth with probability one (the two limits, population size and time, do not commute). The paper also derives observation-efficiency results: discriminating between the two placement regimes from reader histories needs 9 carefully chosen observation cells (versus at least 8 insufficient for any audit), rescuing a topic at the oracle's accuracy needs 10 adaptive cells (versus 13 for a fixed, non-adaptive plan), and at that 10-cell budget the best achievable test is only about 50.88% accurate. Finally, in a verification-spillover experiment, correcting one source's error rate (from 98% wrong to 40% wrong) and then recomputing how much verification effort other topics receive moves checks away from those other topics -- raising the eight-round risk of persistent false majorities on at least two other topics from 14.28% (no correction) to 65.24% (correction with recomputed quotas); by contrast, correcting the same source while keeping other topics' verification quotas frozen *lowers* that risk, to 0.74%. The direction of the effect therefore depends entirely on whether verification effort is reallocated away from other topics, not on the correction itself. (Figures checked directly against the paper's main body; the appendix was not fully read.)

## Why it matters

For social-science audiences: a formal argument that standard individual-accuracy measures can miss collective knowledge-collapse risk, and a precise mechanism (error placement, not just error rate) for why two groups with identical individual track records can face very different risks -- directly usable vocabulary for research on AI's effect on collective human cognition and epistemic institutions. This complements, rather than duplicates, this library's existing Acemoglu knowledge-collapse entry, which addresses a different mechanism (AI's effect on individual human cognition) rather than this paper's collective error-placement and verification-allocation dynamics.

For AI-engineering audiences: a concrete, double-edged warning for anyone designing verification budgets in multi-agent or human-AI systems that propagate claims between agents — correcting one known error can either sharply raise or sharply lower collapse risk elsewhere, depending on whether the correction pulls verification effort away from other claims or leaves it in place. This argues for allocation-aware (not just accuracy-aware or correction-aware) verification strategies.

## Verification notes

Read the arXiv abstract and the paper's full HTML text (v1 submitted 31 Dec 2026, within the discovery window; primary category cs.MA, no cross-lists listed; first ~100,000 of ~118,000 characters read, covering the main body; the final appendix section was not read). All figures above were checked directly against the body, including the correction between the abstract's rounded "42%/58%" and "14%/65%" framing and the body's exact 57.82%/42.18% and 14.28%/65.24% figures, and the previously unreported 0.74% frozen-quota contrast. The author's stated limitations are carried through: the model uses designed distributions, known communities, synchronous updates, and a fixed ground truth; answers are binary with no population-wide estimate or universal safe error rate given; no spontaneous phase transition is shown; and readers sharing one history are not independent replicates. No load-bearing claim reported above is unverified. Consistent with `verification: verified`.

## Updates

None yet.

## Related entries

- [2026-acemoglu-knowledge-collapse](2026-acemoglu-knowledge-collapse.md) -- related theme (AI and knowledge collapse) but a distinct mechanism: Acemoglu addresses AI's effect on individual human cognition, while this paper models error placement and verification allocation in collective (human+AI) belief dynamics.
