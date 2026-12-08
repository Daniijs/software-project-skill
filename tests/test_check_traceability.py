"""Unit tests of software-project/scripts/check_traceability.py (US-123, NFR-16, NFR-19)."""

import contextlib
import io
import os
import unittest

from helpers import ProjectTestCase, REQUIREMENTS_FILE, SCRIPTS, STORY_FILE, load

checker = load(os.path.join(SCRIPTS, "check_traceability.py"), "check_traceability")

TESTS_FILE = """
def test_book_free_court_confirmed_AC0101():
    pass

def test_book_full_court_rejected_AC0102():
    pass

def test_cancel_before_deadline_allowed_AC_02_01():
    pass
"""


def run(root):
    output = io.StringIO()
    with contextlib.redirect_stdout(output):
        code = checker.main([root])
    return code, output.getvalue()


class CleanProjectTests(ProjectTestCase):
    def setUp(self):
        super().setUp()
        self.write("docs/stories/E01-booking.md", STORY_FILE)
        self.write("docs/requirements.md", REQUIREMENTS_FILE + "\nSee [stories](stories/E01-booking.md).\n")
        self.write("tests/test_booking.py", TESTS_FILE)

    def test_main_clean_project_exits_zero_with_counts_AC12301(self):
        code, output = run(self.root)
        self.assertEqual(code, 0, output)
        self.assertIn("stories: 2", output)
        self.assertIn("criteria: 3", output)
        self.assertIn("requirements: 3", output)
        self.assertIn("Problems: 0", output)

    def test_analyse_compact_and_separated_citations_count_as_cited(self):
        report = checker.analyse(self.root)
        self.assertEqual(report["counts"]["cited criteria"], 3)


