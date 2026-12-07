"""Unit tests of tools/package_skill.py and of the real package (US-125, NFR-04, NFR-18)."""

import contextlib
import hashlib
import io
import os
import shutil
import unittest
import zipfile

from helpers import ProjectTestCase, ROOT, TOOLS, load

packager = load(os.path.join(TOOLS, "package_skill.py"), "package_skill")
PACKAGE = os.path.join(ROOT, "software-project")


class RealPackageTests(unittest.TestCase):
    def test_check_released_package_has_no_problems_AC12501(self):
        self.assertEqual(packager.check(PACKAGE), [])

    def test_skill_md_under_500_lines_NFR04(self):
        with open(os.path.join(PACKAGE, "SKILL.md"), encoding="utf-8") as handle:
            self.assertLess(len(handle.read().splitlines()), 500)


class SamplePackageTests(ProjectTestCase):
    def make_package(self, skill=None, extra=None):
        package = os.path.join(self.root, "software-project")
        os.makedirs(os.path.join(package, "references"))
        os.makedirs(os.path.join(package, "scripts"))
        if skill is None:
            skill = ("---\nname: software-project\ndescription: Guides a project.\n---\n\n"
                     "Read [F0](references/f00.md).\n")
        self.write("software-project/SKILL.md", skill)
        self.write("software-project/references/f00.md", "# F0\n")
        self.write("software-project/scripts/tool.py", "import os\nimport csv.writer\n")
        self.write("software-project/assets/readme.md", "[docs](docs/project.md)\n")
        for relative, content in (extra or {}).items():
            self.write("software-project/" + relative, content)
        return package

    def test_check_valid_sample_passes(self):
        self.assertEqual(packager.check(self.make_package()), [])

    def test_check_broken_reference_named_AC12502(self):
        package = self.make_package(extra={"references/f01.md": "See [x](missing.md#a).\n"})
        self.assertEqual(packager.check(package), ["references/f01.md:1: missing file missing.md"])

    def test_check_long_skill_and_bad_front_matter(self):
        long_skill = "---\nname: other\n---\n" + "line\n" * 500
        problems = packager.check(self.make_package(skill=long_skill))
        self.assertTrue(any("SKILL.md has" in p for p in problems))
        self.assertIn("name 'other' does not match the folder name", problems)
        self.assertIn("front matter has no description", problems)

    def test_check_missing_front_matter_and_long_description(self):
        self.assertIn("SKILL.md has no front matter",
                      packager.check(self.make_package(skill="# No front matter\n")))
        shutil.rmtree(os.path.join(self.root, "software-project"))
        skill = "---\nname: software-project\ndescription: " + "x" * 1100 + "\n---\n"
        problems = packager.check(self.make_package(skill=skill))
        self.assertIn("description has 1100 characters; the limit is 1024", problems)

    def test_check_front_matter_without_name_or_end(self):
        self.assertIn("front matter has no name",
                      packager.check(self.make_package(skill="---\ndescription: x\n---\n")))
        shutil.rmtree(os.path.join(self.root, "software-project"))
        self.assertIn("SKILL.md has no front matter",
                      packager.check(self.make_package(skill="---\nname: x\n")))

    def test_check_missing_skill_file(self):
        package = os.path.join(self.root, "empty")
        os.makedirs(package)
        self.assertEqual(packager.check(package), ["SKILL.md is missing"])

    def test_check_third_party_import_rejected_ADR0003(self):
        package = self.make_package(extra={"scripts/bad.py": "from yaml import safe_load\nimport requests\n"})
        problems = packager.check(package)
        self.assertIn("scripts/bad.py:1: imports yaml, which is not in the standard library", problems)
        self.assertIn("scripts/bad.py:2: imports requests, which is not in the standard library", problems)

    def test_build_zip_one_top_folder_and_checksum_NFR18(self):
        package = self.make_package()
        self.write("software-project/scripts/__pycache__/tool.cpython-312.pyc", b"x", binary=True)
        output = os.path.join(self.root, "software-project-2.0.0.zip")
        buffer = io.StringIO()
        with contextlib.redirect_stdout(buffer):
            code = packager.main(["build", output, package])
        self.assertEqual(code, 0)
        with zipfile.ZipFile(output) as archive:
            names = archive.namelist()
        self.assertEqual({name.split("/")[0] for name in names}, {"software-project"})
        self.assertIn("software-project/SKILL.md", names)
        self.assertFalse(any("__pycache__" in name for name in names))
        with open(output, "rb") as handle:
            expected = hashlib.sha256(handle.read()).hexdigest()
        self.assertIn("SHA-256 " + expected, buffer.getvalue())
        with open(output + ".sha256", encoding="utf-8") as handle:
            self.assertEqual(handle.read(), "%s  software-project-2.0.0.zip\n" % expected)

    def test_build_is_reproducible(self):
        package = self.make_package()
        first = os.path.join(self.root, "a.zip")
        second = os.path.join(self.root, "b.zip")
        self.assertEqual(packager.build(package, first), packager.build(package, second))

    def test_main_check_reports_problems_and_usage(self):
        package = self.make_package(extra={"references/f01.md": "[x](gone.md)\n"})
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            self.assertEqual(packager.main(["check", package]), 1)
            self.assertEqual(packager.main([]), 2)
            self.assertEqual(packager.main(["build"]), 2)
            self.assertEqual(packager.main(["check", "a", "b"]), 2)
            self.assertEqual(packager.main(["check", os.path.join(self.root, "none")]), 2)
        self.assertIn("Package check failed: 1 problem(s)", out.getvalue())
        self.assertIn("Usage", err.getvalue())
        self.assertIn("Not a folder", err.getvalue())

    def test_build_output_inside_package_excluded_and_refused(self):
        package = self.make_package()
        inside = os.path.join(package, "release.zip")
        packager.build(package, inside)
        packager.build(package, inside)
        with zipfile.ZipFile(inside) as archive:
            names = archive.namelist()
        self.assertNotIn("software-project/release.zip", names)
        self.assertNotIn("software-project/release.zip.sha256", names)
        err = io.StringIO()
        with contextlib.redirect_stderr(err), contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(packager.main(["build", inside, package]), 2)
        self.assertIn("outside the package folder", err.getvalue())

    def test_main_check_default_package_passes(self):
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            self.assertEqual(packager.main(["check"]), 0)
        self.assertIn("Package check passed", out.getvalue())


if __name__ == "__main__":
    unittest.main()
