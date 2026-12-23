"""recheck.py - who is due for scheduled re-verification.

staff.csv: person,tier,last_verified
"""
import csv
import sys
from datetime import date

INTERVAL_DAYS = {"high": 180, "elevated": 365}

def due(rows, today):
    out = []
    for r in rows:
        limit = INTERVAL_DAYS.get(r["tier"])
        if limit and (today - date.fromisoformat(r["last_verified"])).days >= limit:
            out.append((r["person"], r["tier"]))
    return out

if __name__ == "__main__":
    with open(sys.argv[1], newline="") as f:
        for person, tier in due(list(csv.DictReader(f)), date.today()):
            print(f"{person} ({tier})")
