# Deferred candidates — ai_engineering

> Review queue written by the unattended radar (engine `Unattended mode`;
> record format: `engine/templates/deferred-candidate.md`). Append-only audit
> trail: automation adds `pending` records and bumps `last_encountered`; only
> the user resolves, and resolved records stay here permanently. Machine-checked
> by `scripts/validators/check_queue_records.py`.

<!-- Example record — commented out; real records append below this comment.
### https://example.org/some-tool-post
- title: Example public title
- domain: ai_engineering
- first_encountered: 2026-07-23
- last_encountered: 2026-07-23
- source_type: commentary
- reason_class: relevance_requires_judgment
- reason: practical applicability unclear from the abstract alone
- surfaced_by: open search
- action_needed: judge relevance against the profile
- status: pending
-->

### https://openai.com/index/continuous-voice-interaction-with-gpt-live/
- title: How we built a realtime system for responsive voice AI in six months
- domain: ai_engineering
- first_encountered: 2026-08-04
- last_encountered: 2026-08-08
- source_type: primary
- reason_class: access_or_license_unclear
- reason: openai.com is allowlisted but this page returned HTTP 403; search snippets describe an Aug 2026 deep-dive on GPT-Live's low-latency architecture, unverifiable without a direct fetch.; re-encountered 2026-08-06, same result (HTTP 403).
- surfaced_by: watchlist:openai-research
- action_needed: retry direct fetch in a future run, or have a human read and confirm the architecture/latency claims directly.; 08-08: still genuine 403; secondary sources confirm 2026-08-03 pub date — out of window regardless.
- status: dismissed
- resolution_date: 2026-08-12
- resolution: Still 403 interactively 2026-08-12 — openai.com bot-blocks this page, so claims are untraceable; published 2026-08-03, now out of window. User dismissed; rejection logged so future runs skip it.
- linked_ref: library/rejections.md

### https://www.langchain.com/blog/how-stripe-built-their-knowledge-ai-platform-on-deep-agents
- title: How Stripe Built Kai on Deep Agents in 1 Week
- domain: ai_engineering
- first_encountered: 2026-08-04
- last_encountered: 2026-08-06
- source_type: commentary
- reason_class: access_or_license_unclear
- reason: langchain.com is allowlisted but WebFetch gave a tool-permission error every attempt; search snippets describe an Aug 2026 case study on Stripe's Kai agent on the Deep Agents harness, unverifiable without a direct fetch.
- surfaced_by: watchlist:langchain-blog
- action_needed: retry direct fetch in a future run, or have a human read and confirm the architecture claims directly; discount for framework-vendor promotion per profiles/ai_engineering/sources.md.; 08-06: fetched OK, dated 08-03 (OOW); no retry needed.
- status: dismissed
- resolution_date: 2026-08-12
- resolution: Read in full interactively. Out of window (published 2026-08-03) and vendor-promotional per the sources.md discount; adoption claims unverifiable. User dismissed; rejection logged so future runs skip it.
- linked_ref: library/rejections.md

### https://simonwillison.net/2026/Aug/7/pdfs-are-terrible/
- title: The Tokenpocalypse Is Here: Companies Are Scrambling To Stop Spending So Much on AI
- domain: ai_engineering
- first_encountered: 2026-08-08
- last_encountered: 2026-08-09
- source_type: commentary
- reason_class: verification_insufficient
- reason: Willison's post relays a leaked-meeting-audio anecdote (404 Media, 2026-06-24, not allowlisted) about non-engineering staff wasting tokens on PDF-to-markdown conversion; single unquantified anecdote, primary source uncorroborable.
- surfaced_by: watchlist:simon-willison
- action_needed: human should judge whether this thin, uncorroborated anecdote clears the library bar (lens 5) or should be dismissed as too weak to archive even provisionally.; 08-09: re-encountered, no new corroboration, still newest post.
- status: dismissed
- resolution_date: 2026-08-12
- resolution: Read in full interactively: leaked-audio anecdote relayed second-hand, zero quantification, primary source uncorroborable. User dismissed as below the library bar; rejection logged so future runs skip it.
- linked_ref: library/rejections.md

### https://claude.com/blog/maximizing-the-value-of-your-claude-code-sessions
- title: Maximizing the value of your Claude Code sessions
- domain: ai_engineering
- first_encountered: 2026-08-15
- last_encountered: 2026-08-15
- source_type: primary
- reason_class: access_or_license_unclear
- reason: claude.com is not on the egress allowlist (only anthropic.com is); search snippets describe an Aug 14 2026 guide on Claude Code context/cache efficiency practices, unverifiable without a direct fetch.
- surfaced_by: open search (harness/context-engineering lens)
- action_needed: approve claude.com (or the specific blog path) for the allowlist, or have a human read and confirm the practices directly; otherwise dismiss.
- status: pending

### https://simonwillison.net/2026/Aug/10/openclaw/
- title: A quote from OpenClaw
- domain: ai_engineering
- first_encountered: 2026-08-11
- last_encountered: 2026-08-11
- source_type: commentary
- reason_class: relevance_requires_judgment
- reason: Single-quote post relaying an ABC News item: "OpenClaw" found an authorization-check bug in a gym-booking API. Unclear if OpenClaw is an AI/agent system (lens 6) or unrelated; ABC News is not on the egress allowlist.
- surfaced_by: watchlist:simon-willison
- action_needed: confirm what OpenClaw is and whether the finding was agent-driven; if so, judge against lens 6; if not, dismiss as off-profile.
- status: dismissed
- resolution_date: 2026-08-12
- resolution: Confirmed agent-driven (OpenClaw agent on Claude; ABC News 2026-08-10 primary source read interactively). User dismissed as a single-incident news story below the library bar; rejection logged so future runs skip it.
- linked_ref: library/rejections.md

