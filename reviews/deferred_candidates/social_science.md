# Deferred candidates — social_science

> Review queue written by the unattended radar (engine `Unattended mode`;
> record format: `engine/templates/deferred-candidate.md`). Append-only audit
> trail: automation adds `pending` records and bumps `last_encountered`; only
> the user resolves, and resolved records stay here permanently. Machine-checked
> by `scripts/validators/check_queue_records.py`.

<!-- Example record — commented out; real records append below this comment.
### https://example.org/some-page
- title: Example public title
- domain: social_science
- first_encountered: 2026-07-23
- last_encountered: 2026-07-23
- source_type: commentary
- reason_class: verification_insufficient
- reason: underlying public artifact not yet located
- surfaced_by: watchlist:example
- action_needed: locate public artifact
- status: pending
-->

### https://www.nber.org/papers/w35451
- title: AI Premium
- domain: social_science
- first_encountered: 2026-07-23
- last_encountered: 2026-07-23
- source_type: academic
- reason_class: access_or_license_unclear
- reason: nber.org is on the egress allowlist but WebFetch could not retrieve the page this run (tool-permission error, not a site response); only a search-engine paraphrase was available, insufficient to trace claims to source text.
- surfaced_by: watchlist:nber-working-papers
- action_needed: retry direct fetch of the working paper in a future run, or have a human confirm the abstract/content directly.
- status: duplicate
- resolution_date: 2026-07-31
- resolution: Resolved itself — the 2026-07-29 unattended run fetched nber.org successfully and archived this paper as an accepted, verified entry. No action required.
- linked_ref: library/entries/2026-borri-tsyvinski-liu-ai-premium.md

### https://blog.cosmos-institute.org/p/can-ai-make-scientific-breakthroughs
- title: Can AI Make Scientific Breakthroughs?
- domain: social_science
- first_encountered: 2026-07-23
- last_encountered: 2026-07-23
- source_type: commentary
- reason_class: access_or_license_unclear
- reason: cosmos-institute.org is on the egress allowlist but WebFetch could not retrieve the page this run (tool-permission error, not a site response); only a search-engine paraphrase was available, insufficient to trace claims to source text.
- surfaced_by: watchlist:cosmos-institute
- action_needed: retry direct fetch in a future run, or have a human confirm the essay's argument directly.
- status: archived
- resolution_date: 2026-07-31
- resolution: Fetched successfully in an interactive session and read in full; user approved archiving. Original failure looks environmental, not a site restriction.
- linked_ref: library/entries/2026-georgescu-narayanamurti-tacit-knowledge-discovery.md

### https://www.sciencedirect.com/science/article/abs/pii/S0308596126000467
- title: Digital infrastructure and industrial integration: An assessment of the coupling coordination effect between digital and real economy in China
- domain: social_science
- first_encountered: 2026-07-23
- last_encountered: 2026-07-23
- source_type: academic
- reason_class: access_or_license_unclear
- reason: sciencedirect.com is on the egress allowlist but WebFetch returned HTTP 403 this run; only a search-engine paraphrase was available, insufficient to trace claims to source text (abstract-only access is typical for this publisher).
- surfaced_by: watchlist:telecommunications-policy
- action_needed: confirm accessible abstract/full text and re-review; check licence/paywall status.
- status: dismissed
- resolution_date: 2026-07-31
- resolution: ScienceDirect returns 403 to public fetch interactively too; structurally unreachable. Dismissed. Journal-level coverage gap flagged in profiles/social_science/sources.md.
- linked_ref: profiles/social_science/sources.md

### https://www.sciencedirect.com/science/article/pii/S030859612600042X
- title: "The impact of platform-level privacy policies on users' privacy concerns: Evidence from Apple App Tracking Transparency via a dynamic difference-in-difference analysis"
- domain: social_science
- first_encountered: 2026-07-23
- last_encountered: 2026-07-23
- source_type: academic
- reason_class: access_or_license_unclear
- reason: sciencedirect.com is on the egress allowlist but WebFetch returned HTTP 403 this run; only a search-engine paraphrase was available, insufficient to trace claims to source text (abstract-only access is typical for this publisher).
- surfaced_by: watchlist:telecommunications-policy
- action_needed: confirm accessible abstract/full text and re-review; check licence/paywall status.
- status: dismissed
- resolution_date: 2026-07-31
- resolution: ScienceDirect returns 403 to public fetch interactively too; structurally unreachable. Dismissed. Journal-level coverage gap flagged in profiles/social_science/sources.md.
- linked_ref: profiles/social_science/sources.md

