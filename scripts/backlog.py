"""backlog.py - order for verifying existing staff: highest access first.

staff.csv: person,tier,verified
"""
import csv
import sys

ORDER = {"high": 0, "elevated": 1, "standard": 2}

def queue(rows):
    todo = [r for r in rows if r["verified"] != "yes"]
    return [r["person"] for r in sorted(todo, key=lambda r: (ORDER[r["tier"]], r["person"]))]

if __name__ == "__main__":
    with open(sys.argv[1], newline="") as f:
        print("\n".join(queue(list(csv.DictReader(f)))))
