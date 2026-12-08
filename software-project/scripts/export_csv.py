#!/usr/bin/env python3
"""Export the backlog and sprint tasks of a project folder to CSV.

Usage: python -I export_csv.py <project-path> <output.csv>

One row per story and per task with the columns:
ID, Title, Type, Epic, Priority, Estimate, Sprint, State, Dependencies, Criteria

Stories are Markdown headings "## US-07 — Title" (or HU-07). Their fields come
from "- Field: value" bullets or from a one-row table right after the heading
(Priority, Estimate, Depends on, Status, Epic, Sprint; Spanish labels also
work). Criteria are the "Scenario: AC-07-01 Title" lines of the story. Sprints
and tasks come from sprint plans: a file named sprint-NN.md or with a
"# Sprint NN" title, whose table rows start with a story or task ID
(US-07-T1).

Cells that a spreadsheet would run as formulas (starting with =, +, -, @,
tab or carriage return) get a leading apostrophe. Files over 1 MB and files
that are not UTF-8 text are skipped and listed. The script writes only the
output file. Exit codes: 0 written, 2 usage error. Standard library only.
"""

import csv
import os
import re
import sys

MAX_BYTES = 1024 * 1024
SKIP_DIRS = {
    ".git", "node_modules", ".venv", "venv", "env", "dist", "build",
    "__pycache__", "coverage", "htmlcov", ".pytest_cache",
    ".claude", ".agents", ".agent", ".codex", ".cursor", ".gemini",
}
COLUMNS = ["ID", "Title", "Type", "Epic", "Priority", "Estimate", "Sprint",
           "State", "Dependencies", "Criteria"]
FORMULA_START = ("=", "+", "-", "@", "\t", "\r")

STORY_HEADING = re.compile(r"^(#{1,6})\s+((?:US|HU)-\d{2,3})\b\s*[—–:-]?\s*(.*)$")
EPIC_HEADING = re.compile(r"^#\s+(E-?\d{1,3})\b")
SPRINT_TITLE = re.compile(r"^#\s+Sprint\s+(\d+)", re.IGNORECASE)
SPRINT_FILE = re.compile(r"sprint[-_ ]?(\d+)", re.IGNORECASE)
CRITERION = re.compile(
    r"^\s*(?:Scenario|Scenario Outline|Escenario|Esquema del escenario)\s*:\s*"
    r"((?:AC|PA)-\d{2,3}-\d{2,3})\s*(.*)$"
)
FENCE = re.compile(r"^\s*(`{3,}|~{3,})(.*)$")
GHERKIN_FENCES = {"gherkin", "feature", "cucumber"}
BULLET_FIELD = re.compile(r"^\s*[-*]\s+\**([A-Za-zÁÉÍÓÚáéíóúñÑ ]+?)\**\s*:\s*(.+)$")
TABLE_ROW = re.compile(r"^\s*\|(.+)\|\s*$")
SEPARATOR_ROW = re.compile(r"^\s*\|?\s*:?-{3,}")
STORY_ID = re.compile(r"\b(?:US|HU)-\d{2,3}\b")
TASK_ID = re.compile(r"^((?:US|HU)-\d{2,3})-T\d+$")

FIELD_ALIASES = {
    "priority": "Priority", "prioridad": "Priority",
    "estimate": "Estimate", "estimation": "Estimate", "estimación": "Estimate",
    "estimacion": "Estimate",
    "depends on": "Dependencies", "dependencies": "Dependencies",
    "dependencias": "Dependencies", "depende de": "Dependencies",
    "status": "State", "state": "State", "estado": "State",
    "epic": "Epic", "épica": "Epic", "epica": "Epic",
    "sprint": "Sprint",
}


def neutralize(value):
    """Return a cell value that a spreadsheet will not evaluate as a formula."""
    value = "" if value is None else str(value)
    if value.startswith(FORMULA_START):
        return "'" + value
    return value


def first_token(value):
    """'Must — reason' -> 'Must'; '3 SP — rationale' -> '3'."""
    value = value.strip()
    head = re.split(r"\s+[—–]\s+|\s+-\s+", value, maxsplit=1)[0].strip()
    number = re.match(r"^(\d+(?:[.,]\d+)?)", head)
    if number:
        return number.group(1)
    return head


def split_cells(line):
    match = TABLE_ROW.match(line)
    if not match:
        return None
    return [cell.strip() for cell in match.group(1).split("|")]


def read_markdown_files(root):
    files, skipped = [], []
    for directory, subdirs, names in os.walk(root):
        subdirs[:] = sorted(d for d in subdirs if d not in SKIP_DIRS)
        for name in sorted(names):
            if not name.lower().endswith(".md"):
                continue
            path = os.path.join(directory, name)
            relative = os.path.relpath(path, root).replace("\\", "/")
            try:
                if os.path.getsize(path) > MAX_BYTES:
                    skipped.append((relative, "larger than 1 MB"))
                    continue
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


def add_criterion(story, match):
    text = match.group(1)
    if match.group(2).strip():
        text += " " + match.group(2).strip()
    story["Criteria"].append(text)