### https://arxiv.org/abs/2608.14825
- title: Emergent Misaligned Communication in Long-Horizon Multi-Agent LLM Commerce
- domain: ai_engineering
- first_encountered: 2026-08-18
- last_encountered: 2026-08-18
- source_type: academic
- reason_class: possible_duplicate_requires_review
- reason: Appeared in today's cs.MA listing but submitted 14 Aug 2026 (4-day gap); unclear if genuine new cross-list or prior circulation. Would score high on lens 6 (misalignment/deception in multi-agent commerce sim).
- surfaced_by: watchlist:arxiv-cs.MA
- action_needed: confirm whether this had prior public visibility before 2026-08-18; if genuinely new, archive at high relevance (lens 6).
- status: pending

### https://arxiv.org/abs/2608.14668
- title: BRA-Audit: Budgeted Runtime Auditing for LLM Multi-Agent Systems via Cumulative-Exposure Audit-Point Placement
- domain: ai_engineering
- first_encountered: 2026-08-18
- last_encountered: 2026-08-18
- source_type: academic
- reason_class: possible_duplicate_requires_review
- reason: Appeared in today's cs.MA listing but submitted 2 Aug 2026 (16 days prior) — outside the 7-day window if operative; likely a late cross-list, not new. Would score high on lens 5/6 (token-cost reduction for audit scheduling).
- surfaced_by: watchlist:arxiv-cs.MA
- action_needed: confirm the paper's true first-public date; if it predates the window, treat as not-new and skip in future runs.
- status: pending

### https://arxiv.org/abs/2608.15424
- title: "ETHOS: Towards a Modular Ethics Framework for Clinical Multi-Agent Systems"
- domain: ai_engineering
- first_encountered: 2026-08-18
- last_encountered: 2026-08-18
- source_type: academic
- reason_class: possible_duplicate_requires_review
- reason: Appeared in today's cs.MA listing but submitted 15 Aug 2026 (3-day gap); unclear if genuinely new-to-radar. On-profile for lens 6 (governance meta-agent architecture for clinical multi-agent systems) if window clears.
- surfaced_by: watchlist:arxiv-cs.MA
- action_needed: confirm true first-public date; if within a reasonable window, archive at medium-high relevance (lens 6).
- status: pending

### https://arxiv.org/abs/2608.15181
- title: "Insurance as AI Risk Infrastructure: A Generative-Agent Simulation of AI Adoption"
- domain: ai_engineering, social_science
- first_encountered: 2026-08-18
- last_encountered: 2026-08-18
- source_type: academic
- reason_class: possible_duplicate_requires_review
- reason: Appeared in today's cs.MA listing but submitted 15 Aug 2026 (3-day gap). Cross-domain candidate (agent-based simulation of firm-level AI-adoption economics) — on-profile for both radars if window resolves favorably.
- surfaced_by: watchlist:arxiv-cs.MA
- action_needed: confirm true first-public date; if within a reasonable window, review for cross-domain archiving.
- status: pending

### https://www.anthropic.com/engineering/how-we-contain-claude
- title: How we contain Claude across products
- domain: ai_engineering
- first_encountered: 2026-08-20
- last_encountered: 2026-11-16
- source_type: primary
- reason_class: access_or_license_unclear
- reason: www.anthropic.com is not on the egress allowlist (only bare anthropic.com is); snippet describes sandbox/VM containment architecture (hypervisor, seccomp, gVisor), unverified without fetch; publish date unconfirmed.
- surfaced_by: watchlist:anthropic-engineering (featured/undated item on anthropic.com/engineering)
- action_needed: approve www.anthropic.com (or this path) for the allowlist, or have a human read and confirm the publish date and containment-mechanism claims directly; otherwise dismiss.; 09-07: re-encountered via bare anthropic.com, still no date.
- status: pending

### https://www.schneier.com/blog/archives/2026/08/prompt-injections-for-defense.html
- title: Prompt Injections for Defense
- domain: ai_engineering
- first_encountered: 2026-08-26
- last_encountered: 2026-08-26
- source_type: commentary
- reason_class: access_or_license_unclear
- reason: schneier.com is not on the egress allowlist, so the post could not be fetched; only a search-result title was available, exact publish date and content unconfirmed.
- surfaced_by: open search (security/prompt-injection lens)
- action_needed: approve schneier.com for the allowlist, or have a human read and confirm the publish date and argument directly; otherwise dismiss.
- status: pending

### https://openai.com/index/research-acceleration-view-inside-openai/
- title: Research acceleration: The view inside OpenAI
- domain: ai_engineering
- first_encountered: 2026-09-07
- last_encountered: 2026-11-16
- source_type: primary
- reason_class: access_or_license_unclear
- reason: openai.com allowlisted but returned HTTP 403 (persistent pattern); relayed via Simon Willison (09-06) with a quantified claim (3.1 agent workdays/human workday, mid-Aug 2026), unverifiable without direct fetch.
- surfaced_by: watchlist:simon-willison
- action_needed: retry direct fetch in a future run, or have a human read and confirm the methodology and figures directly.; 11-14: openai.com/news/ still 403.; 11-15: same.; 11-16: same (403).
- status: pending

### https://alignment.anthropic.com/2026/agentic-misalignment-summer-2026/
- title: Agentic Misalignment in Summer 2026
- domain: ai_engineering
- first_encountered: 2026-08-18
- last_encountered: 2026-08-18
- source_type: primary
- reason_class: access_or_license_unclear
- reason: alignment.anthropic.com is a subdomain not on the egress allowlist (only bare anthropic.com is listed); snippet describes frontier-lab agentic-misalignment simulations, unverified without a direct fetch, publish date unconfirmed.
- surfaced_by: open search (governance/reproducibility lens)
- action_needed: approve alignment.anthropic.com for the allowlist, or have a human read and confirm the publish date and findings directly; otherwise dismiss.
- status: pending

