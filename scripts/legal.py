"""legal.py - obligations with a review date that has passed.

register.csv: area,place,obligation,review_by
"""
import csv
import sys
from datetime import date

def stale(rows, today):
    return [(r["place"], r["area"], r["obligation"]) for r in rows
            if date.fromisoformat(r["review_by"]) < today]

if __name__ == "__main__":
    with open(sys.argv[1], newline="") as f:
        for row in stale(csv.DictReader(f), date.today()):
            print(" / ".join(row))
