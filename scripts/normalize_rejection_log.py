"""Restore the rejection log's base text and keep the run's new rows
(2026-12-01 red run, docs/ops/2026-12-01-rejection-log-red-run.md).

`library/rejections.md` is append-only: the validator aborts the run
(REJECTIONS_NOT_APPEND_ONLY) when the base text is not an exact prefix of
the new file. That rule is abort-class and gets no repair pass, so on
2026-12-01 a single misplaced rejection line discarded a day with 10 new
entries and 5 report items. The model has no shell and cannot run the
validator itself.

The fix is mechanical, so a script does it, not the model. When the base
text is not a prefix of the workspace file, the file is rebuilt as the base
text followed by the run's new rows, in the order the run wrote them. A new
row is a table row (`| YYYY-MM-DD | ... |`) dated the run date that is not
already a line of the base file. Every other difference is dropped: an
edited or removed base row goes back to its base text, and a changed header
or a row dated another day is not kept. The validators still judge the
result.

Fails safe: when either file is missing, nothing is changed (the validator
reports it). Run by the workflow from the pristine copy before each
validation. The report carries derived facts only, never row text (R43):
how many rows were kept and dropped, and the base line numbers the run had
changed or removed.
"""

from __future__ import annotations

import argparse
import os
import re
import sys

_HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(_HERE, "validators"))

import lib_radar  # noqa: E402

REJECTIONS_PATH = "library/rejections.md"
_ROW_DATE = re.compile(r"^\|\s*(\d{4}-\d{2}-\d{2})\s*\|")


def normalize_text(old_text: str, new_text: str, run_date: str):
    """Return (normalized text, facts) where facts is None when nothing was
    changed, else a dict of derived counts and base line numbers."""
    if new_text.startswith(old_text):
        return new_text, None
    old_lines = old_text.split("\n")
    old_set = set(old_lines)
    new_lines = new_text.split("\n")
    new_set = set(new_lines)

    kept, dropped, seen = [], 0, set()
    for line in new_lines:
        if line in old_set or not line.strip():
            continue
        match = _ROW_DATE.match(line)
        if match and match.group(1) == run_date and line not in seen:
            kept.append(line)
            seen.add(line)
        else:
            dropped += 1
    changed = [number for number, line in enumerate(old_lines, 1)
               if line.strip() and line not in new_set]

    base = old_text if old_text.endswith("\n") or not old_text else old_text + "\n"
    fixed = base + "".join(line + "\n" for line in kept)
    return fixed, {"kept": len(kept), "dropped": dropped,
                   "base_lines_changed": changed}


def normalize_workspace(workspace: str, pristine: str, run_date: str):
    """Normalize the rejection log in place; return report lines."""
    path = os.path.join(workspace, REJECTIONS_PATH)
    base_path = os.path.join(pristine, REJECTIONS_PATH)
    if not (os.path.isfile(path) and os.path.isfile(base_path)):
        return []
    with open(base_path, encoding="utf-8", newline="") as handle:
        old_text = handle.read()
    with open(path, encoding="utf-8", newline="") as handle:
        new_text = handle.read()
    fixed, facts = normalize_text(old_text, new_text, run_date)
    if facts is None:
        return []
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(fixed)
    changed = facts["base_lines_changed"]
    return ["RESTORED %s kept_new_rows=%d dropped_lines=%d base_lines_changed=%d%s"
            % (REJECTIONS_PATH, facts["kept"], facts["dropped"], len(changed),
               (" at " + ",".join(str(n) for n in changed[:20])) if changed else "")]


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--workspace", required=True)
    parser.add_argument("--pristine", required=True)
    parser.add_argument("--run-date", default=None,
                        help="YYYY-MM-DD; default today in Europe/London")
    parser.add_argument("--report-out", default=None,
                        help="append one derived line when the log was restored")
    args = parser.parse_args()
    run_date = args.run_date or lib_radar.london_today().isoformat()
    report = normalize_workspace(args.workspace, args.pristine, run_date)
    if args.report_out and report:
        with open(args.report_out, "a", encoding="utf-8") as handle:
            handle.write("\n".join(report) + "\n")
    print("rejection_log_restored=%d" % len(report))
    return 0


if __name__ == "__main__":
    sys.exit(main())