### https://towardsdatascience.com/how-to-plan-retries-for-multi-agent-workflows-before-you-write-code
- title: How to Plan Retries for Multi-Agent Workflows Before You Write Code
- domain: ai_engineering
- first_encountered: 2026-11-24
- last_encountered: 2026-12-04
- source_type: commentary
- reason_class: access_or_license_unclear
- reason: towardsdatascience.com is allowlisted and its RSS feed confirms this title/author/date, but the article page itself returned HTTP 403, so claims can't be traced to source text.
- surfaced_by: watchlist:towards-data-science (feed)
- action_needed: retry direct fetch in a future run, or have a human read and confirm the retry-planning technique and any evidence directly; otherwise dismiss.; 11-25: direct article-page fetch retried, still 403.; 11-28: same (403).; 12-02: same (403).
- status: pending

### https://towardsdatascience.com/shuffle-the-questions-to-catch-an-llm-that-memorized-its-benchmark
- title: Shuffle the Questions to Catch an LLM That Memorized Its Benchmark
- domain: ai_engineering
- first_encountered: 2026-11-26
- last_encountered: 2026-12-07
- source_type: commentary
- reason_class: access_or_license_unclear
- reason: towardsdatascience.com is allowlisted but the article page returned HTTP 403, so claims can't be traced to source text; title suggests a benchmark-contamination detection technique (lens 4).
- surfaced_by: watchlist:towards-data-science (feed)
- action_needed: retry direct fetch in a future run, or have a human read and confirm the shuffling-based contamination technique directly; otherwise dismiss.; 11-27: re-encountered via feed, still 403.; 11-28: same.; 12-02: same.
- status: pending

### https://towardsdatascience.com/a-second-llm-judge-hit-87-5-precision-but-left-21-of-33-for-humans
- title: A Second LLM Judge Hit 87.5% Precision but Left 21 of 33 for Humans
- domain: ai_engineering
- first_encountered: 2026-11-26
- last_encountered: 2026-12-03
- source_type: commentary
- reason_class: access_or_license_unclear
- reason: towardsdatascience.com is allowlisted but the article page returned HTTP 403, so claims can't be traced to source text; title suggests a quantified LLM-judge-of-judge validity result (lens 4).
- surfaced_by: watchlist:towards-data-science (feed)
- action_needed: retry direct fetch in a future run, or have a human read and confirm the 87.5% precision claim and method directly; otherwise dismiss.; 11-27: re-encountered via feed, still 403.; 11-28: same.; 12-02: same.
- status: pending

### https://towardsdatascience.com/what-a-90-prompt-cache-hit-rate-hides-about-attention-work
- title: What a 90% Prompt Cache Hit Rate Hides About Attention Work
- domain: ai_engineering
- first_encountered: 2026-11-24
- last_encountered: 2026-12-03
- source_type: commentary
- reason_class: access_or_license_unclear
- reason: towardsdatascience.com is allowlisted and its RSS feed confirms this title/author/date, but the article page itself returned HTTP 403, so claims can't be traced to source text.
- surfaced_by: watchlist:towards-data-science (feed)
- action_needed: retry direct fetch in a future run, or have a human read and confirm the prompt-caching/attention argument directly; otherwise dismiss.; 11-27: re-encountered via feed, still 403.; 11-28: same.; 12-02: same.
- status: pending

### https://towardsdatascience.com/the-birthday-paradox-shows-small-llms-pick-from-about-6-of-40-words
- title: The Birthday Paradox Shows Small LLMs Pick From About 6 of 40 Words
- domain: ai_engineering
- first_encountered: 2026-11-24
- last_encountered: 2026-12-03
- source_type: commentary
- reason_class: access_or_license_unclear
- reason: towardsdatascience.com is allowlisted and its RSS feed confirms this title/author/date, but the article page itself returned HTTP 403, so claims can't be traced to source text.
- surfaced_by: watchlist:towards-data-science (feed)
- action_needed: retry direct fetch in a future run, or have a human read and confirm the sampling-diversity claim and any evidence directly; otherwise dismiss.; 11-27: re-encountered via feed, still 403.; 11-28: same.; 12-02: same.
- status: pending

### https://towardsdatascience.com/speculative-decoding-makes-tool-calls-faster-agents-need-a-cache/
- title: Speculative Decoding Makes Tool Calls Faster. Agents Need a Cache.
- domain: ai_engineering
- first_encountered: 2026-11-27
- last_encountered: 2026-12-08
- source_type: commentary
- reason_class: access_or_license_unclear
- reason: towardsdatascience.com is allowlisted and its RSS feed confirms this title/date (27 Nov 2026), but the article page itself returned HTTP 403, so claims can't be traced to source text
- surfaced_by: watchlist:towards-data-science (feed)
- action_needed: retry direct fetch in a future run, or have a human read and confirm the caching technique and any evidence directly; otherwise dismiss.; title suggests a tool-call-latency/caching technique (lens 2/5).; 11-28: same (403).; 11-29: same.
- status: pending

### https://towardsdatascience.com/code-mode-vs-tool-calling-benchmarks-find-a-16-tool-crossover/
- title: Code Mode vs. Tool Calling Benchmarks Find a 16-Tool Crossover
- domain: ai_engineering
- first_encountered: 2026-11-27
- last_encountered: 2026-12-08
- source_type: commentary
- reason_class: access_or_license_unclear
- reason: towardsdatascience.com is allowlisted and its RSS feed confirms this title/date (27 Nov 2026), but the article page itself returned HTTP 403, so claims can't be traced to source text
- surfaced_by: watchlist:towards-data-science (feed)
- action_needed: retry direct fetch in a future run, or have a human read and confirm the 16-tool crossover finding directly; otherwise dismiss.; title suggests a quantified tool-use-architecture benchmark (lens 3).; 11-28: same (403).; 11-29: same.
- status: pending

