#!/usr/bin/env python3
"""Report traceability gaps in a project folder.

Usage: python -I check_traceability.py <project-path>

Reports, with file and line:
  - stories without acceptance criteria;
  - acceptance criteria not cited by any test or manual test case (only when
    tests exist);
  - requirements not linked to any story;
  - identifiers defined more than once;
  - relative Markdown links whose target does not exist.

Localized prefixes are equivalent: HU = US, PA = AC, RF = FR, RI = IR,
RN = BR, RNF = NFR. Files over 1 MB and files that are not UTF-8 text are
skipped and listed. The script only reads; it never writes.

Exit codes: 0 no problems, 1 problems found, 2 usage error.
Standard library only.
"""

import os
import re
import sys
from collections import defaultdict

MAX_BYTES = 1024 * 1024
SKIP_DIRS = {
    ".git", "node_modules", ".venv", "venv", "env", "dist", "build",
    "__pycache__", "coverage", "htmlcov", ".pytest_cache", ".idea", ".vscode",
    # Skills installed for an assistant, including this one, are not project records.
    ".claude", ".agents", ".agent", ".codex", ".cursor", ".gemini",
}
CODE_EXTENSIONS = {
    ".py", ".js", ".jsx", ".ts", ".tsx", ".mjs", ".cjs", ".java", ".kt",
    ".cs", ".go", ".rb", ".php", ".swift", ".rs", ".dart", ".feature",
    ".scala", ".c", ".cpp", ".h",
}
TEXT_EXTENSIONS = CODE_EXTENSIONS | {".md", ".txt", ".csv", ".yml", ".yaml"}

CANONICAL = {
    "US": "US", "HU": "US",
    "AC": "AC", "PA": "AC",
    "FR": "FR", "RF": "FR",
    "IR": "IR", "RI": "IR",
    "BR": "BR", "RN": "BR",
    "NFR": "NFR", "RNF": "NFR",
}
REQUIREMENT_KINDS = {"FR", "IR", "BR", "NFR"}

STORY_HEADING = re.compile(r"^#{1,6}\s+(US|HU)-(\d{2,3})\b")
AC_DEFINITION = re.compile(
    r"^\s*(?:(?:Scenario|Scenario Outline|Escenario|Esquema del escenario)\s*:\s*"
    r"|#{1,6}\s+)(AC|PA)-(\d{2,3})-(\d{2,3})\b"
)
REQ_TABLE_ROW = re.compile(r"^\s*\|\s*(NFR|RNF|FR|RF|IR|RI|BR|RN)-(\d{2,3})\s*\|")
REQ_HEADING = re.compile(r"^(#{1,6})\s+(NFR|RNF|FR|RF|IR|RI|BR|RN)-(\d{2,3})\b")
HEADING = re.compile(r"^(#{1,6})\s")
STORY_REF = re.compile(r"\b(US|HU)-(\d{2,3})\b")
REQ_REF = re.compile(r"\b(NFR|RNF|FR|RF|IR|RI|BR|RN)-(\d{2,3})\b")
AC_CITATION = re.compile(r"(?<![A-Za-z])(AC|PA)[-_]?(\d{2,3})[-_]?(\d{2,3})(?!\d)")
LINK = re.compile(r"\[[^\]]*\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)")
FENCE = re.compile(r"^\s*(`{3,}|~{3,})(.*)$")
GHERKIN_FENCES = {"gherkin", "feature", "cucumber"}
MANUAL_CASE = re.compile(r"^#{1,6}\s+(?:Manual test case|Caso de prueba manual)\b", re.IGNORECASE)


def canonical_id(prefix, *numbers):
    return "-".join([CANONICAL[prefix]] + [str(int(n)) for n in numbers])


def step_fence(fence, line):
    """Track code fences; return (open fence or None, whether the line opened or closed one).

    An open fence is (character, length, language). Only a run of the same character,
    at least as long and with no info string, closes it, so fences can nest examples.
    """
    match = FENCE.match(line)
    if not match:
        return fence, False
    run, info = match.group(1), match.group(2).strip()
    if fence is None:
        return (run[0], len(run), info.split()[0].lower() if info else ""), True
    if run[0] == fence[0] and len(run) >= fence[1] and not info:
        return None, True
    return fence, False


