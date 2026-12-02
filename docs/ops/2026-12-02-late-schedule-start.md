# 2026-12-02: the daily schedule starts 8 to 18 hours late

The workflow's cron is `37 4 * * *` (04:37 UTC). GitHub queues scheduled events on a best-effort basis, and over November the start drifted from late morning to late evening. Status: **cause is on GitHub's side and outside the project's control; harness side fixed 2026-12-02 (run-date pin and duplicate-run gate); external trigger set up the same day (see below).**

## Evidence

Start time (`createdAt`) of each scheduled `radar-daily` run, UTC:

| Period | Typical start | Delay after 04:37 |
|---|---|---|
| 11-02 → 11-08 | 11:16 – 12:48 | 6.5 – 8 h |
| 11-09 → 11-22 | 11:42 – 13:47 | 7 – 9 h |
| 11-23 → 11-29 | 13:29 – 15:13 | 9 – 10.5 h |
| 11-30 | 16:01 | 11.4 h |
| 12-01 | 23:01 | 18.4 h |
| 12-02 | not started at 10:24 | more than 5.8 h |

The companion radar project, on its own cron at 05:13 UTC, shows the same drift (12-01 started 23:44 UTC). The off-hour minute, chosen on 2026-07-27 to avoid the :00 congestion, no longer helps.

## Impact

1. **The reading surface arrives in the afternoon or at night**, not before the working day as designed (2026-07-27 decision).
2. **A late start can cross midnight in London.** Every check used the London date at the moment it ran, so a run that started before midnight and finished after it would have judged that day's reports as dated "not today" (`REPORT_NOT_RUN_DATE`, abort). In summer the risk starts at 23:00 UTC. The 12-01 run finished at 23:14 UTC, 46 minutes before midnight.
3. **A day can be lost** if GitHub drops the event, which it may do under load.

## Fix (2026-12-02)

- **Run date pinned at job start.** A new `gate` job fixes the Europe/London date once and exports it to the radar job as `RADAR_RUN_DATE`. `lib_radar.london_today()` returns that date when it is set and well-formed, so every validator, normaliser and the summary judge the run against the day it started. The radar job also runs with `TZ=Europe/London`, so the model's clock gives the same date.
- **Duplicate-run gate.** For a scheduled run or a `mode=full` dispatch, the gate shallow-clones `main` (public, no credentials) and skips the radar job when both of the day's reports are already there. A second trigger costs one short job, never a second scan. Test modes (`dry-run`, `no-push`) are never skipped. A red day is not skipped, so a later trigger is in effect a retry.
- **External trigger.** A Claude Code cloud scheduled task dispatches `radar-daily.yml` with `mode=full` each morning at 04:40 UTC. The GitHub cron stays as the backup. Whichever starts first scans the day; the other is skipped by the gate. The workflow's concurrency group already serialises the two.
- **How the cloud task dispatches:** two one-off probes on 2026-12-02. `gh workflow run` fails in a cloud session, because it resolves the default branch through GitHub GraphQL, which cloud sessions refuse (HTTP 403). The REST route works: `gh api -X POST repos/<owner>/<repo>/actions/workflows/radar-daily.yml/dispatches -f ref=main -f 'inputs[mode]=...'` started dry-run 46862437251, which was green. The daily task uses that command with `mode=full` and model `claude-haiku-5-5`, and has no connectors.
- **Tests:** `test_pinned_run_date_wins_over_the_clock` (pin honoured, malformed values ignored, injected clocks unaffected) and `test_gate_fixes_run_date_and_skips_a_delivered_day` (workflow structure).

## Not yet verified

- The first dispatched morning run: it should start within minutes of 04:40 UTC and deliver; the late cron fire for that day should show `Radar already delivered` and skip.
- That the cloud task keeps firing daily (check its run list on the first few days).