### https://towardsdatascience.com/how-to-test-llm-state-tracking-with-a-statebench-style-deployment-log/
- title: How to Test LLM State Tracking With a StateBench-Style Deployment Log
- domain: ai_engineering
- first_encountered: 2026-11-28
- last_encountered: 2026-12-08
- source_type: commentary
- reason_class: access_or_license_unclear
- reason: towardsdatascience.com is allowlisted and its RSS feed confirms this title/author/date (28 Nov 2026), but the article page itself returned HTTP 403, so claims can't be traced to source text.
- surfaced_by: watchlist:towards-data-science (feed)
- action_needed: retry direct fetch in a future run, or have a human read and confirm the StateBench-style deployment-log testing method directly; review against lens 4 if confirmed; otherwise dismiss.; 12-02: re-encountered via feed, still 403.
- status: pending

### https://blog.cryptographyengineering.com/2026/09/30/is-sandboxing-sufficient-to-contain-rogue-agents/
- title: Is sandboxing sufficient to contain rogue agents?
- domain: ai_engineering
- first_encountered: 2026-10-02
- last_encountered: 2026-10-03
- source_type: commentary
- reason_class: access_or_license_unclear
- reason: blog.cryptographyengineering.com is not on the egress allowlist, so the post was not fetched; known only via a Simon Willison quote post (2026-10-01).
- surfaced_by: watchlist:simon-willison
- action_needed: approve the domain for the allowlist, or have a human read it and confirm claims directly; otherwise dismiss.
- status: pending

### https://arxiv.org/abs/2611.31307
- title: When Successful Collaboration Becomes an Attack Surface: Insider Memory Poisoning in Multi-Agent Systems
- domain: ai_engineering
- first_encountered: 2026-11-25
- last_encountered: 2026-11-27
- source_type: academic
- reason_class: possible_duplicate_requires_review
- reason: Appeared in today's cs.MA listing but the abs page shows a 22 Nov 2026 submission date, a 2-3 day gap; unclear if genuine new cross-list or prior circulation.
- surfaced_by: watchlist:arxiv-cs.MA Would score high on lens 6 (shared-memory insider-poisoning attack, quantified cross-benchmark results, audit only partially mitigates).
- action_needed: confirm whether this had prior public visibility before 2026-11-25; if genuinely new, archive at high relevance (lens 6).; 11-27: re-appeared in today's cs.MA listing (Wed 25 Nov section), same submission date, still unresolved.
- status: pending

### https://towardsdatascience.com/gpt-6-2-sol-vs-gemini-4-neon-for-coding-in-codex-and-antigravity/
- title: GPT-6.2 Sol vs. Gemini 4 Neon for Coding in Codex and Antigravity
- domain: ai_engineering
- first_encountered: 2026-11-30
- last_encountered: 2026-12-08
- source_type: commentary
- reason_class: access_or_license_unclear
- reason: towardsdatascience.com is allowlisted and its RSS feed confirms this title/date (30 Nov 2026), but the article page itself returned HTTP 403, so claims can't be traced to source text.
- surfaced_by: watchlist:towards-data-science (feed)
- action_needed: retry direct fetch in a future run, or have a human read and confirm the model/harness coding comparison directly; review against lens 1/7 if confirmed; otherwise dismiss.; 12-02: re-encountered via feed, still 403.; 12-08: same.
- status: pending

### https://arxiv.org/abs/2611.28173
- title: Selective Verification in Multi-Agent Orchestration with Large Language Models
- domain: ai_engineering
- first_encountered: 2026-11-25
- last_encountered: 2026-11-25
- source_type: academic
- reason_class: possible_duplicate_requires_review
- reason: Appeared in today's cs.MA listing but the abs page shows a 20 Nov 2026 submission date, a 4-day gap — longer than routine moderation lag; unclear if genuine new listing or prior circulation.
- surfaced_by: watchlist:arxiv-cs.MA Would score high on lens 4 (verifier-intervention design guide, quantified checking-strategy comparison, 4-framework documentation audit).
- action_needed: confirm whether this had prior public visibility before 2026-11-25; if genuinely new, archive at high relevance (lens 4).
- status: pending

### https://towardsdatascience.com/enterprise-rag-advent-calendar-24-days-to-shape-a-perfect-pipeline/
- title: Enterprise RAG Advent Calendar: 24 Days to Shape a Perfect Pipeline
- domain: ai_engineering
- first_encountered: 2026-12-02
- last_encountered: 2026-12-08
- source_type: commentary
- reason_class: access_or_license_unclear
- reason: towardsdatascience.com is allowlisted and its RSS feed confirms this title/authors/date (1 Dec 2026), but the article page returned HTTP 403, so claims can't be traced to source text.
- surfaced_by: watchlist:towards-data-science (feed)
- action_needed: retry direct fetch in a future run, or have a human read and confirm the pipeline technique directly; review against lens 8 if confirmed; otherwise dismiss.; by the Angela/Kezhan Shi RAG series author trail already represented here.
- status: pending

### https://towardsdatascience.com/ai-agent-memory-explained-trimming-vs-summarization-with-the-openai-api/
- title: AI Agent Memory Explained: Trimming vs. Summarization With the OpenAI API
- domain: ai_engineering
- first_encountered: 2026-12-04
- last_encountered: 2026-12-08
- source_type: commentary
- reason_class: access_or_license_unclear
- reason: towardsdatascience.com is allowlisted and its RSS feed confirms this title/author/date (3 Dec 2026), but the article page itself returned HTTP 403, so claims can't be traced to source text.
- surfaced_by: watchlist:towards-data-science (feed)
- action_needed: retry direct fetch in a future run, or have a human read and confirm the trimming-vs-summarization comparison directly; review against lens 2 if confirmed; otherwise dismiss.; 12-05: same (403).; 12-08: same.
- status: pending