class GapTests(ProjectTestCase):
    def test_main_uncited_criterion_and_duplicate_story_listed_nonzero_AC12302(self):
        self.write("docs/stories/E01-booking.md", STORY_FILE)
        self.write("docs/stories/E02-more.md", "## US-01 — Duplicate\n\nScenario: AC-01-09 Other\n")
        self.write("tests/test_booking.py", "def test_x_AC0101(): pass\n")
        code, output = run(self.root)
        self.assertEqual(code, 1)
        self.assertIn("docs/stories/E01-booking.md:17: AC-01-02 is not cited by any test", output)
        self.assertIn("docs/stories/E02-more.md:1: US-01 defined again", output)

    def test_analyse_story_without_criteria_reported(self):
        self.write("docs/backlog.md", "## US-05 — Export\n\nNo criteria yet.\n")
        problems = checker.analyse(self.root)["problems"]
        self.assertIn(("docs/backlog.md", 1, "US-05 has no acceptance criteria"), problems)

    def test_analyse_requirement_without_story_reported(self):
        self.write("docs/req.md", "| ID | Rule |\n| --- | --- |\n| BR-07 | Orphan rule |\n")
        problems = checker.analyse(self.root)["problems"]
        self.assertIn(("docs/req.md", 3, "BR-07 is linked to no story"), problems)

    def test_analyse_heading_requirement_linked_by_section(self):
        self.write("docs/req.md", "### IR-02 — Court\n\n- Stories: US-03\n\n### IR-03 — Club\n\nNone.\n")
        problems = checker.analyse(self.root)["problems"]
        messages = [problem[2] for problem in problems]
        self.assertNotIn("IR-02 is linked to no story", messages)
        self.assertIn("IR-03 is linked to no story", messages)

    def test_analyse_requirement_linked_from_story_line(self):
        self.write("docs/req.md", "| ID | Rule |\n| --- | --- |\n| NFR-01 | Fast |\n")
        self.write("docs/story.md", "## US-01 — A\n\nScenario: AC-01-01 x\n\nRelated: US-01 uses NFR-01\n")
        messages = [p[2] for p in checker.analyse(self.root)["problems"]]
        self.assertNotIn("NFR-01 is linked to no story", messages)

    def test_analyse_non_gherkin_fence_example_not_a_criterion(self):
        self.write("docs/s.md", "## US-01 — A\n\n```gherkin\nScenario: AC-01-01 real\n```\n\n"
                                "```text\nScenario: AC-99-01 Example\n```\n")
        report = checker.analyse(self.root)
        self.assertEqual(report["counts"]["criteria"], 1)
        self.assertEqual(report["problems"], [])

    def test_analyse_requirement_cited_on_story_card_linked(self):
        self.write("docs/req.md", "| ID | Rule |\n| --- | --- |\n| FR-01 | Book |\n| FR-02 | Export |\n")
        self.write("docs/stories.md", "# E01 — Booking\n\n## US-01 — A\n\n"
                                      "- Related rules and requirements: FR-01\n\nScenario: AC-01-01 x\n\n"
                                      "## Notes\n\nFR-02 is discussed here.\n")
        messages = [p[2] for p in checker.analyse(self.root)["problems"]]
        self.assertNotIn("FR-01 is linked to no story", messages)
        self.assertIn("FR-02 is linked to no story", messages)

    def test_analyse_criterion_of_undefined_story_reported(self):
        self.write("docs/s.md", "## US-01 — A\n\nScenario: AC-01-01 x\n\nScenario: AC-09-01 y\n")
        messages = [p[2] for p in checker.analyse(self.root)["problems"]]
        self.assertIn("AC-09-01 belongs to no defined story", messages)

    def test_analyse_broken_link_reported_and_external_links_ignored(self):
        self.write("docs/a.md", "[ok](b.md) [web](https://example.com) [anchor](#top) "
                                "[root](/docs/b.md) [missing](c.md#part) [tpl](<x>.md)\n")
        self.write("docs/b.md", "# B\n")
        problems = checker.analyse(self.root)["problems"]
        self.assertEqual(problems, [("docs/a.md", 1, "broken link to c.md#part")])

    def test_analyse_ids_inside_code_fences_are_not_definitions(self):
        self.write("docs/guide.md", "```\n## US-01 — Example\n| FR-01 | x |\n```\n")
        report = checker.analyse(self.root)
        self.assertEqual(report["counts"]["stories"], 0)
        self.assertEqual(report["counts"]["requirements"], 0)

    def test_analyse_nested_fence_example_closed_only_by_matching_fence(self):
        self.write("docs/guide.md", "````markdown\n## US-99 — Example\n```gherkin\n"
                                    "Scenario: AC-99-01 Example\n```\n## US-98 — Still example\n````\n"
                                    "## US-01 — Real\n\n~~~gherkin\nScenario: AC-01-01 ok\n~~~\n")
        report = checker.analyse(self.root)
        self.assertEqual((report["counts"]["stories"], report["counts"]["criteria"]), (1, 1))
        self.assertEqual(report["problems"], [])

    def test_main_no_test_files_skips_criteria_check(self):
        self.write("docs/stories/E01-booking.md", STORY_FILE)
        code, output = run(self.root)
        self.assertEqual(code, 0, output)
        self.assertIn("No test files found", output)


class ManualCaseTests(ProjectTestCase):
    def setUp(self):
        super().setUp()
        self.write("docs/stories/E01-booking.md", STORY_FILE)
        self.write("tests/test_booking.py", "def test_a_AC0101(): pass\ndef test_b_AC0201(): pass\n")

    def test_analyse_manual_case_counts_as_evidence(self):
        self.write("docs/testing/TC-01.md",
                   "# Manual test case TC-01\n\n| Field | Value |\n| --- | --- |\n| Criterion | AC-01-02 |\n")
        report = checker.analyse(self.root)
        self.assertEqual(report["problems"], [])
        self.assertEqual(report["counts"]["test files"], 2)

    def test_analyse_matrix_mentioning_criterion_is_not_evidence(self):
        self.write("docs/testing/matrix.md", "| Criterion | Test |\n| --- | --- |\n| AC-01-02 | planned |\n")
        messages = [p[2] for p in checker.analyse(self.root)["problems"]]
        self.assertIn("AC-01-02 is not cited by any test", messages)

    def test_analyse_spanish_manual_case_counts(self):
        self.write("docs/pruebas/CP-01.md", "# Caso de prueba manual CP-01\n\nCriterio: AC-01-02\n")
        self.assertEqual(checker.analyse(self.root)["problems"], [])


