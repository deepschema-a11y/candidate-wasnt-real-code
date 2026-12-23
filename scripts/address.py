"""address.py - flags shipping addresses that differ or repeat.

shipments.csv: person,verified_address,ship_address
"""
import csv
import re
import sys
from collections import defaultdict

def norm(a):
    return " ".join(re.sub(r"[^a-z0-9 ]", " ", a.lower()).split())

def review(rows):
    findings, by_address = [], defaultdict(set)
    for r in rows:
        if norm(r["ship_address"]) != norm(r["verified_address"]):
            findings.append((r["person"], "ship address differs from verified"))
        by_address[norm(r["ship_address"])].add(r["person"])
    for people in by_address.values():
        if len(people) > 1:
            findings.append((", ".join(sorted(people)), "share a ship address"))
    return findings

if __name__ == "__main__":
    with open(sys.argv[1], newline="") as f:
        for who, why in review(list(csv.DictReader(f))):
            print(f"{who}: {why}")