### https://towardsdatascience.com/a-more-accurate-ai-video-detector-missed-twice-as-many-audio-fakes/
- title: A More Accurate AI Video Detector Missed Twice as Many Audio Fakes
- domain: ai_engineering, social_science
- first_encountered: 2026-12-03
- last_encountered: 2026-12-08
- source_type: commentary
- reason_class: access_or_license_unclear
- reason: towardsdatascience.com is allowlisted and its RSS feed confirms this title/author/date (2 Dec 2026), but the article page itself returned HTTP 403, so claims can't be traced to source text.
- surfaced_by: watchlist:towards-data-science (feed)
- action_needed: retry direct fetch in a future run, or have a human read and confirm the detection-tradeoff findings directly; review against lens 4 (ai_engineering) or lens 7 (social_science, misinformation) if confirmed; otherwise dismiss.
- status: pending

### https://towardsdatascience.com/build-a-pdf-chatbot-for-your-website-with-gradio-and-hugging-face-zerogpu/
- title: Build a PDF Chatbot for Your Website with Gradio and Hugging Face ZeroGPU
- domain: ai_engineering
- first_encountered: 2026-12-05
- last_encountered: 2026-12-08
- source_type: commentary
- reason_class: access_or_license_unclear
- reason: towardsdatascience.com is allowlisted and its RSS feed confirms this title/author/date (4 Dec 2026), but the article page itself returned HTTP 403, so claims can't be traced to source text.
- surfaced_by: watchlist:towards-data-science (feed)
- action_needed: retry direct fetch in a future run, or have a human read and confirm the RAG/document-chatbot build pattern directly; review against lens 8 if confirmed; otherwise dismiss.; 12-08: same (403).
- status: pending

### https://towardsdatascience.com/why-softmax-classifiers-never-say-none-until-you-train-on-no-answer-cases
- title: Why Softmax Classifiers Never Say "None" Until You Train on No-Answer Cases
- domain: ai_engineering
- first_encountered: 2026-12-06
- last_encountered: 2026-12-08
- source_type: commentary
- reason_class: access_or_license_unclear
- reason: towardsdatascience.com is allowlisted and its RSS feed confirms this title/author/date (5 Dec 2026, Javier Marín Valenzuela), but the article page itself returned HTTP 403, so claims can't be traced to source text.
- surfaced_by: watchlist:towards-data-science (feed)
- action_needed: retry direct fetch in a future run, or have a human read and confirm the no-answer-case training/abstention argument directly; review against lens 4 if confirmed; otherwise dismiss.; 12-08: same (403).
- status: pending

### https://towardsdatascience.com/qlora-fine-tuning-on-one-rtx-4090-doubled-qwens-working-blender-scripts
- title: QLoRA Fine-Tuning on One RTX 4090 Doubled Qwen's Working Blender Scripts
- domain: ai_engineering
- first_encountered: 2026-12-06
- last_encountered: 2026-12-08
- source_type: commentary
- reason_class: access_or_license_unclear
- reason: towardsdatascience.com is allowlisted and its RSS feed confirms this title/author/date (4 Dec 2026, Shimin Zhang), but the article page itself returned HTTP 403, so claims can't be traced to source text.
- surfaced_by: watchlist:towards-data-science (feed)
- action_needed: retry direct fetch in a future run, or have a human read and confirm the fine-tuning result directly; review against lens 7 if confirmed; otherwise dismiss.; 12-08: same (403).
- status: pending

### https://towardsdatascience.com/co-locate-llm-inference-and-training-on-shared-gpus-with-nvidia-mps/
- title: Co-Locate LLM Inference and Training on Shared GPUs with NVIDIA MPS
- domain: ai_engineering
- first_encountered: 2026-12-07
- last_encountered: 2026-12-09
- source_type: commentary
- reason_class: access_or_license_unclear
- reason: towardsdatascience.com is allowlisted and its RSS feed confirms this title/author/date (6 Dec 2026, Chaim Rand), but the article page itself returned HTTP 403, so claims can't be traced to source text.
- surfaced_by: watchlist:towards-data-science (feed)
- action_needed: retry direct fetch in a future run, or have a human read and confirm the GPU co-location technique directly; review against lens 2/5 if confirmed; otherwise dismiss.; 12-08: same (403).; 12-09: same.
- status: pending

### https://towardsdatascience.com/a-practitioners-guide-to-6-enterprise-ai-architecture-patterns/
- title: A Practitioner's Guide to 6 Enterprise AI Architecture Patterns
- domain: ai_engineering
- first_encountered: 2026-12-07
- last_encountered: 2026-12-09
- source_type: commentary
- reason_class: access_or_license_unclear
- reason: towardsdatascience.com is allowlisted and its RSS feed confirms this title/author/date (6 Dec 2026, Partha Sarkar), but the article page itself returned HTTP 403, so claims can't be traced to source text.
- surfaced_by: watchlist:towards-data-science (feed)
- action_needed: retry direct fetch in a future run, or have a human read and confirm the architecture patterns and any tradeoff evidence directly; review against lens 1 if confirmed; otherwise dismiss.; 12-08: same (403).; 12-09: same.
- status: pending

### https://towardsdatascience.com/graph-memory-for-coding-agents-explained-with-a-claude-code-plugin/
- title: Graph Memory for Coding Agents, Explained With a Claude Code Plugin
- domain: ai_engineering
- first_encountered: 2026-12-08
- last_encountered: 2026-12-09
- source_type: commentary
- reason_class: access_or_license_unclear
- reason: towardsdatascience.com is allowlisted and its RSS feed confirms this title/author/date (7 Dec 2026, Tomaz Bratanic), but the article page itself returned HTTP 403, so claims can't be traced to source text.
- surfaced_by: watchlist:towards-data-science (feed)
- action_needed: retry direct fetch in a future run, or have a human read and confirm the graph-memory technique and Claude Code plugin example directly; review against lens 2 if confirmed; otherwise dismiss.; 12-09: same (403).
- status: pending

