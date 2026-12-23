"""policy_sim.py - what a location rule would have done to past sign-ins.

signins.csv: user,country     declared.csv: user,country
"""
import csv
import sys
from collections import Counter

def simulate(signins, declared):
    allowed = {}
    for r in declared:
        allowed.setdefault(r["user"], set()).add(r["country"])
    return Counter((r["user"], r["country"]) for r in signins
                   if r["country"] not in allowed.get(r["user"], set()))

if __name__ == "__main__":
    with open(sys.argv[1], newline="") as a, open(sys.argv[2], newline="") as b:
        for (user, country), n in simulate(csv.DictReader(a), csv.DictReader(b)).most_common():
            print(f"{user} {country} {n}")
