"""uploads.py - large transfers to destinations outside the approved list.

proxy.csv: user,domain,bytes_out
"""
import csv
import sys
from collections import defaultdict

APPROVED = ("example.com", "example-cloud.com")

def large_external(rows, limit=200_000_000):
    total = defaultdict(int)
    for r in rows:
        if not r["domain"].endswith(APPROVED):
            total[(r["user"], r["domain"])] += int(r["bytes_out"])
    return sorted(((v, *k) for k, v in total.items() if v >= limit), reverse=True)

if __name__ == "__main__":
    with open(sys.argv[1], newline="") as f:
        for size, user, domain in large_external(csv.DictReader(f)):
            print(f"{user} {domain} {size / 1e6:.0f} MB")
