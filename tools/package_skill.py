#!/usr/bin/env python3
"""Check the skill package and optionally build the release zip.

Usage:
  python -I tools/package_skill.py check [<package-folder>]
  python -I tools/package_skill.py build <output.zip> [<package-folder>]

Checks (US-125, NFR-04, NFR-18, ADR-0003):
  - SKILL.md exists, has front matter with name and description, and is
    under 500 lines;
  - the description is at most 1024 characters and the name matches the
    folder;
  - every relative Markdown link inside the package resolves;
  - helper scripts import only the Python standard library.

Build writes a zip whose only top-level folder is the package folder, then
prints its SHA-256 checksum and writes it next to the zip as <zip>.sha256.
Exit codes: 0 valid, 1 problems found, 2 usage error.
"""

import ast
import hashlib
import os
import re
import sys
import zipfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DEFAULT_PACKAGE = os.path.join(ROOT, "software-project")
MAX_SKILL_LINES = 500
MAX_DESCRIPTION = 1024
LINK = re.compile(r"\[[^\]]*\]\(([^)\s]+)\)")
EXCLUDED_NAMES = {"__pycache__", ".DS_Store", "Thumbs.db"}


def read_front_matter(text):
    """Return the front matter as a dict of top-level keys, or None."""
    if not text.startswith("---\n"):
        return None
    end = text.find("\n---", 4)
    if end == -1:
        return None
    fields = {}
    for line in text[4:end].splitlines():
        match = re.match(r"^([A-Za-z_-]+):\s*(.*)$", line)
        if match:
            fields[match.group(1)] = match.group(2).strip()
    return fields


def package_files(package):
    for directory, subdirs, names in os.walk(package):
        subdirs[:] = sorted(d for d in subdirs if d not in EXCLUDED_NAMES)
        for name in sorted(names):
            if name in EXCLUDED_NAMES or name.endswith(".pyc"):
                continue
            yield os.path.join(directory, name)


def stdlib_modules():
    names = set(getattr(sys, "stdlib_module_names", ()))
    names.update(sys.builtin_module_names)
    return names


def check(package):
    """Return a list of problems found in the package folder."""
    problems = []
    skill = os.path.join(package, "SKILL.md")
    if not os.path.isfile(skill):
        return ["SKILL.md is missing"]
    with open(skill, encoding="utf-8") as handle:
        text = handle.read().replace("\r\n", "\n")
    lines = text.count("\n") + (0 if text.endswith("\n") else 1)
    if lines >= MAX_SKILL_LINES:
        problems.append("SKILL.md has %d lines; the limit is under %d" % (lines, MAX_SKILL_LINES))
    fields = read_front_matter(text)
    if fields is None:
        problems.append("SKILL.md has no front matter")
    else:
        name = fields.get("name", "")
        description = fields.get("description", "")
        if not name:
            problems.append("front matter has no name")
        elif name != os.path.basename(os.path.normpath(package)):
            problems.append("name %r does not match the folder name" % name)
        if not description:
            problems.append("front matter has no description")
        elif len(description) > MAX_DESCRIPTION:
            problems.append("description has %d characters; the limit is %d"
                            % (len(description), MAX_DESCRIPTION))

    allowed = stdlib_modules()
    for path in package_files(package):
        relative = os.path.relpath(path, package).replace("\\", "/")
        if path.endswith(".md"):
            with open(path, encoding="utf-8") as handle:
                for number, line in enumerate(handle, start=1):
                    for match in LINK.finditer(line):
                        target = match.group(1).split("#", 1)[0]
                        if (not target or re.match(r"^[a-zA-Z][a-zA-Z0-9+.-]*:", target)
                                or "<" in target):
                            continue
                        if relative.startswith("assets/"):
                            # Template links point into the user's future project.
                            continue
                        if not os.path.exists(os.path.join(os.path.dirname(path), target)):
                            problems.append("%s:%d: missing file %s" % (relative, number, target))
        elif path.endswith(".py"):
            with open(path, encoding="utf-8") as handle:
                tree = ast.parse(handle.read(), filename=relative)
            for node in ast.walk(tree):
                if isinstance(node, ast.Import):
                    modules = [alias.name for alias in node.names]
                elif isinstance(node, ast.ImportFrom) and node.level == 0 and node.module:
                    modules = [node.module]
                else:
                    continue
                for module in modules:
                    if module.split(".")[0] not in allowed:
                        problems.append("%s:%d: imports %s, which is not in the standard library"
                                        % (relative, node.lineno, module))
    return problems


def is_inside(path, folder):
    path, folder = os.path.abspath(path), os.path.abspath(folder)
    try:
        return os.path.commonpath([path, folder]) == folder
    except ValueError:
        # Different Windows drives: the path cannot be inside the folder.
        return False


def sha256_of(path):
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        for block in iter(lambda: handle.read(65536), b""):
            digest.update(block)
    return digest.hexdigest()


def build(package, output):
    """Write the zip with one top-level folder and return its SHA-256."""
    top = os.path.basename(os.path.normpath(package))
    excluded = {os.path.abspath(output), os.path.abspath(output + ".sha256")}
    with zipfile.ZipFile(output, "w", zipfile.ZIP_DEFLATED) as archive:
        for path in package_files(package):
            if os.path.abspath(path) in excluded:
                continue
            relative = os.path.relpath(path, package).replace("\\", "/")
            info = zipfile.ZipInfo(top + "/" + relative, date_time=(2026, 1, 1, 0, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o644 << 16
            with open(path, "rb") as handle:
                data = handle.read()
            if path.endswith((".md", ".py", ".txt", ".yml")):
                data = data.replace(b"\r\n", b"\n")
            archive.writestr(info, data)
    checksum = sha256_of(output)
    with open(output + ".sha256", "w", encoding="utf-8", newline="\n") as handle:
        handle.write("%s  %s\n" % (checksum, os.path.basename(output)))
    return checksum


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    if not argv or argv[0] not in ("check", "build"):
        print("Usage: package_skill.py check [<package>] | build <output.zip> [<package>]",
              file=sys.stderr)
        return 2
    if argv[0] == "build":
        if len(argv) not in (2, 3):
            print("Usage: package_skill.py build <output.zip> [<package>]", file=sys.stderr)
            return 2
        output = argv[1]
        package = argv[2] if len(argv) == 3 else DEFAULT_PACKAGE
    else:
        if len(argv) > 2:
            print("Usage: package_skill.py check [<package>]", file=sys.stderr)
            return 2
        output = None
        package = argv[1] if len(argv) == 2 else DEFAULT_PACKAGE
    if not os.path.isdir(package):
        print("Not a folder: %s" % package, file=sys.stderr)
        return 2
    if output and is_inside(output, package):
        print("The zip must be written outside the package folder: %s" % output, file=sys.stderr)
        return 2
    problems = check(package)
    for problem in problems:
        print(problem)
    if problems:
        print("Package check failed: %d problem(s)" % len(problems))
        return 1
    print("Package check passed")
    if output:
        checksum = build(package, output)
        print("Wrote %s" % output)
        print("SHA-256 %s" % checksum)
    return 0


if __name__ == "__main__":
    sys.exit(main())