### https://www.aei.org/economics/ai-capability-races-ahead-of-the-business-payoff/
- title: AI Capability Races Ahead of the Business Payoff
- domain: social_science
- first_encountered: 2026-07-28
- last_encountered: 2026-07-28
- source_type: commentary
- reason_class: access_or_license_unclear
- reason: aei.org is not on profiles/egress_allowlist.md; only a search-engine snippet was available (dated 2026-07-27, on the AI capability-vs-economic-payoff gap), insufficient to trace claims to source text and not fetchable this run.
- surfaced_by: open search (economic growth/productivity lens)
- action_needed: approve aei.org for the allowlist or have a human read and judge directly; otherwise dismiss.
- status: archived
- resolution_date: 2026-07-31
- resolution: Fetched and read interactively; user approved archiving AND approved aei.org for the egress allowlist, so this class is reachable by future unattended runs.
- linked_ref: library/entries/2026-pethokoukis-ai-capability-business-payoff.md

### https://www.oecd.org/en/publications/oecd-artificial-intelligence-papers_dee339a8-en.html
- title: Recent policy developments on AI in the labour market
- domain: social_science
- first_encountered: 2026-07-27
- last_encountered: 2026-07-27
- source_type: primary
- reason_class: access_or_license_unclear
- reason: oecd.org allowlisted but WebFetch gave a tool-permission error on every attempt; a 24 Jul 2026 policy paper was search-indicated but not fetched, so claims can't be traced to source text. Link is the series page, not item-specific.
- surfaced_by: watchlist:oecd-ai-papers
- action_needed: locate the item-specific URL and confirm content directly; interactive retry 2026-07-31 also returned HTTP 403, so a further unattended retry is unlikely to help.
- status: archived
- resolution_date: 2026-07-31
- resolution: User supplied the item-specific PDF URL; publisher pages still 403. PDF text extracted and read directly. Archived at medium relevance — a comparative policy inventory, not report-eligible.
- linked_ref: library/entries/2026-oecd-ai-labour-market-policy-review.md

### https://www.oecd.org/en/publications/the-adoption-of-artificial-intelligence-in-firms_f9ef33c3-en.html
- title: The Adoption of Artificial Intelligence in Firms
- domain: social_science
- first_encountered: 2026-08-03
- last_encountered: 2026-08-08
- source_type: primary
- reason_class: verification_insufficient
- reason: oecd.org gave a tool-permission error on every fetch attempt; search snippet claimed a 31 Aug 2026 pub date (future, unverifiable) — cannot confirm the artifact is actually public yet.; re-encountered 2026-08-04, same result
- surfaced_by: watchlist:oecd-ai-papers
- action_needed: fetch the page directly to confirm the real publication date; if not yet published, dismiss as not-yet-public.; 08-06: still blocked; WebSearch again suggests a 2025, not 2026, publication.; 08-08: same block; 2025-05-02 pub date found.
- status: archived
- resolution_date: 2026-08-12
- resolution: User supplied the item PDF (publisher HTML still 403s). Confirmed May 2025 OECD/BCG/INSEAD publication, CC BY 4.0; the 2026 snippet date was wrong. Archived at high by user exception for pre-radar publications of anchor value.
- linked_ref: library/entries/2025-oecd-bcg-insead-ai-adoption-firms.md

### https://arxiv.org/abs/2608.01540
- title: Do people rely on ChatGPT more than their peers to detect deepfake news?
- domain: social_science
- first_encountered: 2026-08-06
- last_encountered: 2026-08-09
- source_type: academic
- reason_class: possible_duplicate_requires_review
- reason: arXiv cross-list dated 2026-08-05; also appears in a 2026 Journal of Economic Interaction and Coordination issue — true first-publication date unconfirmed, possibly a late cross-post.
- surfaced_by: open search (political science / misinformation lens)
- action_needed: confirm the journal publication date; if it predates this window, log as a rejection (already-public cross-post per 2026-08-06 rejections.md entries); if new, review for archiving.; 08-08: found DOI 10.1007/s11403-026-00490-6.
- status: dismissed
- resolution_date: 2026-08-12
- resolution: Public since at least Dec 2024 as ISER DP 1233r (Osaka); arXiv Aug 2026 posting is a late cross-post, not a new development. User dismissed; rejection logged 2026-08-12 so future runs skip it.
- linked_ref: library/rejections.md