def display_id(prefix, *numbers):
    return "-".join([prefix] + list(numbers))


def is_test_file(relative_path):
    parts = relative_path.replace("\\", "/").lower().split("/")
    name = parts[-1]
    stem, extension = os.path.splitext(name)
    if extension not in CODE_EXTENSIONS:
        return False
    if any(part in ("test", "tests", "spec", "specs", "__tests__", "e2e") for part in parts[:-1]):
        return True
    return (
        stem.startswith("test_") or stem.endswith("_test") or stem.endswith("_tests")
        or stem.endswith(".test") or stem.endswith(".spec") or stem.startswith("test")
        or extension == ".feature"
    )


def collect_files(root):
    """Return (readable files as (relative path, lines), skipped files with reason)."""
    files, skipped = [], []
    for directory, subdirs, names in os.walk(root):
        subdirs[:] = sorted(d for d in subdirs if d not in SKIP_DIRS)
        for name in sorted(names):
            path = os.path.join(directory, name)
            relative = os.path.relpath(path, root).replace("\\", "/")
            if os.path.splitext(name)[1].lower() not in TEXT_EXTENSIONS:
                continue
            try:
                size = os.path.getsize(path)
            except OSError as error:
                skipped.append((relative, "unreadable: %s" % error.strerror))
                continue
            if size > MAX_BYTES:
                skipped.append((relative, "larger than 1 MB"))
                continue
            try:
                with open(path, "rb") as handle:
                    text = handle.read().decode("utf-8")
            except UnicodeDecodeError:
                skipped.append((relative, "not UTF-8 text"))
                continue
            except OSError as error:
                skipped.append((relative, "unreadable: %s" % error.strerror))
                continue
            files.append((relative, text.lstrip("﻿").splitlines()))
    return files, skipped


