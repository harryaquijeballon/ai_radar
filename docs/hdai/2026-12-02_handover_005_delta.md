---
handover_id: HDAI-AIRADAR-005
date: 2026-12-02
project: ai_radar
type: delta
previous_handover: HDAI-AIRADAR-004
repo_head_at_writing: main @ 5afb305 (this handover lands in the next commit, with the weekly-cadence change to the reminder)
covers: 3f9647f .. 5afb305 (2026-11-10 to 2026-12-02; catch-up for the missed weekly deltas of 2026-11-16, -23 and -30)
visibility: public
visibility_note: >-
  Written from the public repository, the public GitHub Actions run logs of
  runs 2026-11-11 → 2026-12-02, and the diagnostics artifact of run
  46765657332. One design pattern was taken from the owner's companion radar
  project; no content of that project is reproduced. No internal, client or
  employer material was used.
topics:
  - deterministic recovery from an abort-class finding
  - the scheduler as a dependency that drifts
  - idempotent runs under two triggers
  - a reminder needs a session that reads it
  - "repair fixed" can mean "content removed"
---

# HDAI-AIRADAR-005: delta handover, 2026-11-10 → 2026-12-02

Catch-up delta: the weekly deltas due 2026-11-16, -23 and -30 were not written. Tags as in the baseline: **[implemented]**, **[intended]**, **[measured]**, **[interpretation]**.

## 0. Summary

1. [measured] 21 scheduled runs in range: 19 delivered, 2 red (11-11 below the coverage floor; 12-01 a non-append change to the rejection log). Both have write-ups and harness fixes.
2. [measured] Every sensor built in HDAI-AIRADAR-004 has now fired on real runs except the finish guard's send-back: the entry guard blocked 2 duplicate writes, the repair pass ran 4 times (all `fixed`), the queue normaliser restored 15 fields.
3. [implemented] The rejection log is now put back mechanically before validation, so one misplaced line no longer discards a day (L16).
4. [measured → implemented] GitHub started the 04:37 UTC cron 7.1 to 18.4 hours late. A cloud scheduled task now dispatches the run at 04:40 UTC, and a gate job makes the second trigger a no-op (L17).
5. [measured] No interactive session from 2026-11-13 to 2026-12-01. The reminder issue fired twice and was not acted on; the review queue grew from 22 to 47 pending (L18).
6. [interpretation] Not yet proven live: the rejection-log restore, the morning dispatch and the gate's skip.

## 1. What changed

Range `3f9647f..5afb305`: 25 commits, 19 of them daily runs (`git rev-list --count 3f9647f..5afb305`; `git log --format=%s 3f9647f..5afb305 | grep -c '^radar: daily run'`).

| Group | Commit | Change |
|---|---|---|
| Harness | `b8e5cf1` | Summary rows: entry writes checked by the guard (proof that hooks run), scan tokens, cost by model |
| Harness | `392fa3c` | U7c: `scripts/scan_finish_guard.py`, a Stop hook that sends a scan below the coverage floor back with the sources still to fetch |
| Harness | `2645a1a` | `scripts/normalize_rejection_log.py`, run before each of the three validations; summary row `rejection log restored by harness` |
| Harness | `5afb305` | `gate` job: run date fixed at job start (`RADAR_RUN_DATE`, `TZ=Europe/London`), and a scheduled or full run is skipped when both of the day's reports are already on `main` |
| Harness | next commit | Weekly reminder: due once per calendar week; the issue names the next handover number and its range |
| Engine | `2645a1a` | Run prompt rule 5 and `engine/schema.md`: a rejection row goes at the very end, and existing rows are never edited, moved or deleted |
| Config | none | Outside the repo: the cloud scheduled task "ai_radar morning dispatch" (04:40 UTC daily) |
| Content | `8d5a1d4` … `175ece0`, `6851edf` | 19 daily runs, 11-12 → 11-30 |
| Docs | `b8e5cf1`, `b096f13` | Incident record for 11-11 and the scan cost review |
| Docs | `d0402a2` | 11-12 run confirms that hooks, trailers and token rows work |
| Docs | `2645a1a`, `5afb305` | Incident record for 12-01; late-schedule-start record; `CLAUDE.md` schedule note |

