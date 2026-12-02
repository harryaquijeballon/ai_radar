# Validator contract

Deterministic guardrails for the unattended radar (plan `docs/plans/2026-07-23-001-feat-unattended-daily-radar-plan.md`, R41/R42/R47). Python 3.9+ standard library only — no dependencies, no install step, identical behaviour on macOS (manual runs) and ubuntu runners.

## The contract

Every validator in this directory obeys all of the following. Two implementers following this file must produce identically behaving validators.

**Exit codes (R42)**

| Code | Meaning | Caller behaviour |
|---|---|---|
| 0 | Pass — no violations | Continue |
| 1 | Violations found (one per stdout line) | Route by class, below |
| 2 | Internal error | Always treat as abort — fail closed |

**Violation classes (R42)**

- `abort` — the run stops: path/history breaches, missing scan evidence, a report item without its entry. Never repaired automatically.
- `repairable` — content defects (index drift, malformed record, schema field issues). The harness may grant at most one bounded repair pass, then rerun the **complete** validator suite; a second failure aborts.

**Output format** — one violation per line, machine-parseable:

```
CLASS RULE_ID path[:line] - message
```

`CLASS` is `ABORT` or `REPAIRABLE`; `RULE_ID` is UPPER_SNAKE. An internal error prints a single `INTERNAL VALIDATOR_ERROR - <ExceptionClassName>` line and exits 2.

**No-echo rule (R47)** — violation messages identify file, line, and rule only, plus short schema-controlled identifiers (a field name, a domain, a count). They never reproduce flagged file content. This is enforced structurally: `lib_radar.emit()` is the only way to build a violation, it accepts no free-text parameter, and every slot value is sanitized — anything with a newline, over 80 characters, or outside a conservative identifier charset is replaced with `[content redacted]`. Rule message templates are registered constants, not call-site strings. Paths are model-chosen too: any path segment outside the slug charset is replaced with `[redacted-<8-char digest>]` so the reviewer can locate the file without the output carrying its name.

**Fail closed** — wrap every validator's entry point in `lib_radar.run_main(main)`. Any uncaught exception prints the exception class name only and exits 2. Callers treat exit 2 as abort.

**Pristine-base invocation (R41)** — in the scheduled workflow, validators are executed from the read-only pristine copy of the base commit, never from the model-writable workspace. Nothing in this directory may assume it is running from the workspace checkout; take the repo root to inspect as an argument.

**Dates (R44)** — any notion of "today" comes from `lib_radar.london_today()` (Europe/London), never from the runner's local clock or UTC directly.

## Validator catalog