### https://thedocs.worldbank.org/en/doc/eb0c4ff411fe0b8cca09c4587ba27eb7-0050062026/original/AI-Adoption-Among-Frontier-Firms.pdf
- title: WDR 2026 | Decoding AI for Development | Background Paper 1: AI Adoption Among Frontier Firms
- domain: social_science
- first_encountered: 2026-08-17
- last_encountered: 2026-08-17
- source_type: primary
- reason_class: information_boundary_unclear
- reason: thedocs.worldbank.org is allowlisted and the PDF opens, but its own cover page is marked "Official Use Only" despite the public URL; unclear whether this is boilerplate or a genuine restricted-distribution document.
- surfaced_by: open search (economic development / lens 2, World Bank AI adoption)
- action_needed: a human should confirm whether "Official Use Only" WDR background papers on public thedocs.worldbank.org URLs are safe to cite, or whether this one was published prematurely/in error.
- status: pending

### https://www.nber.org/papers/w35621
- title: Making AI Tutoring Productive: Evidence from a Mastery-Based Math Practice Experiment
- domain: social_science
- first_encountered: 2026-08-21
- last_encountered: 2026-12-07
- source_type: academic
- reason_class: verification_insufficient
- reason: nber.org fetched OK but shows only "August 2026" (no day-level date); cannot confirm if after 2026-08-20. RCT evidence on AI math tutoring — would score high on lens 1/6 if in-window.
- surfaced_by: watchlist:nber-working-papers
- action_needed: confirm exact NBER issue date via dated listing/metadata; archive if in-window.; 09-06: still month-level only, unresolved.; 09-07: same.; 09-20: same.; 09-28: same.; 10-20: same.; 10-28: same.; 10-29: same.; 10-31: same.; 11-01: same.
- status: pending

### https://www.nber.org/papers/w35588
- title: AI Agents and Prompt Engineering in Econometric Coding
- domain: social_science, ai_engineering
- first_encountered: 2026-08-22
- last_encountered: 2026-12-07
- source_type: academic
- reason_class: verification_insufficient
- reason: nber.org fetched OK but shows only "August 2026" (no day-level date); cannot confirm if after 2026-08-20. Cross-domain: agent-autonomy levels raise econometric-coding task completion 74%→96% at ~$0.08/op (Galiani et al.).
- surfaced_by: open search (economic-research-methods / AI-agents-for-research lens)
- action_needed: confirm exact NBER issue date via dated listing/metadata; archive cross-domain if in-window.; 09-06: still month-level only, unresolved.; 09-07: same.; 09-20: same.; 09-28: same.; 10-20: same.; 10-28: rev0 dated 4 Aug 2026 found.
- status: pending

### https://cepr.org/voxeu/columns/task-based-returns-generative-ai-evidence-central-bank
- title: "Task-based returns to generative AI: Evidence from a central bank"
- domain: social_science
- first_encountered: 2026-07-31
- last_encountered: 2026-07-31
- source_type: academic
- reason_class: access_or_license_unclear
- reason: cepr.org allowlisted but WebFetch returned HTTP 403 repeatedly, as in prior runs; SSRN mirror subdomain also not allowlisted. Search-engine paraphrase only (Marsal & Perkowski, NBS, 31 Jul 2026); can't verify against source text.
- surfaced_by: watchlist:voxeu-cepr
- action_needed: retry direct fetch of the cepr.org column in a future run, or have a human read and confirm the column/underlying paper directly; consider proposing papers.ssrn.com's exact subdomain for the allowlist if SSRN mirrors recur as a blocker.
- status: archived
- resolution_date: 2026-07-31
- resolution: cepr.org still 403 interactively; underlying NBS working paper retrieved via RePEc and archived in its place. User approved papers.ssrn.com and ideas.repec.org for the allowlist.
- linked_ref: library/entries/2026-marsal-perkowski-task-based-genai-central-bank.md