def analyse(root):
    """Return a report dict with problems, counts and skipped files."""
    files, skipped = collect_files(root)
    stories = {}            # canonical -> (display, file, line)
    criteria = {}           # canonical -> (display, file, line)
    requirements = {}       # canonical -> (display, file, line)
    linked_requirements = set()
    cited_criteria = set()
    duplicates = []
    broken_links = []
    test_files = 0

    def define(table, key, value):
        if key in table:
            first = table[key]
            duplicates.append((value[1], value[2], "%s defined again (first at %s:%d)"
                               % (value[0], first[1], first[2])))
        else:
            table[key] = value

    for relative, lines in files:
        extension = os.path.splitext(relative)[1].lower()
        if is_test_file(relative):
            test_files += 1
            for line in lines:
                for match in AC_CITATION.finditer(line):
                    cited_criteria.add(canonical_id(*match.groups()))
            continue
        if extension != ".md":
            continue
        if any(MANUAL_CASE.match(line) for line in lines):
            # A manual test case (F9 template) is evidence for the criteria it cites.
            test_files += 1
            for line in lines:
                for match in AC_CITATION.finditer(line):
                    cited_criteria.add(canonical_id(*match.groups()))

        fence = None  # (character, length, language) of the open code fence
        open_section = None  # (requirement key, heading level)
        open_story = None  # heading level of the story card being read
        for number, line in enumerate(lines, start=1):
            fence, delimiter = step_fence(fence, line)
            if delimiter:
                continue
            ac = AC_DEFINITION.match(line)
            if ac and (fence is None or fence[2] in GHERKIN_FENCES):
                # Criteria live in gherkin fences on story cards; other fences are examples.
                define(criteria, canonical_id(*ac.groups()),
                       (display_id(*ac.groups()), relative, number))
            if fence is not None:
                continue

            heading = HEADING.match(line)
            if heading and open_section and len(heading.group(1)) <= open_section[1]:
                open_section = None
            if heading and open_story and len(heading.group(1)) <= open_story:
                open_story = None

            story = STORY_HEADING.match(line)
            if story:
                define(stories, canonical_id(*story.groups()),
                       (display_id(*story.groups()), relative, number))
                open_story = len(HEADING.match(line).group(1))
            elif open_story and not REQ_TABLE_ROW.match(line) and not REQ_HEADING.match(line):
                # A requirement cited on a story card is linked to that story.
                for match in REQ_REF.finditer(line):
                    linked_requirements.add(canonical_id(*match.groups()))

            row = REQ_TABLE_ROW.match(line)
            if row:
                key = canonical_id(*row.groups())
                define(requirements, key, (display_id(*row.groups()), relative, number))
                if STORY_REF.search(line):
                    linked_requirements.add(key)
            req_heading = REQ_HEADING.match(line)
            if req_heading:
                level, prefix, digits = req_heading.groups()
                key = canonical_id(prefix, digits)
                define(requirements, key, (display_id(prefix, digits), relative, number))
                open_section = (key, len(level))
            elif open_section and STORY_REF.search(line):
                linked_requirements.add(open_section[0])

            if STORY_REF.search(line):
                for match in REQ_REF.finditer(line):
                    linked_requirements.add(canonical_id(*match.groups()))

            for match in LINK.finditer(line):
                target = match.group(1)
                if re.match(r"^[a-zA-Z][a-zA-Z0-9+.-]*:", target) or target.startswith("#"):
                    continue
                if "<" in target or ">" in target:
                    continue
                target_path = target.split("#", 1)[0].split("?", 1)[0]
                if not target_path:
                    continue
                base = os.path.dirname(os.path.join(root, relative))
                if target_path.startswith("/"):
                    resolved = os.path.join(root, target_path.lstrip("/"))
                else:
                    resolved = os.path.join(base, target_path)
                if not os.path.exists(resolved):
                    broken_links.append((relative, number, "broken link to %s" % target))

    problems = []
    story_numbers = {key.split("-", 1)[1] for key in stories}
    criteria_by_story = defaultdict(list)
    for key in criteria:
        criteria_by_story[key.split("-")[1]].append(key)
    for key, (display, relative, number) in sorted(stories.items(), key=lambda item: (item[1][1], item[1][2])):
        if not criteria_by_story.get(key.split("-", 1)[1]):
            problems.append((relative, number, "%s has no acceptance criteria" % display))
    for key, (display, relative, number) in sorted(criteria.items(), key=lambda item: (item[1][1], item[1][2])):
        if key.split("-")[1] not in story_numbers and stories:
            problems.append((relative, number, "%s belongs to no defined story" % display))
    if test_files:
        for key, (display, relative, number) in sorted(criteria.items(), key=lambda item: (item[1][1], item[1][2])):
            if key not in cited_criteria:
                problems.append((relative, number, "%s is not cited by any test" % display))
    for key, (display, relative, number) in sorted(requirements.items(), key=lambda item: (item[1][1], item[1][2])):
        if key not in linked_requirements:
            problems.append((relative, number, "%s is linked to no story" % display))
    problems.extend(duplicates)
    problems.extend(broken_links)
    problems.sort()

    return {
        "problems": problems,
        "skipped": skipped,
        "counts": {
            "files": len(files),
            "stories": len(stories),
            "criteria": len(criteria),
            "requirements": len(requirements),
            "test files": test_files,
            "cited criteria": len(cited_criteria & set(criteria)),
        },
    }


def format_report(report):
    lines = []
    for relative, number, message in report["problems"]:
        lines.append("%s:%d: %s" % (relative, number, message))
    if report["skipped"]:
        lines.append("")
        lines.append("Skipped files:")
        for relative, reason in report["skipped"]:
            lines.append("  %s (%s)" % (relative, reason))
    counts = report["counts"]
    lines.append("")
    lines.append(", ".join("%s: %d" % (name, value) for name, value in counts.items()))
    if not counts["test files"]:
        lines.append("No test files found: the check of criteria without tests was skipped.")
    lines.append("Problems: %d" % len(report["problems"]))
    return "\n".join(lines)


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    if len(argv) != 1 or argv[0] in ("-h", "--help"):
        print("Usage: python -I check_traceability.py <project-path>", file=sys.stderr)
        return 2
    root = argv[0]
    if not os.path.isdir(root):
        print("Not a folder: %s" % root, file=sys.stderr)
        return 2
    report = analyse(root)
    print(format_report(report))
    return 1 if report["problems"] else 0


if __name__ == "__main__":
    sys.exit(main())