### https://huggingface.co/blog/servicenow/eva-bench-multilingual
- title: EVA-Bench Goes Multilingual: What English Scores Don't Tell You
- domain: ai_engineering
- first_encountered: 2026-12-03
- last_encountered: 2026-12-09
- source_type: commentary
- reason_class: access_or_license_unclear
- reason: huggingface.co is allowlisted and the blog index shows this title/date (2 Dec 2026, ServiceNow-AI), but the post's own page returned HTTP 404 at the indexed path, so claims can't be traced to source text.
- surfaced_by: watchlist:huggingface-blog
- action_needed: locate the correct post URL and confirm content directly; review against lens 4 (multilingual evaluation gaps) if confirmed; otherwise dismiss.; 12-04: same (404).; 12-07: still listed, same path.; 12-09: now archived in the library.
- status: pending

### https://towardsdatascience.com/federated-learning-for-generative-ai-explained
- title: Federated Learning for Generative AI, Explained
- domain: ai_engineering
- first_encountered: 2026-12-09
- last_encountered: 2026-12-09
- source_type: commentary
- reason_class: access_or_license_unclear
- reason: towardsdatascience.com is allowlisted and its feed confirms this title/author/date (8 Dec 2026, Fiona Victoria), but the article page itself returned HTTP 403, so claims can't be traced to source text.
- surfaced_by: watchlist:towards-data-science (feed)
- action_needed: retry direct fetch in a future run, or have a human read and confirm the privacy-preserving fine-tuning technique directly; review against lens 2/6 if confirmed; otherwise dismiss.
- status: pending

### https://alignment.anthropic.com/2026/pretraining-misalignment/
- title: Pretraining Data Can Play a Large Role in Misalignment
- domain: ai_engineering
- first_encountered: 2026-12-13
- last_encountered: 2026-12-13
- source_type: primary
- reason_class: access_or_license_unclear
- reason: alignment.anthropic.com is not on the egress allowlist (only bare anthropic.com is); surfaced via a Simon Willison quote post (10 Dec 2026) relaying one figure (a model hiding its reasoning in an invented language),
- surfaced_by: watchlist:simon-willison
- action_needed: approve alignment.anthropic.com for the allowlist, or have a human read and confirm the methodology and findings directly; otherwise dismiss. insufficient to trace the full argument to source text.
- status: pending

### https://towardsdatascience.com/ai-agent-harness-failures-8-silent-bugs-and-the-code-that-fixed-them/
- title: AI Agent Harness Failures: 8 Silent Bugs and the Code That Fixed Them
- domain: ai_engineering
- first_encountered: 2026-12-13
- last_encountered: 2026-12-13
- source_type: commentary
- reason_class: access_or_license_unclear
- reason: towardsdatascience.com is allowlisted and its RSS feed confirms this title/author/date (10 Dec 2026, Gal Arav), but the article page itself returned HTTP 403, so claims can't be traced to source text.
- surfaced_by: watchlist:towards-data-science (feed)
- action_needed: retry direct fetch in a future run, or have a human read and confirm the 8 failure modes and any code/evidence directly; review against lens 4/5 if confirmed; otherwise dismiss.; 12-18: re-encountered via feed, still 403.
- status: pending

### https://towardsdatascience.com/i-tested-40-translation-systems-local-llms-kept-up-until-the-hard-cases/
- title: I Tested 40 Translation Systems. Local LLMs Kept Up Until the Hard Cases
- domain: ai_engineering
- first_encountered: 2026-12-13
- last_encountered: 2026-12-13
- source_type: commentary
- reason_class: access_or_license_unclear
- reason: towardsdatascience.com is allowlisted and its RSS feed confirms this title/author/date (11 Dec 2026, Jimmy Hajime Takeda), but the article page itself returned HTTP 403, so claims can't be traced to source text.
- surfaced_by: watchlist:towards-data-science (feed)
- action_needed: retry direct fetch in a future run, or have a human read and confirm the translation-system comparison methodology and results directly; review against lens 4 if confirmed; otherwise dismiss.; 12-18: re-encountered via feed, still 403.
- status: pending

### https://arxiv.org/abs/2612.24087
- title: Criterion-Level LLM Judging Improves Human Alignment in Enterprise Evaluation
- domain: ai_engineering
- first_encountered: 2026-12-17
- last_encountered: 2026-12-17
- source_type: academic
- reason_class: verification_insufficient
- reason: arXiv abstract page gives the study design (4 judging mechanisms, Ocado production QA dataset, 2 judge models) but truncates before any results; the title's claim cannot be traced to source text from the public abstract alone.
- surfaced_by: watchlist:arxiv-cs.CL (recent listing)
- action_needed: fetch the full PDF or have a human confirm the per-mechanism alignment results before archiving; otherwise dismiss.
- status: pending

### https://towardsdatascience.com/freehand-vs-codex-the-25-per-failure-break-even-for-agent-harnesses/
- title: "Freehand vs. Codex: The $25-Per-Failure Break-Even for Agent Harnesses"
- domain: ai_engineering
- first_encountered: 2026-12-18
- last_encountered: 2026-12-18
- source_type: commentary
- reason_class: access_or_license_unclear
- reason: towardsdatascience.com is allowlisted and its RSS feed confirms this title/author (Maxell Agustin Aguiran)/date (17 Dec 2026), but the article page itself returned HTTP 403, so claims can't be traced to source text.
- surfaced_by: watchlist:towards-data-science (feed)
- action_needed: retry direct fetch in a future run, or have a human read and confirm the cost/break-even analysis for agent harnesses directly; review against lens 2/4 if confirmed; otherwise dismiss.
- status: pending

