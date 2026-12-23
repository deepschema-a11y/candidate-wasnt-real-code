"""funnel.py - counts concerns and confirmed cases by hiring stage.

cases.csv: id,stage,concern,confirmed   (yes/no in the last two)
"""
import csv
import sys
from collections import Counter

def funnel(rows):
    seen, flagged, confirmed = Counter(), Counter(), Counter()
    for r in rows:
        seen[r["stage"]] += 1
        flagged[r["stage"]] += r["concern"] == "yes"
        confirmed[r["stage"]] += r["confirmed"] == "yes"
    return {s: (seen[s], flagged[s], confirmed[s]) for s in seen}

if __name__ == "__main__":
    with open(sys.argv[1], newline="") as f:
        for stage, (n, flag, conf) in funnel(csv.DictReader(f)).items():
            print(f"{stage:<12} seen {n:>5}  concern {flag:>4}  confirmed {conf:>3}")