class LocalizedTests(ProjectTestCase):
    def test_analyse_spanish_prefixes_equivalent_AC12303(self):
        self.write("docs/historias.md",
                   "## HU-01 — Reservar pista\n\nEscenario: PA-01-01 Pista libre\n")
        self.write("docs/requisitos.md",
                   "| ID | Requisito | Historias |\n| --- | --- | --- |\n"
                   "| RF-01 | Reservar | HU-01 |\n| RNF-01 | Rápido | HU-01 |\n| RN-01 | Una reserva | HU-01 |\n")
        self.write("tests/reservas.test.js", "test('reservar pista libre PA0101', () => {});\n")
        report = checker.analyse(self.root)
        self.assertEqual(report["problems"], [])
        self.assertEqual(report["counts"]["requirements"], 3)
        self.assertEqual(report["counts"]["cited criteria"], 1)

    def test_analyse_mixed_prefixes_same_id_is_duplicate(self):
        self.write("docs/a.md", "## US-01 — A\n\nScenario: AC-01-01 x\n")
        self.write("docs/b.md", "## HU-01 — B\n")
        messages = [p[2] for p in checker.analyse(self.root)["problems"]]
        self.assertTrue(any(m.startswith("HU-01 defined again") for m in messages))


class RobustnessTests(ProjectTestCase):
    def test_analyse_large_and_non_utf8_files_skipped_and_listed(self):
        self.write("docs/big.md", "x" * (checker.MAX_BYTES + 1))
        self.write("docs/latin1.md", "Descripci\xf3n".encode("latin-1"), binary=True)
        self.write("docs/image.png", b"\x89PNG", binary=True)
        self.write("docs/ok.md", "## US-01 — A\n\nScenario: AC-01-01 x\n")
        code, output = run(self.root)
        self.assertEqual(code, 0)
        self.assertIn("docs/big.md (larger than 1 MB)", output)
        self.assertIn("docs/latin1.md (not UTF-8 text)", output)
        self.assertNotIn("image.png", output)

    def test_collect_files_ignored_folders_not_read(self):
        self.write("node_modules/pkg/readme.md", "## US-01 — A\n")
        self.write(".git/info.md", "## US-02 — B\n")
        self.write(".agents/skills/software-project/assets/story.md", "## US-03 — Template\n")
        self.write(".claude/skills/x/SKILL.md", "[a](missing.md)\n")
        files, _ = checker.collect_files(self.root)
        self.assertEqual(files, [])

    def test_collect_files_bom_removed(self):
        self.write("docs/bom.md", "﻿## US-01 — A\n\nScenario: AC-01-01 x\n")
        self.assertEqual(checker.analyse(self.root)["counts"]["stories"], 1)


class TestFileDetectionTests(unittest.TestCase):
    def test_is_test_file_common_layouts_recognised(self):
        for path in ("tests/test_a.py", "src/a.test.ts", "src/a.spec.js", "spec/a.rb",
                     "pkg/a_test.go", "features/book.feature", "src/__tests__/a.jsx",
                     "TestBooking.java"):
            self.assertTrue(checker.is_test_file(path), path)

    def test_is_test_file_documents_and_sources_rejected(self):
        for path in ("docs/test-plan.md", "src/booking.py", "tests/data.csv"):
            self.assertFalse(checker.is_test_file(path), path)


class UsageTests(ProjectTestCase):
    def test_main_wrong_arguments_exit_two(self):
        errors = io.StringIO()
        with contextlib.redirect_stderr(errors):
            self.assertEqual(checker.main([]), 2)
            self.assertEqual(checker.main([os.path.join(self.root, "missing")]), 2)
        self.assertIn("Usage", errors.getvalue())
        self.assertIn("Not a folder", errors.getvalue())


if __name__ == "__main__":
    unittest.main()
