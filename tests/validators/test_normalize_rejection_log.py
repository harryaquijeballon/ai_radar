"""Tests for normalize_rejection_log.py (2026-12-01 red run 46765657332).

On 2026-12-01 the run changed library/rejections.md other than by appending
(REJECTIONS_NOT_APPEND_ONLY, abort-class, no repair), and a day with 10 new
entries was discarded. After normalisation the real append-only check must
pass, the run's new rows must survive, and base rows must be byte-identical.
"""

import os
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "scripts"))
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..",
                                "scripts", "validators"))

import check_changed_paths as ccp  # noqa: E402
import normalize_rejection_log as nrl  # noqa: E402

RUN_DATE = "2026-12-01"
PATH = nrl.REJECTIONS_PATH
BASE = ("# Rejection Log\n\nOne line per rejected candidate, newest last.\n\n"
        "| date | source | reason |\n|------|--------|--------|\n"
        "| 2026-09-19 | \"The Overhang\" (Ethan Mollick) | Below the bar |\n"
        "| 2026-11-29 | \"Code-driven illustrations\" (Simon Willison) | Below the bar |\n"
        "| 2026-11-30 | \"Coding is solved\" (Simon Willison) | Opinion |\n")
NEW_ROW = "| 2026-12-01 | \"The Organizational AI Gap\" (Ethan Mollick) | Unverifiable |"


def append_only(old, new):
    return ccp.check_rejections_append_only(PATH, old, new) == []


class TestNormalizeRejectionLog(unittest.TestCase):
    def test_append_only_file_is_left_alone(self):
        new = BASE + NEW_ROW + "\n"
        fixed, facts = nrl.normalize_text(BASE, new, RUN_DATE)
        self.assertIsNone(facts)
        self.assertEqual(fixed, new)

    def test_row_inserted_mid_file_moves_to_end(self):
        """The likely 2026-12-01 shape: a new row placed next to an older
        row from the same author instead of at the end."""
        lines = BASE.split("\n")
        lines.insert(7, NEW_ROW)
        new = "\n".join(lines)
        self.assertFalse(append_only(BASE, new))
        fixed, facts = nrl.normalize_text(BASE, new, RUN_DATE)
        self.assertEqual(fixed, BASE + NEW_ROW + "\n")
        self.assertTrue(append_only(BASE, fixed))
        self.assertEqual(facts, {"kept": 1, "dropped": 0, "base_lines_changed": []})

    def test_edited_base_row_is_put_back(self):
        new = BASE.replace("| Opinion |", "| Opinion piece |") + NEW_ROW + "\n"
        fixed, facts = nrl.normalize_text(BASE, new, RUN_DATE)
        self.assertEqual(fixed, BASE + NEW_ROW + "\n")
        self.assertEqual(facts["base_lines_changed"], [9])
        self.assertEqual(facts["dropped"], 1)

    def test_deleted_base_row_and_header_change_are_put_back(self):
        new = BASE.replace("# Rejection Log", "# Rejections").replace(
            BASE.split("\n")[7] + "\n", "") + NEW_ROW + "\n"
        fixed, facts = nrl.normalize_text(BASE, new, RUN_DATE)
        self.assertEqual(fixed, BASE + NEW_ROW + "\n")
        self.assertEqual(facts["base_lines_changed"], [1, 8])

    def test_missing_trailing_newline_is_tolerated(self):
        base = BASE.rstrip("\n")
        new = base.replace("Opinion", "Opinion!") + "\n" + NEW_ROW
        fixed, _ = nrl.normalize_text(base, new, RUN_DATE)
        self.assertEqual(fixed, base + "\n" + NEW_ROW + "\n")
        self.assertTrue(append_only(base, fixed))

    def test_rows_not_dated_run_date_are_dropped(self):
        other = NEW_ROW.replace(RUN_DATE, "2026-11-28")
        new = BASE.replace("| Opinion |", "| x |") + other + "\n" + NEW_ROW + "\n"
        fixed, facts = nrl.normalize_text(BASE, new, RUN_DATE)
        self.assertEqual(fixed, BASE + NEW_ROW + "\n")
        self.assertEqual(facts["kept"], 1)

    def test_duplicate_new_rows_kept_once_in_order(self):
        second = NEW_ROW.replace("Mollick", "Korinek")
        new = NEW_ROW + "\n" + BASE + second + "\n" + NEW_ROW + "\n"
        fixed, facts = nrl.normalize_text(BASE, new, RUN_DATE)
        self.assertEqual(fixed, BASE + NEW_ROW + "\n" + second + "\n")
        self.assertEqual(facts["kept"], 2)

    def test_workspace_run_writes_derived_report_only(self):
        with tempfile.TemporaryDirectory() as root:
            workspace = os.path.join(root, "ws")
            pristine = os.path.join(root, "pristine")
            for top, text in ((pristine, BASE),
                              (workspace, NEW_ROW + "\n" + BASE)):
                os.makedirs(os.path.join(top, "library"))
                with open(os.path.join(top, PATH), "w", encoding="utf-8") as h:
                    h.write(text)
            report = nrl.normalize_workspace(workspace, pristine, RUN_DATE)
            self.assertEqual(report, ["RESTORED library/rejections.md "
                                      "kept_new_rows=1 dropped_lines=0 "
                                      "base_lines_changed=0"])
            self.assertNotIn("Mollick", report[0])
            with open(os.path.join(workspace, PATH), encoding="utf-8") as h:
                self.assertEqual(h.read(), BASE + NEW_ROW + "\n")
            # A second pass is a no-op.
            self.assertEqual(nrl.normalize_workspace(workspace, pristine, RUN_DATE), [])

    def test_missing_files_change_nothing(self):
        with tempfile.TemporaryDirectory() as root:
            self.assertEqual(nrl.normalize_workspace(root, root, RUN_DATE), [])


if __name__ == "__main__":
    unittest.main()
