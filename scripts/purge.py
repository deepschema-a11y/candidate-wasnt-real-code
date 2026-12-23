"""purge.py - records past their keep period.

records.csv: id,kind,created
"""
import csv
import sys
from datetime import date

KEEP_DAYS = {"document_image": 30, "interview_note": 365, "monitoring": 180}

def expired(rows, today):
    return [r["id"] for r in rows
            if r["kind"] in KEEP_DAYS
            and (today - date.fromisoformat(r["created"])).days > KEEP_DAYS[r["kind"]]]

if __name__ == "__main__":
    with open(sys.argv[1], newline="") as f:
        print("\n".join(expired(list(csv.DictReader(f)), date.today())))
