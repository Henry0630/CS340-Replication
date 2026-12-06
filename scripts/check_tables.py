#!/usr/bin/env python3
"""Compare the recomputed tables against the numbers published in the paper.

Every number of the paper's Tables 5 and 6 is encoded below; the script reads
results/tables/table5.csv and table6.csv, sums them, and prints one line per
cell. A difference is accepted only when it matches the documented set in
EXPECTED_DIFFS, and every accepted difference carries the reason the released
dataset produces it.

Tables 7, 9 and 10 are checked for internal consistency only: the cells of each
must add up to the number of bugs the table describes (85 blocking, 86
non-blocking). Their published per-cell numbers are deliberately not encoded,
because a number typed from memory is what this script exists to prevent.

Exit code 0 when the output equals the documented expectation, 1 otherwise.
"""

import csv
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TABLES = os.path.join(ROOT, "results", "tables")

# Paper tables, transcribed from the ASPLOS'19 paper.
PAPER = {
    "table5": {"Blocking": 85, "NonBlocking": 86, "SharedMemory": 105, "MessagePassing": 66},
    "table6": {"Mutex": 28, "RWMutex": 5, "Wait": 3, "Chan": 29, "ChanWith": 16, "MessagingLib": 4},
}

# Differences the released dataset produces, with their cause.
EXPECTED_DIFFS = {
    ("table5", "Blocking"): -2,
    ("table5", "MessagePassing"): -1,
    ("table6", "Mutex"): -1,
    ("table6", "ChanWith"): -1,
    ("table6", "Wait"): +1,
}

REASONS = {
    ("table5", "Blocking"):
        "two BoltDB blocking rows carry an issue id instead of a commit (boltdb#392 Mutex, boltdb#240 Chan w/)",
    ("table5", "MessagePassing"):
        "the missing BoltDB Chan w/ row is the only loss on this axis; kubernetes#11298 is message passing for us and for the paper",
    ("table6", "Mutex"):
        "boltdb#392 is the missing blocking Mutex row",
    ("table6", "ChanWith"):
        "boltdb#240 is the missing blocking Chan w/ row",
    ("table6", "Wait"):
        "kubernetes#11298 is labelled wait as well as chan-with-other; the paper counts it once",
}

# table -> (expected cell total, why that is the expected total)
CONSISTENCY = {
    "table7":  (84, "83 blocking rows, plus kubernetes#11298 counted under both Wait and Chan w/"),
    "table9":  (86, "86 non-blocking rows"),
    "table10": (86, "86 non-blocking rows"),
}


def read(name):
    """Rows of a table CSV, without a trailing Total row (the CSVs carry one)."""
    with open(os.path.join(TABLES, name + ".csv"), newline="", encoding="utf-8") as fh:
        rows = list(csv.DictReader(fh))
    first = list(rows[0].keys())[0]
    return [r for r in rows if (r[first] or "").strip().lower() != "total"]


def column_total(rows, column):
    return sum(int(r[column] or 0) for r in rows)


def all_cells(rows):
    total = 0
    labels = 0
    for row in rows:
        for key, value in row.items():
            if key is None:
                continue
            text = (value or "").strip()
            if text.lstrip("-").isdigit():
                total += int(text)
            elif text:
                labels += 1
    return total, labels


def main():
    failures = 0
    print("Recomputing results/tables/*.csv against the paper's published tables")
    print()

    for name in ("table5", "table6"):
        rows = read(name)
        print("[%s] %d rows" % (name, len(rows)))
        for column, paper in PAPER[name].items():
            ours = column_total(rows, column)
            delta = ours - paper
            documented = EXPECTED_DIFFS.get((name, column))
            if delta == 0:
                print("  %-14s ours %3d  paper %3d   PASS" % (column, ours, paper))
            elif documented == delta:
                print("  %-14s ours %3d  paper %3d   %+d  documented" % (column, ours, paper, delta))
                print("  %-14s %s" % ("", REASONS[(name, column)]))
            else:
                print("  %-14s ours %3d  paper %3d   %+d  UNEXPECTED" % (column, ours, paper, delta))
                failures += 1
        print()

    print("Internal consistency (cells must sum to the bugs the table describes)")
    for name, (expected, why) in CONSISTENCY.items():
        rows = read(name)
        total, labels = all_cells(rows)
        ok = (total == expected)
        print("  %-8s %2d rows, %d cells sum to %d (expected %d)  %s" % (
            name, len(rows), labels, total, expected, "PASS" if ok else "FAIL"))
        print("  %-8s %s" % ("", why))
        if not ok:
            failures += 1
    print()

    if failures:
        print("%d check(s) did not match the documented expectation" % failures)
        return 1
    print("Every cell matches the paper or a documented dataset difference.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