### https://cepr.org/voxeu/columns/ai-investment-gdp-growth-ecosystem-view
- title: From AI investment to GDP growth: An ecosystem view
- domain: social_science
- first_encountered: 2026-08-25
- last_encountered: 2026-11-16
- source_type: academic
- reason_class: access_or_license_unclear
- reason: cepr.org allowlisted but WebFetch returned HTTP 403, consistent with prior runs; only a search-engine title/author snippet available, exact date unconfirmed, insufficient to trace claims to source text.
- surfaced_by: open search (economic growth / lens 1)
- action_needed: retry direct fetch in a future run, or have a human read and confirm the column and its date directly; consider an SSRN/RePEc mirror if one exists, per the precedent for the Marsal & Perkowski column.; 09-28: same result.; 11-08: same.
- status: pending

### https://cepr.org/voxeu/columns/workers-age-and-ai-adoption
- title: Workers' age and AI adoption
- domain: social_science
- first_encountered: 2026-09-16
- last_encountered: 2026-11-16
- source_type: academic
- reason_class: access_or_license_unclear
- reason: cepr.org allowlisted but WebFetch returned HTTP 403 on the column; listing page confirmed date (16 Sep 2026). Only a search-engine paraphrase available (Cette, Nicoletti, Vernerey — AI adoption by age); insufficient to trace claims.
- surfaced_by: watchlist:voxeu-cepr
- action_needed: retry the fetch, or have a human confirm the column; underlying paper may be HAL working paper hal-05560286, "Artificial Intelligence: what drives adoption in EU countries?" (not allowlisted) — consider an allowlisted mirror.; 11-08: same.
- status: pending

### https://gsmaintelligence.com/research/telcos-and-the-ai-token-economy-china-sets-the-pace
- title: AI and the token economy: telco role, telco value
- domain: social_science
- first_encountered: 2026-09-18
- last_encountered: 2026-11-16
- source_type: primary
- reason_class: verification_insufficient
- reason: gsmaintelligence.com index lists this title under "September 2026" (no day-level date); the only dated match found ("Telcos and the AI token economy: China sets the pace") shows June 2026, unclear if same or a newer item.
- surfaced_by: watchlist:gsma-intelligence
- action_needed: confirm whether a distinct September-2026 item exists (title differs from the June piece) and its exact date; archive at lens 3 if in-window and new.; 09-20: same listing, still no day-level date.; 09-21: same.; 09-22: same.; 09-28: same.
- status: pending

### https://cepr.org/voxeu/columns/embracing-ai-europe-new-evidence-harmonised-central-bank-business-surveys
- title: Embracing AI in Europe: New evidence from harmonised central bank business surveys
- domain: social_science
- first_encountered: 2026-08-25
- last_encountered: 2026-11-16
- source_type: academic
- reason_class: access_or_license_unclear
- reason: cepr.org allowlisted but WebFetch returned HTTP 403, consistent with prior runs; only a search-engine title/author snippet available, exact date unconfirmed, insufficient to trace claims to source text.
- surfaced_by: open search (economic growth / lens 1, competition and regulation / lens 4)
- action_needed: retry direct fetch in a future run, or have a human read and confirm the column and its date directly; consider an SSRN/RePEc mirror if one exists, per the precedent for the Marsal & Perkowski column.; 11-09: same.; 11-13: same.
- status: pending

### https://doi.org/10.1098/rsos.252226
- title: Towards scalable AI-assisted pre-bunking of election misinformation: evidence from a pre-registered US panel experiment
- domain: social_science
- first_encountered: 2026-08-23
- last_encountered: 2026-12-09
- source_type: academic
- reason_class: access_or_license_unclear
- reason: doi.org resolves to royalsocietypublishing.org, not on the egress allowlist, so the article page could not be fetched; only search-result metadata available. Pre-registered experiment on LLM pre-bunking of election misinformation.
- surfaced_by: open search (political science / misinformation lens)
- action_needed: approve royalsocietypublishing.org for the allowlist, or have a human read and confirm the method/results and exact publication date directly; otherwise dismiss.; 09-07: re-encountered via open search, same result.; 09-20: same.
- status: pending

### https://cepr.org/voxeu/columns/measuring-what-work-generative-ai-does-survey-evidence-versus-chat-logs
- title: Measuring what work generative AI does: Survey evidence versus chat logs
- domain: social_science
- first_encountered: 2026-09-25
- last_encountered: 2026-11-16
- source_type: academic
- reason_class: access_or_license_unclear
- reason: cepr.org allowlisted but the column 403'd; listing page confirmed date (25 Sep 2026, Bick/Blandin/Deming/Schumacher). NBER WP w35677 is month-only dated and lacks the column's survey-vs-chat-log comparison.
- surfaced_by: watchlist:voxeu-cepr
- action_needed: retry the column fetch, or have a human confirm the column text directly; NBER w35677 abstract alone is insufficient to write a verified entry for the column's specific comparison.; 11-08: same.; 11-09: same.; 11-13: same.; 11-14: same.
- status: pending

