"""Shared helpers for the unit tests: load a script by path and build sample projects."""

import importlib.util
import os
import shutil
import tempfile
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SCRIPTS = os.path.join(ROOT, "software-project", "scripts")
TOOLS = os.path.join(ROOT, "tools")


def load(path, name):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class ProjectTestCase(unittest.TestCase):
    """Creates an empty temporary project folder for each test."""

    def setUp(self):
        self.root = tempfile.mkdtemp(prefix="sp-test-")

    def tearDown(self):
        shutil.rmtree(self.root, ignore_errors=True)

    def write(self, relative, content, binary=False):
        path = os.path.join(self.root, *relative.split("/"))
        os.makedirs(os.path.dirname(path), exist_ok=True)
        mode = "wb" if binary else "w"
        if binary:
            with open(path, mode) as handle:
                handle.write(content)
        else:
            with open(path, mode, encoding="utf-8", newline="\n") as handle:
                handle.write(content)
        return path


STORY_FILE = """# E01 — Booking

## US-01 — Book a free court

| Priority | Estimate | Depends on | Phase |
| --- | --- | --- | --- |
| Must — core value | 3 SP — one screen | — | F2 |

**As a** member, **I want** to book a free court, **so that** I can play.

```gherkin
Scenario: AC-01-01 Free court booked
  Given a free court
  When the member books it
  Then the booking is confirmed

Scenario: AC-01-02 Full court rejected
  Given a full court
  When the member books it
  Then the booking is rejected
```

## US-02 — Cancel a booking

- Epic: E01
- Priority: Should — reduces no-shows
- Estimate: 2 — one action
- Dependencies: US-01
- Status: ready

Scenario: AC-02-01 Cancel before the deadline
"""

REQUIREMENTS_FILE = """# Requirements

| ID | Actor | Input | Output | Error | Stories |
| --- | --- | --- | --- | --- | --- |
| FR-01 | member | court and slot | booking | slot taken | US-01 |

### IR-01 — Booking

- Meaning: a reserved slot
- Stories: US-01

| ID | Rule | Source |
| --- | --- | --- |
| BR-01 | One booking per slot (US-01) | minutes 01 |
"""
