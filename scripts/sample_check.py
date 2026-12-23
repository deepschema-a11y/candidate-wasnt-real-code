"""sample_check.py - hires whose access began before checks finished.

hires.csv: id,verified_on,access_on   (ISO dates, verified may be empty)
"""
import csv
import sys

def early_access(rows):
    return [r["id"] for r in rows
            if not r["verified_on"] or r["verified_on"] > r["access_on"]]

if __name__ == "__main__":
    with open(sys.argv[1], newline="") as f:
        print("\n".join(early_access(csv.DictReader(f))))
