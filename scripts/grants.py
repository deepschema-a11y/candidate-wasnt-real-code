"""grants.py - access grants to outsiders with no end date or a past one.

grants.csv: person,type,resource,expires
"""
import csv
import sys
from datetime import date

def bad_grants(rows, today):
    out = []
    for r in rows:
        if r["type"] not in ("freelancer", "contractor"):
            continue
        if not r["expires"]:
            out.append((r["person"], r["resource"], "no end date"))
        elif date.fromisoformat(r["expires"]) < today:
            out.append((r["person"], r["resource"], "expired"))
    return out

if __name__ == "__main__":
    with open(sys.argv[1], newline="") as f:
        for row in bad_grants(csv.DictReader(f), date.today()):
            print(*row, sep=" | ")
