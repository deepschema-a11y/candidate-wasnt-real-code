"""resets.py - resets completed without an accepted verification method.

resets.csv: ticket,user,method,approver
"""
import csv
import sys

ACCEPTED = {"video_check", "managed_device_code", "in_person"}

def bad(rows):
    out = []
    for r in rows:
        if r["method"] not in ACCEPTED:
            out.append((r["ticket"], f"method '{r['method']}'"))
        elif r["approver"] == r["user"] or not r["approver"]:
            out.append((r["ticket"], "no independent approver"))
    return out

if __name__ == "__main__":
    with open(sys.argv[1], newline="") as f:
        for ticket, why in bad(csv.DictReader(f)):
            print(ticket, why)