### https://www.gsmaintelligence.com/research
- title: Telco AI: State of the Market, Q3 2026
- domain: social_science
- first_encountered: 2026-10-20
- last_encountered: 2026-11-27
- source_type: primary
- reason_class: verification_insufficient
- reason: Research-index page lists this title under "Oct 2026" only (no day-level date, no item-specific URL shown); distinct title from the prior pending June-2026 "token economy" item, so likely a new report.
- surfaced_by: watchlist:gsma-intelligence
- action_needed: locate the item-specific URL and exact publication date; review for lens 3 archiving if confirmed new and in-window.; 10-24: WebFetch tool-permission error blocked the research index this run, no new information.; 10-25: same.; 10-28: same.
- status: pending

### https://cepr.org/voxeu/columns/artificial-intelligence-finance
- title: Artificial intelligence in finance
- domain: social_science
- first_encountered: 2026-11-06
- last_encountered: 2026-11-16
- source_type: academic
- reason_class: verification_insufficient
- reason: cepr.org allowlisted but the column 403'd; introduces the 7th Future of Banking report (AI in finance: intermediation, central banking, governance). Page date 2 Nov 2026 vs metadata ~519 days old; true date unresolved.
- surfaced_by: open search (competition/regulation lens, AI in finance)
- action_needed: confirm the true publication date directly; if genuinely new, review against lens 4; if pre-dating the radar, dismiss as not-new.; 11-08: same (403).; 11-09: same.; 11-13: same.; 11-14: same.; 11-15: same.; 11-16: same (403).; 11-27: same.
- status: pending

### https://economics.mit.edu/sites/default/files/2026-11/Speculative%20Growth%20and%20the%20AI%20Bubble.pdf
- title: Speculative Growth and the AI "Bubble"
- domain: social_science
- first_encountered: 2026-11-17
- last_encountered: 2026-12-07
- source_type: academic
- reason_class: verification_insufficient
- reason: Ricardo J. Caballero paper on MIT Economics publications page, listed "August 2026" but the PDF file path is in a 2026-11 folder; unclear if this is a November revision/re-upload or a stale link, so true visibility date unconfirmed.
- surfaced_by: watchlist:mit-economics (Acemoglu/department publications page)
- action_needed: confirm the paper's true first-public or latest-revision date directly (not via the listing page); if genuinely revised/newly visible in November, review against lens 1 (growth, AI investment).
- status: pending

### https://arxiv.org/abs/2611.21641
- title: RAW: Refusal Aversion in the Wild, A Causal Measurement Method for Deployed LLMs
- domain: social_science, ai_engineering
- first_encountered: 2026-11-18
- last_encountered: 2026-11-24
- source_type: academic
- reason_class: verification_insufficient
- reason: Cross-listed in today's econ.GN listing, but the fetched abs page reported a Sep 2026 v1 submission date inconsistent with its 2611.xxxxx arXiv ID (Nov-dated); true visibility date unresolved by WebFetch.
- surfaced_by: watchlist:arxiv-econ.GN
- action_needed: confirm the true first-public date directly on arXiv; if genuinely within the 7-day window, review the natural-experiment refusal-measurement method for lens 5 (social_science) and lens 4 (ai_engineering).; 11-20: still Sep25, OOW.
- status: pending

### https://arxiv.org/abs/2610.28639
- title: Can AI Chat Replace Traditional Search? Evidence from a RAG-based Live Events Experiment
- domain: social_science, ai_engineering
- first_encountered: 2026-10-22
- last_encountered: 2026-10-29
- source_type: academic
- reason_class: verification_insufficient
- reason: arXiv ID prefix (2610) implies Oct 2026 and it appears in today's econ.GN listing, but the abs page's own "Submitted on" line reads 20 Aug 2026 — an internal contradiction WebFetch could not resolve.; 10-23: date confirmed, not new.
- surfaced_by: watchlist:arxiv-econ.GN
- action_needed: confirm the true submission date directly (not via summarizing fetch); if genuinely in-window, review a RAG-vs-filter search-interface field experiment for lens 3/6 (social_science) and lens 8 (ai_engineering).: 10-23 confirmed stale.
- status: pending

