"""chain.py - reports hiring steps that verify nothing or have no owner.

steps.csv: order,step,verifies,owner,record
"""
import csv
import sys

def weak_links(rows):
    out = []
    for r in sorted(rows, key=lambda r: int(r["order"])):
        for field in ("verifies", "owner", "record"):
            if not r[field].strip():
                out.append((r["step"], f"no {field}"))
    return out

if __name__ == "__main__":
    with open(sys.argv[1], newline="") as f:
        for step, problem in weak_links(list(csv.DictReader(f))):
            print(f"{step}: {problem}")
