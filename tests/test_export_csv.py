"""Unit tests of software-project/scripts/export_csv.py (US-64, NFR-19, NFR-20)."""

import contextlib
import csv
import io
import os
import unittest

from helpers import ProjectTestCase, SCRIPTS, STORY_FILE, load

exporter = load(os.path.join(SCRIPTS, "export_csv.py"), "export_csv")

SPRINT_FILE = """# Sprint 01

## Selected stories (in order)

| Story | Title | Estimate | Dependencies met | Tasks |
| --- | --- | --- | --- | --- |
| US-01 | Book a free court | 3 | yes | US-01-T1 |

## Tasks

| Task | Story | Description | Owner | State |
| --- | --- | --- | --- | --- |
| US-01-T1 | US-01 | Add the booking endpoint | Ana | To do |
| US-09-T1 | US-09 | Orphan task | Ana | Blocked |
"""


def export(root, output):
    buffer = io.StringIO()
    with contextlib.redirect_stdout(buffer):
        code = exporter.main([root, output])
    with open(output, encoding="utf-8-sig", newline="") as handle:
        rows = list(csv.DictReader(handle))
    return code, rows, buffer.getvalue()


class ExportTests(ProjectTestCase):
    def setUp(self):
        super().setUp()
        self.output = os.path.join(self.root, "out", "backlog.csv")
        os.makedirs(os.path.dirname(self.output))

    def test_main_story_cards_one_row_each_with_columns_AC6401(self):
        self.write("docs/stories/E01-booking.md", STORY_FILE)
        code, rows, output = export(self.root, self.output)
        self.assertEqual(code, 0)
        self.assertEqual(list(rows[0].keys()), exporter.COLUMNS)
        first, second = rows
        self.assertEqual(first["ID"], "US-01")
        self.assertEqual(first["Title"], "Book a free court")
        self.assertEqual(first["Epic"], "E01")
        self.assertEqual(first["Priority"], "Must")
        self.assertEqual(first["Estimate"], "3")
        self.assertEqual(first["Dependencies"], "")
        self.assertEqual(first["Criteria"],
                         "AC-01-01 Free court booked; AC-01-02 Full court rejected")
        self.assertEqual(second["Priority"], "Should")
        self.assertEqual(second["Estimate"], "2")
        self.assertEqual(second["Dependencies"], "US-01")
        self.assertEqual(second["State"], "ready")
        self.assertIn("2 stories, 0 tasks", output)

    def test_write_csv_comma_and_quotes_kept_in_one_cell_AC6402(self):
        self.write("docs/s.md", '## US-03 — Book, pay and "confirm"\n\nScenario: AC-03-01 x\n')
        _, rows, _ = export(self.root, self.output)
        self.assertEqual(rows[0]["Title"], 'Book, pay and "confirm"')
        with open(self.output, encoding="utf-8-sig") as handle:
            self.assertEqual(len(next(csv.reader(handle))), len(exporter.COLUMNS))

    def test_main_sprint_plan_sets_sprint_and_adds_tasks(self):
        self.write("docs/stories/E01-booking.md", STORY_FILE)
        self.write("docs/planning/plan.md", SPRINT_FILE)
        _, rows, _ = export(self.root, self.output)
        ids = [row["ID"] for row in rows]
        self.assertEqual(ids, ["US-01", "US-01-T1", "US-02", "US-09-T1"])
        self.assertEqual(rows[0]["Sprint"], "01")
        task = rows[1]
        self.assertEqual((task["Type"], task["Title"], task["State"], task["Dependencies"], task["Epic"]),
                         ("task", "Add the booking endpoint", "To do", "US-01", "E01"))

    def test_parse_sprint_number_from_file_name(self):
        result = exporter.parse_sprint("docs/sprint-03.md", ["| US-04 | x |"])
        self.assertEqual(result[0], "03")
        self.assertEqual(result[1], ["US-04"])
        self.assertIsNone(exporter.parse_sprint("docs/plan.md", ["| US-04 | x |"]))

    def test_main_spanish_cards_read(self):
        self.write("docs/historias.md",
                   "# E02 — Pagos\n\n## HU-04 — Pagar la reserva\n\n- Prioridad: Could — opcional\n"
                   "- Estimación: 5 — pasarela\n- Dependencias: HU-01, HU-02\n- Estado: propuesta\n\n"
                   "Escenario: PA-04-01 Pago correcto\n")
        _, rows, _ = export(self.root, self.output)
        row = rows[0]
        self.assertEqual((row["ID"], row["Epic"], row["Priority"], row["Estimate"], row["Dependencies"],
                          row["State"], row["Criteria"]),
                         ("HU-04", "E02", "Could", "5", "HU-01 HU-02", "propuesta", "PA-04-01 Pago correcto"))

    def test_parse_stories_fenced_example_story_ignored(self):
        lines = ["```markdown", "## US-99 — Example", "```", "## US-01 — Real",
                 "```gherkin", "Scenario: AC-01-01 ok", "```", "```text", "Scenario: AC-01-09 no", "```"]
        stories = exporter.parse_stories("a.md", lines)
        self.assertEqual([story["ID"] for story in stories], ["US-01"])
        self.assertEqual(stories[0]["Criteria"], ["AC-01-01 ok"])

    def test_parse_stories_nested_fence_example_ignored(self):
        lines = ["````markdown", "## US-99 — Example", "```gherkin", "Scenario: AC-99-01 no", "```",
                 "## US-98 — Still example", "````", "## US-01 — Real",
                 "```gherkin", "Scenario: AC-01-01 ok", "``` ", "~~~~", "Scenario: AC-01-08 no", "~~~~"]
        stories = exporter.parse_stories("a.md", lines)
        self.assertEqual([story["ID"] for story in stories], ["US-01"])
        self.assertEqual(stories[0]["Criteria"], ["AC-01-01 ok"])

    def test_main_duplicate_story_first_kept_with_warning(self):
        self.write("docs/a.md", "## US-01 — First\n")
        self.write("docs/b.md", "## US-01 — Second\n")
        _, rows, output = export(self.root, self.output)
        self.assertEqual([row["Title"] for row in rows], ["First"])
        self.assertIn("Warning: docs/b.md: US-01 already read from docs/a.md", output)

    def test_parse_stories_next_heading_closes_story(self):
        lines = ["## US-01 — A", "## Notes", "- Priority: Must", "Scenario: AC-01-01 x"]
        story = exporter.parse_stories("a.md", lines)[0]
        self.assertEqual((story["Priority"], story["Criteria"]), ("", []))


