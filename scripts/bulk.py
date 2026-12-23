"""bulk.py - flags accounts that clone far more repositories than usual.

events.csv: user,day,repos_cloned
"""
import csv
import sys
from collections import defaultdict
from statistics import median

def unusual(rows, factor=4, floor=10):
    history = defaultdict(list)
    for r in sorted(rows, key=lambda r: r["day"]):
        history[r["user"]].append((r["day"], int(r["repos_cloned"])))
    out = []
    for user, days in history.items():
        day, count = days[-1]
        usual = median([c for _, c in days[:-1]] or [0])
        if count >= floor and count > factor * max(usual, 1):
            out.append((user, day, count))
    return out

if __name__ == "__main__":
    with open(sys.argv[1], newline="") as f:
        for user, day, count in unusual(list(csv.DictReader(f))):
            print(f"{user}: {count} repositories on {day}")
