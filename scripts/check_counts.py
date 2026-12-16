#!/usr/bin/env python3
"""Independent recount of Dubai home sales around price lines (DLD open data).

Reads one or more DLD transaction files (CSV, optionally gzip, UTF-8 with BOM),
loads the needed columns into an in-memory SQLite database and applies, in SQL:

  1. trans_group_en = 'Sales'
  2. segment from procedure_name_en:
       'Sell' -> ready, 'Sell - Pre registration' -> offplan,
       'Delayed Sell' -> ready_delayed; any other procedure is dropped
  3. homes only: (property_type_en 'Unit' and property_sub_type_en in
     ('Flat', 'Stacked Townhouses')) or (property_type_en 'Villa' and
     property_usage_en 'Residential')
  4. date (first 10 characters of instance_date) on or after 2016-01-01 and
     actual_worth a number > 0
  5. repeated rows: rows equal on date, procedure_name_en, area_id,
     project_number, building_name_en, procedure_area, rooms_en,
     property_sub_type_en and actual_worth (raw text) count once
  6. multi-home deals: rows grouped by segment, date, project key
     (project_number; else 'B:' + building_name_en; else 'A:' + area_id),
     procedure_name_en and actual_worth (as a number); groups of 2+ rows are
     dropped entirely

Then counts sales per segment, period and price band and writes a CSV with
columns segment, period, band, sales. Text values are compared exactly as
they appear in the file (no trimming, case kept). Rows dropped at each step are
printed to standard output.

Usage:
    python3 check_counts.py FILE [FILE ...] --out counts.csv
"""

import argparse
import csv
import gzip
import io
import math
import re
import sqlite3
import sys

COLUMNS = [
    "trans_group_en", "procedure_name_en", "property_type_en",
    "property_sub_type_en", "property_usage_en", "instance_date",
    "area_id", "project_number", "building_name_en", "procedure_area",
    "rooms_en", "actual_worth",
]

SEGMENTS = [("ready", "Sell"), ("offplan", "Sell - Pre registration"),
            ("ready_delayed", "Delayed Sell")]

PERIODS = [("before", "2018-01-01", "2021-12-31"),
           ("between", "2022-01-01", "2022-09-30"),
           ("after", "2022-10-01", "2026-12-31")]

# name, low (inclusive), high (exclusive); None means "exactly low"
BANDS = [
    ("b2m_below5", 1900000, 2000000),
    ("b2m_above5", 2000000, 2100000),
    ("b2m_below2_5", 1950000, 2000000),
    ("b2m_above2_5", 2000000, 2050000),
    ("b2m_exact", 2000000, None),
    ("b1_5m_below5", 1420000, 1500000),
    ("b1_5m_above5", 1500000, 1580000),
    ("b3m_below5", 2850000, 3000000),
    ("b3m_above5", 3000000, 3150000),
]

DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")


def open_text(path):
    """Open a CSV file as text, unpacking gzip when needed; BOM is removed."""
    with open(path, "rb") as fh:
        magic = fh.read(2)
    if magic == b"\x1f\x8b":
        return io.TextIOWrapper(gzip.open(path, "rb"), encoding="utf-8-sig",
                                newline="")
    return open(path, encoding="utf-8-sig", newline="")


def parse_number(text):
    """Return text as a finite float, or None when it is not a number."""
    try:
        value = float(text)
    except (TypeError, ValueError):
        return None
    return value if math.isfinite(value) else None


def load(db, paths):
    """Create table raw and fill it with the needed columns of every file."""
    db.execute("CREATE TABLE raw (%s, day TEXT, worth REAL)"
               % ", ".join("%s TEXT" % c for c in COLUMNS))
    insert = "INSERT INTO raw VALUES (%s)" % ", ".join("?" * (len(COLUMNS) + 2))
    for path in paths:
        with open_text(path) as fh:
            reader = csv.DictReader(fh)
            missing = [c for c in COLUMNS if c not in reader.fieldnames]
            if missing:
                sys.exit("%s: missing columns %s" % (path, missing))
            batch = []
            for row in reader:
                values = [row[c] if row[c] is not None else "" for c in COLUMNS]
                day = row["instance_date"][:10]
                if not DATE_RE.match(day):
                    day = None
                values.append(day)
                values.append(parse_number(row["actual_worth"]))
                batch.append(values)
                if len(batch) >= 50000:
                    db.executemany(insert, batch)
                    batch = []
            db.executemany(insert, batch)


def count(db, table):
    return db.execute("SELECT COUNT(*) FROM %s" % table).fetchone()[0]