def parse_stories(relative, lines):
    """Return the stories defined in one file as dicts."""
    stories = []
    epic = ""
    current = None
    table_header = None
    fence = None  # (character, length, language) of the open code fence
    for line in lines:
        fence, delimiter = step_fence(fence, line)
        if delimiter:
            continue
        if fence is not None:
            # Criteria live in gherkin fences on story cards; other fences are examples.
            criterion = CRITERION.match(line) if fence[2] in GHERKIN_FENCES else None
            if criterion and current is not None:
                add_criterion(current, criterion)
            continue
        epic_match = EPIC_HEADING.match(line)
        if epic_match:
            epic = epic_match.group(1)
        heading = STORY_HEADING.match(line)
        if heading:
            current = {
                "ID": heading.group(2), "Title": heading.group(3).strip(),
                "Type": "story", "Epic": epic, "Priority": "", "Estimate": "",
                "Sprint": "", "State": "", "Dependencies": "", "Criteria": [],
                "level": len(heading.group(1)), "source": relative,
            }
            stories.append(current)
            table_header = None
            continue
        if current is None:
            continue
        if re.match(r"^#{1,6}\s", line) and len(re.match(r"^(#+)", line).group(1)) <= current["level"]:
            current = None
            continue
        criterion = CRITERION.match(line)
        if criterion:
            add_criterion(current, criterion)
            continue
        bullet = BULLET_FIELD.match(line)
        if bullet:
            field = FIELD_ALIASES.get(bullet.group(1).strip().lower())
            if field:
                set_field(current, field, bullet.group(2))
            continue
        cells = split_cells(line)
        if cells is None:
            table_header = None
            continue
        if SEPARATOR_ROW.match(line):
            continue
        if table_header is None:
            table_header = [FIELD_ALIASES.get(cell.lower()) for cell in cells]
            continue
        for field, value in zip(table_header, cells):
            if field:
                set_field(current, field, value)
        table_header = None
    return stories


def set_field(story, field, value):
    value = value.strip()
    if field in ("Priority", "Estimate"):
        story[field] = first_token(value)
    elif field == "Dependencies":
        story[field] = " ".join(STORY_ID.findall(value))
    elif field == "Epic":
        story[field] = first_token(value)
    else:
        story[field] = value


def parse_sprint(relative, lines):
    """Return (sprint number, story IDs selected, task dicts) or None."""
    number = None
    for line in lines[:5]:
        title = SPRINT_TITLE.match(line)
        if title:
            number = title.group(1)
            break
    if number is None:
        name_match = SPRINT_FILE.search(os.path.basename(relative))
        if not name_match:
            return None
        number = name_match.group(1)
    selected, tasks = [], []
    header = None
    for line in lines:
        cells = split_cells(line)
        if cells is None:
            header = None
            continue
        if SEPARATOR_ROW.match(line):
            continue
        if header is None and not re.match(r"^(?:US|HU)-\d", cells[0]):
            header = [cell.lower() for cell in cells]
            continue
        first = cells[0]
        task = TASK_ID.match(first)
        if task:
            row = dict(zip(header or [], cells))
            tasks.append({
                "ID": first, "Title": row.get("description", cells[2] if len(cells) > 2 else ""),
                "Type": "task", "Epic": "", "Priority": "", "Estimate": row.get("estimate", ""),
                "Sprint": number, "State": row.get("state", row.get("estado", "")),
                "Dependencies": task.group(1), "Criteria": [],
            })
        elif re.match(r"^(?:US|HU)-\d{2,3}$", first):
            selected.append(first)
    return number, selected, tasks


def build_rows(root):
    files, skipped = read_markdown_files(root)
    stories, warnings, order = {}, [], []
    sprints = []
    for relative, lines in files:
        for story in parse_stories(relative, lines):
            if story["ID"] in stories:
                warnings.append("%s: %s already read from %s; this copy is ignored"
                                % (relative, story["ID"], stories[story["ID"]]["source"]))
                continue
            stories[story["ID"]] = story
            order.append(story["ID"])
        sprint = parse_sprint(relative, lines)
        if sprint:
            sprints.append(sprint)

    task_rows = []
    for number, selected, tasks in sprints:
        for story_id in selected:
            if story_id in stories and not stories[story_id]["Sprint"]:
                stories[story_id]["Sprint"] = number
        for task in tasks:
            parent = stories.get(task["Dependencies"])
            if parent:
                task["Epic"] = parent["Epic"]
            task_rows.append(task)

    rows = []
    for story_id in order:
        story = stories[story_id]
        rows.append(story)
        rows.extend(task for task in task_rows if task["Dependencies"] == story_id)
    known = set(order)
    rows.extend(task for task in task_rows if task["Dependencies"] not in known)
    return rows, skipped, warnings


def write_csv(rows, output):
    with open(output, "w", encoding="utf-8-sig", newline="") as handle:
        writer = csv.writer(handle, quoting=csv.QUOTE_MINIMAL)
        writer.writerow(COLUMNS)
        for row in rows:
            values = []
            for column in COLUMNS:
                value = row.get(column, "")
                if column == "Criteria":
                    value = "; ".join(value)
                values.append(neutralize(value))
            writer.writerow(values)


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    if len(argv) != 2 or argv[0] in ("-h", "--help"):
        print("Usage: python -I export_csv.py <project-path> <output.csv>", file=sys.stderr)
        return 2
    root, output = argv
    if not os.path.isdir(root):
        print("Not a folder: %s" % root, file=sys.stderr)
        return 2
    if os.path.isdir(output):
        print("The output must be a file path, not a folder: %s" % output, file=sys.stderr)
        return 2
    rows, skipped, warnings = build_rows(root)
    write_csv(rows, output)
    for warning in warnings:
        print("Warning: " + warning)
    for relative, reason in skipped:
        print("Skipped: %s (%s)" % (relative, reason))
    stories = sum(1 for row in rows if row["Type"] == "story")
    print("Wrote %s: %d stories, %d tasks" % (output, stories, len(rows) - stories))
    return 0


if __name__ == "__main__":
    sys.exit(main())