### https://towardsdatascience.com/ai-math-proofs-arent-knowledge-until-someone-explains-them
- title: AI Math Proofs Aren't Knowledge Until Someone Explains Them
- domain: social_science, ai_engineering
- first_encountered: 2026-11-24
- last_encountered: 2026-12-03
- source_type: commentary
- reason_class: access_or_license_unclear
- reason: towardsdatascience.com is allowlisted and its RSS feed confirms this title/author/date, but the article page itself returned HTTP 403, so claims can't be traced to source text.
- surfaced_by: watchlist:towards-data-science (feed)
- action_needed: retry direct fetch in a future run, or have a human read and confirm the epistemology-of-AI-generated-proof argument directly; review against lens 8 if confirmed; otherwise dismiss.; 11-25: direct article-page fetch retried, still 403.
- status: pending

### https://www.nber.org/papers/w36035
- title: Will AI Growth Reach the Developing World?
- domain: social_science
- first_encountered: 2026-11-24
- last_encountered: 2026-11-24
- source_type: academic
- reason_class: verification_insufficient
- reason: nber.org fetched OK but shows only "November 2026" (no day-level date); cannot confirm if in-window. Growth model on AI and developing-country skill/market-access gaps; abstract gives no quantitative results, only qualitative simulations.
- surfaced_by: open search (economic development / lens 2)
- action_needed: confirm exact NBER issue date via dated listing/metadata; archive if in-window and if full text has quantified results worth citing.
- status: pending

### https://www.oecd.org/en/publications/2026/11/oecd-digital-economy-and-society-outlook-2026_457d074d.html
- title: OECD Digital Economy and Society Outlook 2026
- domain: social_science
- first_encountered: 2026-11-20
- last_encountered: 2026-11-27
- source_type: primary
- reason_class: access_or_license_unclear
- reason: oecd.org is allowlisted but this URL returned HTTP 403 this run; URL path implies a Nov 2026 publication but exact day and full AI-adoption findings are unconfirmed without a direct fetch.
- surfaced_by: open search (economic development / digital technologies lens)
- action_needed: retry direct fetch in a future run, or have a human confirm the publication date and AI-adoption findings directly; review against lenses 1/3 if confirmed in-window.; 11-21: same (403).; 11-27: same (403).
- status: pending

### https://towardsdatascience.com/chatgpt-boosted-consultants-scores-not-their-knowledge/
- title: ChatGPT Boosted Consultants' Scores, Not Their Knowledge
- domain: social_science
- first_encountered: 2026-11-27
- last_encountered: 2026-12-07
- source_type: commentary
- reason_class: access_or_license_unclear
- reason: towardsdatascience.com is allowlisted and its RSS feed confirms this title/date (26 Nov 2026), but the article page itself returned HTTP 403, so claims can't be traced to source text.
- surfaced_by: watchlist:towards-data-science (feed)
- action_needed: retry direct fetch in a future run, or have a human read and confirm the study/claim directly; review against lens 1 or 6 if confirmed; otherwise dismiss.; 11-28: same (403).; 11-30: same.; 12-02: same.
- status: pending

### https://www.federalreserve.gov/econres/feds/artificial-intelligence-and-the-us-economy-current-evidence.htm
- title: Artificial Intelligence and the US Economy: Current Evidence
- domain: social_science
- first_encountered: 2026-11-27
- last_encountered: 2026-12-29
- source_type: academic
- reason_class: access_or_license_unclear
- reason: federalreserve.gov is not on profiles/egress_allowlist.md; open-search summary describes a Nov 2026 Fed staff paper finding small aggregate AI productivity effects so far, concentrated in data-center investment
- surfaced_by: open search (economic growth/productivity lens)
- action_needed: approve federalreserve.gov for the allowlist (source proposal also logged), or have a human read and confirm the findings and exact publication date directly; otherwise dismiss.; rather than measured output gains.; 11-28: same.
- status: pending

