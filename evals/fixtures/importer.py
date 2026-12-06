"""Original CLI provided to the assistant as the starting point for the exercise."""
import csv
import sqlite3
import sys


def import_deliveries(database, csv_path):
    with sqlite3.connect(database) as db, open(csv_path, newline="", encoding="utf-8") as source:
        db.execute("CREATE TABLE IF NOT EXISTS deliveries (account TEXT, delivery_id TEXT, cents INTEGER)")
        for row in csv.DictReader(source):
            db.execute("INSERT INTO deliveries VALUES (?, ?, ?)",
                       (row["account"], row["delivery_id"], int(row["cents"])))
            db.commit()


if __name__ == "__main__":
    import_deliveries(*sys.argv[1:])