def run_steps(db):
    """Apply steps 1-6 as successive tables; return (step, kept, dropped)."""
    log = [("rows read", count(db, "raw"), 0)]

    def step(name, table, sql):
        db.execute("CREATE TABLE %s AS %s" % (table, sql))
        kept = count(db, table)
        log.append((name, kept, log[-1][1] - kept))

    db.execute("CREATE TABLE seg_map (procedure_name_en TEXT, segment TEXT)")
    db.executemany("INSERT INTO seg_map VALUES (?, ?)",
                   [(p, s) for s, p in SEGMENTS])

    step("1 trans_group_en = Sales", "s1",
         "SELECT * FROM raw WHERE trans_group_en = 'Sales'")
    step("2 sale procedure (segment)", "s2",
         "SELECT s1.*, m.segment FROM s1 "
         "JOIN seg_map m ON m.procedure_name_en = s1.procedure_name_en")
    step("3 homes only", "s3",
         "SELECT * FROM s2 WHERE "
         "(property_type_en = 'Unit' AND property_sub_type_en IN "
         "('Flat', 'Stacked Townhouses')) OR "
         "(property_type_en = 'Villa' AND property_usage_en = 'Residential')")
    step("4a date on/after 2016-01-01", "s4a",
         "SELECT * FROM s3 WHERE day IS NOT NULL AND day >= '2016-01-01'")
    step("4b actual_worth number > 0", "s4",
         "SELECT * FROM s4a WHERE worth IS NOT NULL AND worth > 0")
    step("5 repeated rows", "s5",
         "SELECT * FROM s4 WHERE rowid IN ("
         " SELECT MIN(rowid) FROM s4 GROUP BY day, procedure_name_en,"
         " area_id, project_number, building_name_en, procedure_area,"
         " rooms_en, property_sub_type_en, actual_worth)")
    db.execute("ALTER TABLE s5 ADD COLUMN project_key TEXT")
    db.execute("UPDATE s5 SET project_key = CASE "
               "WHEN project_number <> '' THEN project_number "
               "WHEN building_name_en <> '' THEN 'B:' || building_name_en "
               "ELSE 'A:' || area_id END")
    step("6 multi-home deals", "kept",
         "SELECT s5.* FROM s5 JOIN ("
         " SELECT segment, day, project_key, procedure_name_en, worth"
         " FROM s5 GROUP BY segment, day, project_key, procedure_name_en,"
         " worth HAVING COUNT(*) = 1) g"
         " USING (segment, day, project_key, procedure_name_en, worth)")
    return log


def band_counts(db):
    """Return rows (segment, period, band, sales) for every combination."""
    db.execute("CREATE TABLE periods (period TEXT, p_from TEXT, p_to TEXT, ord INT)")
    db.executemany("INSERT INTO periods VALUES (?, ?, ?, ?)",
                   [(p, a, b, i) for i, (p, a, b) in enumerate(PERIODS)])
    db.execute("CREATE TABLE bands (band TEXT, lo REAL, hi REAL, exact INT, ord INT)")
    rows = [(n, lo, hi if hi is not None else lo, 1 if hi is None else 0, i)
            for i, (n, lo, hi) in enumerate(BANDS)]
    rows.append(("total", None, None, 0, len(BANDS)))
    db.executemany("INSERT INTO bands VALUES (?, ?, ?, ?, ?)", rows)
    db.execute("CREATE TABLE segs (segment TEXT, ord INT)")
    db.executemany("INSERT INTO segs VALUES (?, ?)",
                   [(s, i) for i, (s, _) in enumerate(SEGMENTS)])
    return db.execute("""
        SELECT s.segment, p.period, b.band,
               (SELECT COUNT(*) FROM kept k
                 WHERE k.segment = s.segment
                   AND k.day BETWEEN p.p_from AND p.p_to
                   AND (b.lo IS NULL
                        OR (b.exact = 1 AND k.worth = b.lo)
                        OR (b.exact = 0 AND k.worth >= b.lo AND k.worth < b.hi)))
        FROM segs s CROSS JOIN periods p CROSS JOIN bands b
        ORDER BY s.ord, p.ord, b.ord
    """).fetchall()


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("files", nargs="+", help="DLD transaction CSV files (.csv or .csv.gz)")
    ap.add_argument("--out", required=True, help="output CSV path")
    args = ap.parse_args()

    db = sqlite3.connect(":memory:")
    load(db, args.files)
    log = run_steps(db)
    print("%-32s %10s %10s" % ("step", "kept", "dropped"))
    for name, kept, dropped in log:
        print("%-32s %10d %10d" % (name, kept, dropped))

    result = band_counts(db)
    with open(args.out, "w", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["segment", "period", "band", "sales"])
        w.writerows(result)
    print("wrote %d rows to %s" % (len(result), args.out))


if __name__ == "__main__":
    main()
