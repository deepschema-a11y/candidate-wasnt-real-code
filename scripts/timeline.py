"""timeline.py - merges CSV logs (time,source,action,object) into one view."""
import csv
import sys

def merged(paths, user=None):
    rows = []
    for path in paths:
        with open(path, newline="") as f:
            rows += list(csv.DictReader(f))
    if user:
        rows = [r for r in rows if r.get("user", user) == user]
    return sorted(rows, key=lambda r: r["time"])

if __name__ == "__main__":
    for r in merged(sys.argv[1:]):
        print(r["time"], r["source"], r["action"], r["object"])