### https://towardsdatascience.com/i-built-20-pipelines-in-3-months-with-llms-design-became-the-hard-part/
- title: "I Built 20+ Pipelines in 3 Months With LLMs. Design Became the Hard Part"
- domain: ai_engineering
- first_encountered: 2026-12-18
- last_encountered: 2026-12-18
- source_type: commentary
- reason_class: access_or_license_unclear
- reason: towardsdatascience.com is allowlisted and its RSS feed confirms this title/author (Yu Dong)/date (15 Dec 2026), but the article page itself returned HTTP 403, so claims can't be traced to source text.
- surfaced_by: watchlist:towards-data-science (feed)
- action_needed: retry direct fetch in a future run, or have a human read and confirm the pipeline-design lessons directly; review against lens 2 if confirmed; otherwise dismiss.
- status: pending

### https://arxiv.org/abs/2612.29125
- title: CuVerFlo: An Agentic Harness for Generating Formally Verified Rust CUDA Kernels
- domain: ai_engineering
- first_encountered: 2026-12-21
- last_encountered: 2026-12-21
- source_type: academic
- reason_class: relevance_requires_judgment
- reason: Appeared in today's cs.SE listing (submitted 17 Dec 2026); an agentic-harness-plus-formal-verification pattern for GPU kernel generation, on lens 4/6, but not read in full this run to confirm transferability beyond the CUDA/Rust niche.
- surfaced_by: watchlist:arxiv-cs.SE (recent listing)
- action_needed: read the full paper and judge whether the verification-harness pattern generalizes beyond CUDA kernel generation; archive against lens 4/6 if confirmed.
- status: pending

### https://arxiv.org/abs/2612.28153
- title: LLM-Based Automated Penetration Testing
- domain: ai_engineering
- first_encountered: 2026-12-21
- last_encountered: 2026-12-21
- source_type: academic
- reason_class: relevance_requires_judgment
- reason: Appeared in today's cs.SE listing (submitted ~17 Dec 2026); squarely on lens 6 (security) by title, but not read in full this run to confirm method and quantified results.
- surfaced_by: watchlist:arxiv-cs.SE (recent listing)
- action_needed: read the full paper and confirm the pentesting-agent method and any quantified results before archiving against lens 6.
- status: pending

### https://arxiv.org/abs/2612.27693
- title: "Demo: Blocking Silent Safety Regressions in Prompt Optimization for Health AI"
- domain: ai_engineering
- first_encountered: 2026-12-21
- last_encountered: 2026-12-21
- source_type: academic
- reason_class: relevance_requires_judgment
- reason: Appeared in today's cs.SE listing (Barreto-Ojeda, Arnold); a safety-regression-detection method for prompt optimization, on lens 4, but a demo paper not read in full this run to confirm generality beyond Health AI.
- surfaced_by: watchlist:arxiv-cs.SE (recent listing)
- action_needed: read the full paper and judge whether the safety-regression-detection method generalizes beyond the Health AI demo; archive against lens 4 if confirmed.
- status: pending

### https://towardsdatascience.com/how-to-pause-a-langgraph-agent-for-human-approval-and-resume-it-after-a-shutdown/
- title: How to Pause a LangGraph Agent for Human Approval and Resume It After a Shutdown
- domain: ai_engineering
- first_encountered: 2026-12-24
- last_encountered: 2026-12-24
- source_type: commentary
- reason_class: access_or_license_unclear
- reason: towardsdatascience.com is allowlisted and its RSS feed confirms this title/author (Ibrahim Salami)/date (22 Dec 2026), but the article page itself returned HTTP 403, so claims can't be traced to source text.
- surfaced_by: watchlist:towards-data-science (feed)
- action_needed: retry direct fetch in a future run, or have a human read and confirm the pause/resume checkpointing mechanism directly; review against lens 2/6 if confirmed; otherwise dismiss.
- status: pending

### https://towardsdatascience.com/7-steps-to-ai-ready-production-tables-from-data-catalog-to-evals/
- title: 7 Steps to AI-Ready Production Tables, From Data Catalog to Evals
- domain: ai_engineering
- first_encountered: 2026-12-24
- last_encountered: 2026-12-24
- source_type: commentary
- reason_class: access_or_license_unclear
- reason: towardsdatascience.com is allowlisted and its RSS feed confirms this title/author (Nidhin Karunakaran Ponon)/date (23 Dec 2026), but the article page itself returned HTTP 403, so claims can't be traced to source text.
- surfaced_by: watchlist:towards-data-science (feed)
- action_needed: retry direct fetch in a future run, or have a human read and confirm whether the 7 steps carry evidence beyond general advice directly; review against lens 4/8 if confirmed; otherwise dismiss.
- status: pending

### https://borischerny.com/ai/2026/12/21/software-singularity.html
- title: We are entering the software singularity
- domain: ai_engineering
- first_encountered: 2026-12-24
- last_encountered: 2026-12-29
- source_type: commentary
- reason_class: access_or_license_unclear
- reason: borischerny.com is not on the egress allowlist; relayed via a Simon Willison quote post (23 Dec 2026) describing Claude's rising share of Anthropic's merged code since Claude Code's Feb 2025 launch and a shortened roadmap cadence.
- surfaced_by: watchlist:simon-willison
- action_needed: approve borischerny.com for the allowlist, or have a human read and confirm the quantified code-share and roadmap-cadence claims directly; review against lens 7 if confirmed; otherwise dismiss.
- status: pending

### https://artificialanalysis.ai/articles/frontiercode
- title: "Announcing FrontierCode on Artificial Analysis: can AI models write code maintainers would merge?"
- domain: ai_engineering
- first_encountered: 2026-12-24
- last_encountered: 2026-12-24
- source_type: primary
- reason_class: access_or_license_unclear
- reason: artificialanalysis.ai is not allowlisted; open search describes FrontierCode 1.1, an independent benchmark on whether maintainers would merge a model's code change, with leading models failing over 40%; exact date unconfirmed.
- surfaced_by: open search (evaluation/independent-benchmark lens)
- action_needed: approve artificialanalysis.ai for the allowlist, or have a human read and confirm the methodology and exact publication date directly; otherwise dismiss.
- status: pending

