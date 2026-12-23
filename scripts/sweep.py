"""sweep.py - accounts still active anywhere for a removed person.

accounts.csv: system,login,person,active
"""
import csv
import sys

def still_active(rows, person):
    return [(r["system"], r["login"]) for r in rows
            if r["person"] == person and r["active"] == "yes"]

if __name__ == "__main__":
    with open(sys.argv[1], newline="") as f:
        for system, login in still_active(csv.DictReader(f), sys.argv[2]):
            print(system, login)
