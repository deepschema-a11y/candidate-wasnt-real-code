"""metrics.py - a one page summary from hire records.

hires.csv: id,checks_done_before_access,days_added,alternative_used
"""
import csv
import sys
from statistics import median

def summary(rows):
    n = len(rows)
    done = sum(r["checks_done_before_access"] == "yes" for r in rows)
    return {"hires": n,
            "complete before access": f"{done}/{n}",
            "median days added": median(float(r["days_added"]) for r in rows),
            "alternative route used": sum(r["alternative_used"] == "yes" for r in rows)}

if __name__ == "__main__":
    with open(sys.argv[1], newline="") as f:
        for k, v in summary(list(csv.DictReader(f))).items():
            print(f"{k:<28}{v}")
