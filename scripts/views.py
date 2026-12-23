"""views.py - support staff who opened accounts with no matching ticket.

views.csv: agent,account     tickets.csv: agent,account
"""
import csv
import sys

def unticketed(views, tickets):
    ok = {(t["agent"], t["account"]) for t in tickets}
    return sorted({(v["agent"], v["account"]) for v in views} - ok)

if __name__ == "__main__":
    with open(sys.argv[1], newline="") as a, open(sys.argv[2], newline="") as b:
        for agent, account in unticketed(csv.DictReader(a), csv.DictReader(b)):
            print(agent, account)