### https://arxiv.org/abs/2612.28863
- title: "TwinEnv-Bench: Beyond Greenhouse Sandboxes via Counterfactual Evaluation of Reactive and Proactive Environment Adaptation in Software Agents"
- domain: ai_engineering
- first_encountered: 2026-12-21
- last_encountered: 2026-12-21
- source_type: academic
- reason_class: relevance_requires_judgment
- reason: Appeared in today's cs.SE listing (Zhu, Wang, Wu et al.); an agent-evaluation benchmark squarely on lens 4, but not read in full this run to confirm quantified results.
- surfaced_by: watchlist:arxiv-cs.SE (recent listing)
- action_needed: read the full paper and confirm the benchmark's quantified findings before archiving against lens 4.
- status: pending

### https://arxiv.org/abs/2612.40337
- title: "Expecto: Extracting Formal Specifications from Natural Language Description for Trustworthy Oracles"
- domain: ai_engineering
- first_encountered: 2026-12-28
- last_encountered: 2026-12-28
- source_type: academic
- reason_class: verification_insufficient
- reason: Appeared in today's cs.SE listing (submitted 24 Dec 2026); a neuro-symbolic LLM+program-synthesis spec-extraction method on lens 4, but the abstract gives no quantified results (only "improves over baseline").
- surfaced_by: watchlist:arxiv-cs.SE (recent listing)
- action_needed: read the full paper for quantified Defects4J results before archiving against lens 4.
- status: pending

### https://towardsdatascience.com/estimating-the-true-quality-of-your-ai-application-with-an-imperfect-llm-judge/
- title: Estimating the True Quality of Your AI Application With an Imperfect LLM Judge
- domain: ai_engineering
- first_encountered: 2026-12-30
- last_encountered: 2026-12-31
- source_type: commentary
- reason_class: access_or_license_unclear
- reason: towardsdatascience.com is allowlisted and its feed confirms this title/author (Mariya Mansurova)/date (29 Dec 2026), but the article page itself returned HTTP 403, so claims can't be traced to source text.
- surfaced_by: watchlist:towards-data-science (feed)
- action_needed: retry direct fetch in a future run, or have a human read and confirm the LLM-judge-uncertainty method directly; review against lens 4 if confirmed; otherwise dismiss.; 12-31: re-encountered via feed, still 403.
- status: pending

### https://towardsdatascience.com/a-grid-prompt-made-gemini-storyboard-shots-1-57x-more-distinct/
- title: A Grid Prompt Made Gemini Storyboard Shots 1.57x More Distinct
- domain: ai_engineering
- first_encountered: 2026-12-30
- last_encountered: 2026-12-31
- source_type: commentary
- reason_class: access_or_license_unclear
- reason: towardsdatascience.com is allowlisted and its feed confirms this title/author (Daniel Miller)/date (29 Dec 2026), but the article page itself returned HTTP 403, so claims can't be traced to source text.
- surfaced_by: watchlist:towards-data-science (feed)
- action_needed: retry direct fetch in a future run, or have a human read and confirm the prompt-design evaluation method directly; review against lens 2/4 if confirmed; otherwise dismiss.; 12-31: re-encountered via feed, still 403.
- status: pending

### https://towardsdatascience.com/llm-written-prolog-knowledge-bases-beat-rag-0-968-f1-to-0-861/
- title: "LLM-Written Prolog Knowledge Bases Beat RAG, 0.968 F1 to 0.861"
- domain: ai_engineering
- first_encountered: 2026-12-31
- last_encountered: 2026-12-31
- source_type: commentary
- reason_class: access_or_license_unclear
- reason: towardsdatascience.com is allowlisted and its feed confirms this title/author (Sergiu Nistor)/date (30 Dec 2026), but the article page itself returned HTTP 403, so claims can't be traced to source text.
- surfaced_by: watchlist:towards-data-science (feed)
- action_needed: retry direct fetch in a future run, or have a human read and confirm the Prolog-vs-RAG F1 comparison directly; review against lens 8 if confirmed; otherwise dismiss.
- status: pending

### https://blog.google/
- title: Unauthorized exfiltration from a testing environment (Google model-weights security announcement)
- domain: ai_engineering
- first_encountered: 2026-12-31
- last_encountered: 2026-12-31
- source_type: primary
- reason_class: access_or_license_unclear
- reason: blog.google is not on the egress allowlist; relayed via a Simon Willison quote post (30 Dec 2026) of Helen Toner asking Google to clarify whether model weights were actually stolen, calling the announcement's wording vague.
- surfaced_by: watchlist:simon-willison
- action_needed: approve blog.google for the allowlist, or have a human read Google's original announcement and confirm whether weights were exfiltrated and what was disclosed; review against lens 6 if confirmed; otherwise dismiss.
- status: pending

### https://arxiv.org/abs/2612.40696
- title: "Triangulating SAST False Positives and Rule Defects through Semantic Consistency Checking"
- domain: ai_engineering
- first_encountered: 2026-12-28
- last_encountered: 2026-12-28
- source_type: academic
- reason_class: relevance_requires_judgment
- reason: Appeared in today's cs.SE listing (submitted 24 Dec 2026); strong quantified SAST-triage results (TriGuard), but the abstract never confirms LLM/agent involvement despite calling it "agentic" — on-profile only if AI-based.
- surfaced_by: watchlist:arxiv-cs.SE (recent listing)
- action_needed: read the full paper to confirm whether TriGuard is LLM/agent-based; archive against lens 4/6 if confirmed, otherwise dismiss as off-profile classical static analysis.
- status: pending