### https://www.oecd.org/en/publications/miracle-or-myth-assessing-the-macroeconomic-productivity-gains-from-artificial-intelligence_b524a072-en.html
- title: Miracle or Myth? Assessing the Macroeconomic Productivity Gains from Artificial Intelligence
- domain: social_science
- first_encountered: 2026-11-28
- last_encountered: 2026-12-28
- source_type: primary
- reason_class: access_or_license_unclear
- reason: oecd.org is allowlisted but this URL returned HTTP 403 this run; distinct DOI (b524a072-en) from the archived G7 paper (a5319ab5-en) — likely a separate companion paper with a lower TFP estimate per search snippets.
- surfaced_by: open search (economic growth/productivity lens)
- action_needed: retry direct fetch in a future run, or have a human confirm the exact publication date and findings directly, and whether it duplicates the archived G7 paper; otherwise dismiss.; 12-05: same (403).; 12-07: same (403).; 12-28: same.
- status: pending

### https://www.oecd.org/en/publications/the-impact-of-artificial-intelligence-on-productivity-distribution-and-growth_8d900037-en.html
- title: The impact of artificial intelligence on productivity, distribution and growth
- domain: social_science
- first_encountered: 2026-11-29
- last_encountered: 2026-12-29
- source_type: primary
- reason_class: access_or_license_unclear
- reason: oecd.org is allowlisted but this URL returned HTTP 403 this run; search snippets describe AI as a general-purpose technology that could revive productivity growth; exact publication date and findings unconfirmed without a direct fetch.
- surfaced_by: open search (economic growth/productivity lens)
- action_needed: retry direct fetch in a future run, or have a human confirm date/findings directly and whether it duplicates the archived G7 or pending "Miracle or Myth" papers; otherwise dismiss.; 12-07: same (403).; 12-28: same.
- status: pending

### https://conference.nber.org/confer/2026/SI2026/ML/ludwig1.pdf
- title: NBER Summer Institute 2026 Machine Learning session paper (Ludwig & Mullainathan) on LLM measurement for causal inference
- domain: social_science
- first_encountered: 2026-11-29
- last_encountered: 2026-11-29
- source_type: academic
- reason_class: access_or_license_unclear
- reason: conference.nber.org is a subdomain not on profiles/egress_allowlist.md (only nber.org/www.nber.org/www2.nber.org listed); surfaced via open search on an LLM-measurement validation-sample method for causal estimation, lens 5.
- surfaced_by: open search (causal inference / AI research methods lens)
- action_needed: approve conference.nber.org for the allowlist, or have a human read and confirm the method and publication date directly; otherwise dismiss.
- status: pending

### https://fsi.stanford.edu/news/voters-increasingly-use-ai-political-advisor-new-study-shows-risks
- title: Voters Increasingly Use AI as a Political Advisor, New Study Shows Risks
- domain: social_science
- first_encountered: 2026-11-30
- last_encountered: 2026-12-12
- source_type: commentary
- reason_class: access_or_license_unclear
- reason: fsi.stanford.edu is not on the egress allowlist; search snippets describe a Stanford-linked study of 36,300 synthetic voter profiles querying five LLMs during Japan's Feb 2026 election, finding policy-stance-driven recommendation bias.
- surfaced_by: open search (political science / AI governance lens)
- action_needed: approve fsi.stanford.edu (or the specific page) for the allowlist, or have a human read and confirm the study's methodology, findings, and exact publication date directly; otherwise dismiss.
- status: pending

### https://www.iza.org/publications/dp/19110/from-automation-to-acceleration-transitional-regimes-in-ai-driven-growth
- title: From Automation to Acceleration: Transitional Regimes in AI-Driven Growth
- domain: social_science
- first_encountered: 2026-11-28
- last_encountered: 2026-11-28
- source_type: academic
- reason_class: access_or_license_unclear
- reason: iza.org (IZA Institute of Labor Economics) is not on the egress allowlist; search snippets describe a Nov 2026 growth model with four AI-acceleration scenarios (Naudé, Sequeira, Almeida).
- surfaced_by: open search (economic growth/productivity lens)
- action_needed: approve iza.org for the allowlist (source proposal also logged), or have a human read and confirm the model and findings directly; otherwise dismiss.
- status: pending