| Script | Enforces | Classes |
|---|---|---|
| `check_changed_paths.py` | Allowlist (R22/R23); history protection incl. `reviews/` audit trail (R50); entry-body and queue-record preservation; run-date report discipline (R44); `--mode unattended|manual` gates queue lifecycle transitions | abort |
| `check_clean_base.py` | Manual-run preconditions: clean tree, known upstream, no divergence (R24/R29) | abort |
| `check_scan_evidence.py` | Scan-evidence artifact presence/structure on every outcome (R39) | abort (TOOLING) |
| `check_scan_coverage.py` | Scan coverage (plan 2026-10-16-001 U12, R53): the run's actual WebFetch calls, from the execution log, matched against the `fetch hosts` column of the active watchlists. Enforced on every unattended scan since plan 2026-11-09-001 U7: `ATTEMPTED_FLOORS` (social science ≥ 12, AI engineering ≥ 6 fetchable sources attempted, capped at watchlist size; user decision 2026-11-09), run via `run_delivery.py validate --scan-transcript`. Below the floor, or no transcript, the run is not delivered (outcome `coverage`). `--min-ratio` remains for ad-hoc use | abort (outcome class `coverage`) |
| `check_repair_scope.py` | Repair scope (plan 2026-11-09-001 U5): compared with a pre-repair snapshot of `library/entries/`, the repair pass may not raise `verification` or `status`; a field it adds must be `unverified` / `provisional`. Run on revalidation after a repair only | abort |
| `check_library_consistency.py` | Entry schema conformance; slug/filename; INDEX agreement (repairable). Two entries sharing a canonical identifier: `ENTRY_DUPLICATE_IDENTIFIER` (abort; plan 2026-11-09-001 U7b) | repairable / abort |
| `check_report_integrity.py` | Report bar: entry link resolves (abort), accepted+verified+high relevance, ≤3 items, quiet-day statement + evidence block | abort / repairable |
| `check_queue_records.py` | Queue structure, controlled vocabularies, URL hygiene, metadata-only bounds, duplicates incl. sibling-domain | repairable |
| `../make_run_summary.py` | R37 job summary — derived counts, controlled vocab, safe paths only; no model-authored text can reach it. Since plan 2026-11-09-001 U9 it lists rule ids and counts per validation stage, so the 90-day job log holds what failed | n/a (generator) |
| `../normalize_queue_appends.py` | Not a validator: a harness step run before every unattended validation (plan 2026-11-09-001 U3). Restores the base text of a grow-only field on an existing queue record when the run rephrased it or pushed it over `MAX_FREE_TEXT`; keeps the `last_encountered` bump. Fixes the grow-only/length-cap deadlock (P9) without the model. Reports `path:line field reason` only (count in the run summary) | n/a (mutates workspace) |
| `../normalize_rejection_log.py` | Not a validator: a harness step run before every unattended validation, after the queue normaliser (2026-12-01 red run). When the base text of `library/rejections.md` is not a prefix of the run's file, rebuilds it as the base text plus the run's new rows dated the run date, in the order written; edited, moved or deleted base rows go back to their base text, anything else is dropped. Turns a misplaced rejection line from an abort into a kept day. Reports counts and base line numbers only, never row text (row in the run summary) | n/a (mutates workspace) |
| `../entry_write_guard.py` | Not a validator: a PreToolUse hook on the model's `Write`, registered in the model settings and run by the CLI from the pristine base (plan 2026-11-09-001 U7b). Blocks a Write over an entry in the base commit and a new entry whose identifier or URL is already archived (`lib_dedup.py`); the message tells the agent to merge or skip. Fails open; logs `BLOCKED <rule> <safe path>` only (count in the run summary) | n/a (blocks a tool call) |
| `../run_metrics.py` | Not a validator: scan turns, cost and duration from the transcript's result block (plan 2026-11-09-001 U8). Written as commit trailers on delivery and compared with the last 7 delivered runs in the run summary; alarms `low_turns` and `high_cost` are report-only | n/a |
| `../make_queue_triage.py` | Not a validator: read-only triage sheet of pending queue records, ordered by closeness to the length cap (U10) | n/a (generator) |
| `../make_weekly_digest.py` | Not a validator: weekly digest for the handover reminder workflow, derived from commits, `docs/ops/`, `docs/hdai/` and the queues (U11) | n/a (generator) |
| `../scan_finish_guard.py` | Not a validator: a Stop hook on the scan sessions (plan 2026-11-09-001 U7c). When the agent tries to finish, it measures coverage with `check_scan_coverage.py`'s code and `ATTEMPTED_FLOORS`; below a floor it blocks the stop and names the sources not yet attempted, at most twice per session. Fails open. Not registered for the repair pass | n/a (blocks the end of a turn) |

Queue-record and scan-evidence formats are DRAFT until the U5 engine revision adopts them (documented in `lib_queues.py` and `check_scan_evidence.py`).

## Adding a validator

1. Register rules at module import: `lib_radar.register_rule("MY_RULE", lib_radar.ABORT, "template with {slot}")`.
2. Build violations only via `lib_radar.emit("MY_RULE", path, line, slot=value)`.
3. Return `lib_radar.report(violations)` from `main()`, and guard with `sys.exit(lib_radar.run_main(main))`.
4. State in the module docstring which plan requirement the validator enforces.
5. Add fixture-based tests under `tests/validators/`, including at least one no-echo test proving flagged fixture content never appears in output.

## Running the tests

```
python3 -m unittest discover -s tests -v
```
