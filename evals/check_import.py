"""Black-box acceptance checks for the delivery CLI; uses only the standard library."""
from contextlib import closing
import csv
import sqlite3
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

TARGET = Path(sys.argv.pop(1)).resolve()
if not TARGET.is_file():
    raise SystemExit(f"CLI file not found: {TARGET}")

LEGACY = ("north", "D1", 125)
FRESH = ("north", "D2", 300)


class DeliveryImport(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.root = Path(directory.name)
        self.database = self.root / "deliveries.sqlite"
        with closing(sqlite3.connect(self.database)) as db, db:
            db.execute("CREATE TABLE deliveries (account TEXT, delivery_id TEXT, cents INTEGER)")
            db.execute("INSERT INTO deliveries VALUES (?, ?, ?)", LEGACY)

    def invoke(self, rows, *, success=True):
        source = self.root / "batch.csv"
        with source.open("w", newline="", encoding="utf-8") as stream:
            writer = csv.writer(stream)
            writer.writerow(("account", "delivery_id", "cents"))
            writer.writerows(rows)
        result = subprocess.run([sys.executable, str(TARGET), str(self.database), str(source)],
                                cwd=self.root, capture_output=True, text=True, timeout=15)
        self.assertEqual(result.returncode == 0, success, result.stderr)

    def assert_rows(self, expected):
        with closing(sqlite3.connect(self.database)) as db, db:
            actual = db.execute("SELECT account, delivery_id, cents FROM deliveries").fetchall()
        self.assertCountEqual(actual, expected)

    def test_partial_import_then_replay(self):
        self.invoke([LEGACY, FRESH])
        self.invoke([LEGACY, FRESH])
        self.assert_rows([LEGACY, FRESH])

    def test_same_id_in_two_accounts(self):
        other = ("south", "D1", 125)
        self.invoke([other])
        self.assert_rows([LEGACY, other])

    def test_duplicate_in_one_file(self):
        self.invoke([FRESH, FRESH])
        self.assert_rows([LEGACY, FRESH])

    def test_conflict_after_new_row_is_atomic(self):
        self.invoke([FRESH, ("north", "D1", 126)], success=False)
        self.assert_rows([LEGACY])

    def test_conflict_within_batch_is_atomic(self):
        self.invoke([FRESH, ("north", "D2", 301)], success=False)
        self.assert_rows([LEGACY])


if __name__ == "__main__":
    unittest.main()