### https://www.idea.int/publications/catalogue/html/governing-artificial-intelligence-elections
- title: Governing Artificial Intelligence in Elections
- domain: social_science
- first_encountered: 2026-12-10
- last_encountered: 2026-12-15
- source_type: primary
- reason_class: access_or_license_unclear
- reason: idea.int (International IDEA) is not on the egress allowlist; a Dec 2026 report on AI governance frameworks for electoral management bodies, found via open search (lens 7).
- surfaced_by: open search (political science / AI governance of elections lens)
- action_needed: approve idea.int for the allowlist, or have a human read and confirm the report's findings directly; otherwise dismiss.; 12-12: re-encountered via open search, same result.; 12-14: re-encountered via open search, same result.
- status: pending

### https://www.gsmaintelligence.com/research/iot-and-enterprise-markets-five-trends-to-watch-in-2027
- title: IoT and enterprise markets: five trends to watch in 2027
- domain: social_science
- first_encountered: 2026-12-13
- last_encountered: 2026-12-14
- source_type: primary
- reason_class: verification_insufficient
- reason: GSMA Intelligence's research index lists this item under "Dec 2026" only (no day-level date), and it is marked Premium/locked, so the AI/IoT content cannot be read to trace any claim to source text.
- surfaced_by: watchlist:gsma-intelligence
- action_needed: confirm the exact publication date and obtain accessible content (subscription access or a human read); review against lens 3 if confirmed in-window.; 12-14: re-encountered via watchlist fetch, still Premium/locked, same result.
- status: pending

### https://www.oecd.org/en/publications/ai-adoption-is-widespread-but-still-shallow_ab2795bf-en.html
- title: AI adoption is widespread but still shallow - Evidence from the new Global Economic Survey on AI
- domain: social_science
- first_encountered: 2026-12-14
- last_encountered: 2026-12-28
- source_type: primary
- reason_class: access_or_license_unclear
- reason: oecd.org is allowlisted but this URL returned HTTP 403 this run; search snippets describe a 62-country OECD/Google/Ipsos survey launched 11 Dec 2026, quantifying consumer-vs-workplace AI use gaps and a 0.2-0.6pp MFP estimate.
- surfaced_by: open search (economic growth/productivity lens)
- action_needed: retry direct fetch in a future run, or have a human confirm the exact findings and publication date directly; review against lenses 1/2/3 if confirmed; note the Google-partnership vendor caveat if archived.; 12-28: same (403).
- status: pending

### https://www.bea.gov/sites/default/files/papers/BEA-WP2026-3.pdf
- title: BEA Working Paper WP2026-3 (revisiting the IT productivity paradox for AI)
- domain: social_science
- first_encountered: 2026-12-24
- last_encountered: 2026-12-29
- source_type: academic
- reason_class: access_or_license_unclear
- reason: bea.gov is not allowlisted; open search describes a US Bureau of Economic Analysis staff paper on AI use, growth, and labour markets, finding AI productivity-enhancing and input-saving; exact publication date unconfirmed.
- surfaced_by: open search (economic growth/productivity lens)
- action_needed: approve bea.gov for the allowlist, or have a human read and confirm the findings and exact publication date directly; otherwise dismiss.; 12-29: re-encountered via open search, same result.
- status: pending

### https://docs.iza.org/dp19189.pdf
- title: Research Output in the Age of AI: Early Evidence from Economics and the Social Sciences
- domain: social_science, ai_engineering
- first_encountered: 2026-12-29
- last_encountered: 2026-12-29
- source_type: academic
- reason_class: access_or_license_unclear
- reason: iza.org not on the egress allowlist; IZA DP 19189 (Bargain & Lo Bue, Dec 2026) studies generative-AI/coding-agent effects on economics research output across 12 working-paper series; full findings unread.
- surfaced_by: open search (AI applied to social-science research / lens 6)
- action_needed: approve iza.org for the allowlist (a source proposal is already pending), or have a human read and confirm the findings and exact publication date directly; otherwise dismiss.
- status: pending

### https://docs.iza.org/dp19151.pdf
- title: Rethinking Economic Foundations in an AI World
- domain: social_science
- first_encountered: 2027-01-01
- last_encountered: 2027-01-01
- source_type: academic
- reason_class: access_or_license_unclear
- reason: iza.org not on the egress allowlist; IZA DP 19151 (Dec 2026) is described by secondary coverage as arguing AI could change economic theory itself, not only economic outcomes; full findings unread, exact day-level date unconfirmed.
- surfaced_by: open search (economic growth/productivity lens)
- action_needed: approve iza.org for the allowlist (a source proposal is already pending), or have a human read and confirm the argument and exact publication date directly; otherwise dismiss.
- status: pending