## 2. New or changed lessons

Numbered after HDAI-AIRADAR-004's L12–L15.

**L16 (new; revises "abort means stop"). Recover from an abort-class finding where the recovery is mechanical and the rule stays intact.**
- *Rule:* when an abort-class finding has a deterministic correction (put protected text back, keep the run's legitimate additions), the harness makes it before validation. The validator stays unchanged and still judges the result.
- *Why:* on 12-01 one change to `library/rejections.md` (`REJECTIONS_NOT_APPEND_ONLY`, abort-class, no repair pass) discarded 10 entries, 3 entry updates and 5 report items [measured, `docs/ops/2026-12-01-rejection-log-red-run.md`]. The same rule had aborted the A/B run on 2026-10-16. The agent has no shell and cannot run the check itself.
- *How to apply:* `scripts/normalize_rejection_log.py` rebuilds the log as the base text plus the run's new rows dated the run date [implemented, `2645a1a`]. It is the same pattern as the queue normaliser (L9), and was taken from the companion radar project's restore of rewritten entries. On a public repository, diagnostics keep counts and base line numbers, never the diff (R43).
- *How to check:* summary row `rejection log restored by harness | 1 (...)` on a green run [intended; not yet seen live].

**L17 (new). The scheduler is a dependency, and it drifts. Measure it, add a second trigger, and make runs idempotent.**
- *Rule:* record when each scheduled run actually starts. When the start drifts, add an independent trigger, make a second trigger for a delivered day a no-op, and fix the run date when the job starts, not when each check runs.
- *Why:* the 04:37 UTC cron started at 11:16–12:48 UTC in early November and at 23:01 UTC on 12-01, 18.4 hours late [measured, `gh run list --workflow radar-daily.yml --event schedule --json createdAt`]. The companion project's cron drifted the same way. Every check took "today" when it ran, so a run that crossed midnight in London would have failed its own date checks. 12-01 finished 46 minutes before midnight.
- *How to apply:* the `gate` job and `RADAR_RUN_DATE` (`5afb305`) [implemented]. The cloud scheduled task dispatches through the REST API, because GitHub GraphQL is refused in cloud sessions, so `gh workflow run` fails there [measured, two probes on 12-02; dry-run 46862437251 green].
- *How to check:* the 12-03 dispatch starts within minutes of 04:40 UTC and delivers, and the late cron fire logs `Radar already delivered` and skips [intended].

**L18 (new; refines L15). A reminder works only if a session reads it, so check due work at session start.**
- *Rule:* any recurring owner-side duty (a handover, a queue triage, a Monday review) is checked at the start of every interactive session, from the repository, not from chat or memory.
- *Why:* the reminder issue opened on 11-23 and was commented on 11-30 [measured, `gh issue view 1`], but no interactive session ran from 11-13 to 12-01 [measured: no owner commits between `d0402a2` and `2645a1a`]. Three weekly deltas slipped, the Monday review of effort alarms agreed on 11-11 did not happen, and the review queue grew from 22 to 47 pending [measured, `python3 scripts/make_queue_triage.py`]. The unattended loop kept working; the owner loop did not. The companion project recorded the same gap in the same weeks.
- *How to apply:* `CLAUDE.md` now says the delta is due every Monday and is checked at the start of each session. The reminder is due once per calendar week and names the next number and range (next commit) [implemented].
- *How to check:* at each delta, the newest handover is no older than the previous Monday.

**L19 (new, [interpretation]). "Repair fixed" can mean the repair removed content. Report what it removed.**
- *Rule:* a repair outcome counts findings, not content. Also report what the repair took out.
- *Why:* on 11-27 the repair pass resolved `REPORT_ITEM_NOT_ELIGIBLE x3` and `QUEUE_TEXT_TOO_LONG x3`, outcome `fixed` [measured, run 46013922594]. Both delivered reports for that day read "No material developments cleared the reporting bar" although 10 entries were archived [measured, `reports/*/daily/2026-11-27.md`]. Removing the ineligible items may have been the right fix. The summary cannot show it either way.
- *How to apply:* a summary row for report items before and after repair [intended; not built].
- *How to check:* a repaired day's report-item count compared with its pre-repair count.

**L12 → measured.** The entry guard checked 164 writes over 21 scans and blocked 2 duplicate writes (11-21, 11-24), with no guard errors [measured, run summaries].
**L9 → exercised.** The queue normaliser restored 15 fields on 4 days (11-14: 4, 11-21: 1, 11-25: 1, 11-27: 9); no queue deadlock [measured].
**L10 → exercised.** The repair pass ran 4 times (11-14, 11-15, 11-25, 11-27), all `fixed`, with no `regressed` or `no_progress` [measured]. See L19 for what "fixed" hides.
**L11 → held.** After 11-11 the lowest coverage reading was 16 of 19 (social science) and 16 of 17 (AI engineering); the finish guard ran on 20 scans and sent none back [measured]. Its send-back path is still unexercised live.
**L15 → open.** No effort alarm fired in 21 scans (turns 84–176, cost $1.52–6.53) [measured]. The reader it needs did not appear (L18).

## 3. Incidents

| Date | Run | Outcome | Write-up | Fix |
|---|---|---|---|---|
| 2026-11-11 | 43017169301 | `coverage`: social science 9 of 19, below the floor of 12; 11 entries discarded, $3.35 | `docs/ops/2026-11-11-coverage-floor-incident.md` | `392fa3c` (finish guard) |
| 2026-12-01 | 46765657332 | `validation`: `REJECTIONS_NOT_APPEND_ONLY`, no repair; 10 entries and 5 report items discarded, $2.99 | `docs/ops/2026-12-01-rejection-log-red-run.md` | `2645a1a` |
| 2026-11 (no red run) | all scheduled | start 7.1 to 18.4 h after the cron | `docs/ops/2026-12-02-late-schedule-start.md` | `5afb305` and the cloud scheduled task |

Every red scheduled run in range has a write-up. Neither lost day was recovered by hand; the 7-day search window covers re-finding.

## 4. Loop changes

- **Feedforward:** the rejection-log rule in the run prompt and the schema.
- **Fast sensor (during the model step):** the finish guard (Stop hook) joins the entry guard.
- **Mechanical steps moved from agent to script:** the rejection log's append-only shape (L16).
- **Harness robustness:** run date pinned at job start; idempotent gate; second trigger outside GitHub (L17).
- **Outer loop:** reminder due per calendar week, with the next number and range; session-start check in `CLAUDE.md` (L18).
- **Loop metrics, new rows:** entry writes checked, finish checks and send-backs, scan tokens and cost by model, rejection log restored.

## 5. Decisions

| Date | Decision | Reason | Record |
|---|---|---|---|
| 2026-11-11 | Effort alarm stays report-only, reviewed on Mondays | user decision | `docs/ops/2026-11-11-scan-cost-review.md` |
| 2026-11-11 | Build the finish guard before hooks were proven on the action | user-approved; the hook fails open | `392fa3c` |
| 2026-12-02 | Restore the rejection log mechanically instead of having the harness write the rows | fixes the observed failure with the least change; harness-written rows stay an option | `2645a1a`, write-up §Fix |
| 2026-12-02 | External trigger: a Claude Code cloud scheduled task, not an external cron service holding a GitHub token | user choice of four options; no new secret | `docs/ops/2026-12-02-late-schedule-start.md` |
| 2026-12-02 | Dispatch the 12-02 run by hand instead of waiting for the cron | user decision | run 46862953753 |
| 2026-12-02 | One HDAI delta per calendar week, due Monday | HDAI request | `CLAUDE.md`, next commit |

## 6. Open items (against HDAI-AIRADAR-004 §6)

| Item | Status |
|---|---|
| Queue triage | **Worse:** 22 → 47 pending, 10 → 23 within 15 characters of the cap, 1 at the cap (`python3 scripts/make_queue_triage.py`). None resolved |
| U15 re-review of 210 window rejections | Paused by the user; unchanged |
| Confirm the hook runs on the pinned action | **Closed** 11-12: 11 writes checked (`d0402a2`) |
| Two pairs of entries share a source URL | Open; user triage |
| Cost per scan rising | **Closed as no trend:** cost review `b8e5cf1`; in range, mean $3.42, median $3.29, highest $6.53 (11-24) |
| **New:** live proof of the rejection-log restore, the morning dispatch and the gate skip | Open |
| **New:** finish-guard send-back unexercised live | Open |
| **New:** report items removed by repair (L19) | Open; summary row not built |
| **New:** the Monday effort-alarm review did not happen | Open (L18) |

## 7. Metrics delta

| Metric | HDAI-AIRADAR-004 | Now | Source |
|---|---|---|---|
| Scheduled runs in range, delivered | 1 of 2 | 19 of 21 | `gh run list --workflow radar-daily.yml --created '>=2026-11-10T14:00:00Z'` |
| Scan turns per run | median 127 (7 runs) | mean 129, median 127, range 84–176 (21 scans) | run summaries, `gh run view <id> --log`; trailers `Radar-Scan-Turns` |
| Scan cost per run (USD) | highest 6.09 | mean 3.42, median 3.29, range 1.52–6.53; total 71.92 over 21 scans, 6.34 of it on the 2 red days | same; trailers `Radar-Scan-Cost-USD` |
| New entries delivered | n/a | 152 (151 accepted, 1 provisional), 68 report items | run summaries |
| Library entries | 465 | 617 | `ls library/entries \| wc -l` |
| Rejection-log rows | 352 | 368 | `grep -c '^\| 20' library/rejections.md` |
| Pending queue records | 22 | 47 | `python3 scripts/make_queue_triage.py` |
| Pending records within 15 characters of the cap | 10 | 23 | same |
| Duplicate entry writes blocked | 0 | 2 (of 164 checked) | run summaries |
| Repairs run / fixed | 0 / 0 | 4 / 4 | run summaries, `repair outcome` |
| Queue fields restored by the harness | 0 | 15 | run summaries |
| Scheduled start, delay after 04:37 UTC | not measured | 7.1 h (11-14) → 18.4 h (12-01) | `gh run list --event schedule --json createdAt` |
| Tests | 290 | 314 | `python3 -m unittest discover -s tests` |
| Red runs in range without a write-up | 0 | 0 | `ls docs/ops` |

## 8. Memory harvest delta

| Memory | Versioned in |
|---|---|
| Hooks confirmed on the pinned action (11-12) | `d0402a2`; this handover L12 |
| `gh workflow run` fails in cloud sessions (GraphQL refused); use `gh api` REST | `docs/ops/2026-12-02-late-schedule-start.md` |
| Status and reminders for the owner (pending tasks) | Not generalisable; stays in memory |

## 9. Verification

- **Rechecked:** outcome and summary rows of all 24 runs in range (21 scheduled, 3 dispatched dry-runs), from `gh run view <id> --log`; the 12-01 diagnostics artifact; start times from `gh run list`; issue #1 history; the 11-27 reports. Turns and cost from the summaries match the commit trailers of the 19 delivered runs.
- **Corrected:** the opening status on 12-02 said the guard block and repair paths were unexercised. The summaries show 2 blocks and 4 repairs.
- **Not verified:** the rejection-log restore, the cloud dispatch with `mode=full` (only `dry-run` was probed) and the gate skip on a real day. The exact 12-01 change to the rejection log is not recoverable (R43; no transcript kept).
