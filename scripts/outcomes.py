"""outcomes.py - how often concerns are confirmed, by the rule that raised them.

outcomes.csv: rule,outcome   (confirmed, cleared, open)
"""
import csv
import sys
from collections import defaultdict

def precision(rows):
    tally = defaultdict(lambda: [0, 0])
    for r in rows:
        if r["outcome"] in ("confirmed", "cleared"):
            tally[r["rule"]][0] += r["outcome"] == "confirmed"
            tally[r["rule"]][1] += 1
    return {rule: (c, n) for rule, (c, n) in tally.items()}

if __name__ == "__main__":
    with open(sys.argv[1], newline="") as f:
        for rule, (c, n) in precision(csv.DictReader(f)).items():
            print(f"{rule}: {c} confirmed of {n} closed")
