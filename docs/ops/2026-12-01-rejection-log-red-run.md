# 2026-12-01: one rejection line turns the daily run red

Scheduled run 46765657332 (`radar-daily`, 2026-12-01, started 23:01 UTC, 18 h 24 min after the 04:37 cron time). It failed at **"Enforce run outcome (fail on incomplete)"** with outcome `validation`. Status: **cause class established (a non-append change to the rejection log); the exact change is unknown; harness fix applied 2026-12-02.** It ended a run of 18 green days (11-13 → 11-30).

## What happened

| Step | Result | Evidence |
|---|---|---|
| Radar run (attempt 1) | success: 128 turns, 756 s, $2.99, model `claude-sonnet-5` | run summary |
| Coverage | social science 17 of 19 attempted, AI engineering 17 of 17; finish guard ran once, no send-back | run summary, `finish-guard.txt` |
| Work produced | 10 new accepted entries (entry guard checked 10 writes, blocked 0), 3 updated entries, 5 report items (2 + 3) | run summary, `entry-guard.txt` |
| Validate (attempt 1) | `verdict=abort`, `failure_class=validation`, 1 finding | `violations-1.txt` |
| Repair, attempt 2 | not run: the finding is abort-class | job steps |
| Deliver | skipped: no commit, no reports for 2026-12-01 | job summary |

```
ABORT REJECTIONS_NOT_APPEND_ONLY library/rejections.md - rejection log changed other than by appending
```

The agent's final message says it logged one rejection (an Ethan Mollick post, as unverifiable). The summary row "rejections logged" reads 0, because it counts only appended lines and the file no longer had the base text as its prefix. The agent used `Write` 13 times (which matches 10 entries, 2 reports and the evidence file) and `Edit` 6 times, so the rejection log was most likely changed with `Edit`.

## Cause

**The class is known; the exact change is not.** `check_rejections_append_only` requires the base file to be an exact prefix of the new one. One of the agent's edits broke that: a row inserted away from the end (the log already holds a 2026-09-19 Mollick row), an existing row edited, or a whole-file rewrite that changed a byte. The diagnostics keep the finding but not the file, by design (R43), and the transcript is not retained.

Root causes:

1. **A whole day hangs on one line.** The rule is abort-class, so it gets no repair pass, and nothing short of discarding the run can undo it. The same rule aborted the A/B run on 2026-10-16.
2. **No in-run sensor.** The model has no shell and cannot run the validator; it learns of the break only after it has finished.
3. **Weak feedforward.** The run prompt allowed writes to `library/rejections.md` without saying where a row goes; the schema said only "newest last".

## Impact

- One scan day lost: 10 entries, 3 entry updates and 5 report items discarded, $2.99 spent. `main` is unchanged.
- Recovery: the search reaches back 7 days (P6.1), so the next run can find the same items again while they are inside the cap.

## Fix (2026-12-02)

The fix follows a pattern from a companion radar project: when the only fault is a protected file the run should not have changed, the harness puts that file back from the base, instead of discarding the day. Here the change is mechanical, so a script does it, as the queue normaliser already does for grow-only queue fields (plan 2026-11-09-001 U3).

- **`scripts/normalize_rejection_log.py`**, run from the pristine base before each of the three validations (attempt 1, revalidation after repair, attempt 2). When the base text is not a prefix of the run's file, it rebuilds the file as the base text plus the run's new rows dated the run date, in the order the run wrote them. Edited, moved or deleted base rows go back to their base text; any other new line is dropped. The append-only validator still judges the result, and its rule is not loosened.
- **Diagnostics without content:** the report line gives the number of rows kept and dropped and the base line numbers the run had changed (`rejections-restored.txt`, copied to diagnostics). No row text, so R43 holds on this public repository. The companion project keeps a full diff instead; that is not done here.
- **Run summary:** new row `rejection log restored by harness`, with rows kept and base lines put back.
- **Feedforward:** the run prompt (rule 5) and `engine/schema.md` now say a rejection row goes at the very end, dated today, and existing rows are never edited, moved or deleted.
- **Tests:** `tests/validators/test_normalize_rejection_log.py` (9 cases: mid-file insert, edited row, deleted row and header change, missing trailing newline, rows dated another day, duplicates, derived report only, idempotence, missing files), a summary-row test and a workflow-structure test. 312 tests pass.

Not done: the harness writing rejection rows itself from a run-scoped file, so the model never edits the log. The normaliser makes that unnecessary for the failure seen; it stays an option if this rule fires again after the fix.

## Not yet verified

Checked with fixtures only. The live check is the next run that breaks the log: its summary should show `rejection log restored by harness | 1 (...)` and the run should be green. On every other day the row reads 0.

## Related

The run started at 23:01 UTC. A start that late risks crossing midnight in London, where validation (which uses the London date) would no longer match the day the reports were written. Late scheduled starts are a separate fix (2026-12-02 plan item 2).
