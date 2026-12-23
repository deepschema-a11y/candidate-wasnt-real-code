"""shared_accounts.py - one bank account receiving pay for several people.

pay.csv: employee,account_hash
"""
import csv
import sys
from collections import defaultdict

def shared(rows):
    by = defaultdict(set)
    for r in rows:
        by[r["account_hash"]].add(r["employee"])
    return [sorted(v) for v in by.values() if len(v) > 1]

if __name__ == "__main__":
    with open(sys.argv[1], newline="") as f:
        for people in shared(csv.DictReader(f)):
            print("same account:", ", ".join(people))
