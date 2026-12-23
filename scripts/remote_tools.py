"""remote_tools.py - flags unapproved remote control software in an inventory.

inventory.csv: host,software
"""
import csv
import sys

WATCH = ["anydesk", "teamviewer", "rustdesk", "chrome remote desktop",
         "splashtop", "vdo.ninja", "obs studio", "tinypilot", "pikvm"]

def hits(rows, approved=()):
    ok = {a.lower() for a in approved}
    out = []
    for r in rows:
        name = r["software"].lower()
        for w in WATCH:
            if w in name and w not in ok:
                out.append((r["host"], r["software"]))
                break
    return out

if __name__ == "__main__":
    with open(sys.argv[1], newline="") as f:
        for host, sw in hits(csv.DictReader(f), approved=sys.argv[2:]):
            print(f"{host}: {sw}")
