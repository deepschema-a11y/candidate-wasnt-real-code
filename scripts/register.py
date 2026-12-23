"""register.py - orders gaps: high harm and low effort first.

gaps.csv: gap,harm,effort,owner   (harm and effort 1 to 5)
"""
import csv
import sys

def ordered(rows):
    return sorted(rows, key=lambda r: (-int(r["harm"]), int(r["effort"]), r["gap"]))

if __name__ == "__main__":
    with open(sys.argv[1], newline="") as f:
        for r in ordered(list(csv.DictReader(f))):
            print(f"{r['harm']}/{r['effort']}  {r['gap']}  ({r['owner'] or 'no owner'})")