class FormulaTests(ProjectTestCase):
    def test_neutralize_formula_starts_get_apostrophe_NFR20(self):
        for value in ("=SUM(A1)", "+1", "-2", "@cmd", "\tx", "\rx"):
            self.assertEqual(exporter.neutralize(value), "'" + value)
        for value in ("Book", "", "1", "US-01"):
            self.assertEqual(exporter.neutralize(value), value)
        self.assertEqual(exporter.neutralize(None), "")

    def test_main_formula_title_written_inert_NFR20(self):
        output = os.path.join(self.root, "out.csv")
        self.write("docs/s.md", "## US-01 — =HYPERLINK(\"http://x\")\n")
        _, rows, _ = export(self.root, output)
        self.assertTrue(rows[0]["Title"].startswith("'="))
        for row in rows:
            for value in row.values():
                self.assertFalse(value.startswith(exporter.FORMULA_START), value)


class RobustnessTests(ProjectTestCase):
    def test_main_large_and_non_utf8_files_skipped_and_listed_NFR19(self):
        self.write("docs/big.md", "x" * (exporter.MAX_BYTES + 1))
        self.write("docs/latin1.md", "## US-01 - Descripci\xf3n\n".encode("latin-1"), binary=True)
        self.write("node_modules/x.md", "## US-07 — Hidden\n")
        self.write(".agents/skills/software-project/assets/story.md", "## US-08 — Template\n")
        output = os.path.join(self.root, "out.csv")
        code, rows, printed = export(self.root, output)
        self.assertEqual(code, 0)
        self.assertEqual(rows, [])
        self.assertIn("Skipped: docs/big.md (larger than 1 MB)", printed)
        self.assertIn("Skipped: docs/latin1.md (not UTF-8 text)", printed)

    def test_first_token_values(self):
        self.assertEqual(exporter.first_token("Must — reason"), "Must")
        self.assertEqual(exporter.first_token("3 SP — rationale"), "3")
        self.assertEqual(exporter.first_token("Won't - later"), "Won't")
        self.assertEqual(exporter.first_token("0.5"), "0.5")


class UsageTests(ProjectTestCase):
    def test_main_wrong_arguments_exit_two(self):
        errors = io.StringIO()
        with contextlib.redirect_stderr(errors):
            self.assertEqual(exporter.main([self.root]), 2)
            self.assertEqual(exporter.main([os.path.join(self.root, "nope"), "x.csv"]), 2)
            self.assertEqual(exporter.main([self.root, self.root]), 2)
        text = errors.getvalue()
        self.assertIn("Usage", text)
        self.assertIn("Not a folder", text)
        self.assertIn("not a folder", text)


if __name__ == "__main__":
    unittest.main()
