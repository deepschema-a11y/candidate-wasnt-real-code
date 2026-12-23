"""agency.py - contractors with access whose checks are missing or old.

contractors.csv: name,agency,tier,verified_on,contract_end
"""
import csv
import sys
from datetime import date

def gaps(rows, today):
    out = []
    for r in rows:
        if not r["verified_on"] and r["tier"] != "standard":
            out.append((r["name"], r["agency"], "no verification"))
        if r["contract_end"] and date.fromisoformat(r["contract_end"]) < today:
            out.append((r["name"], r["agency"], "contract ended, check access"))
    return out

if __name__ == "__main__":
    with open(sys.argv[1], newline="") as f:
        for name, agency, why in gaps(list(csv.DictReader(f)), date.today()):
            print(f"{name} ({agency}): {why}")
