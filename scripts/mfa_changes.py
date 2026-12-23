"""mfa_changes.py - flags new sign-in methods added soon after a reset.

events.csv: time,user,event    (event: reset, method_added)
"""
import csv
import sys
from datetime import datetime, timedelta

def suspicious(rows, window=timedelta(hours=1)):
    last_reset, out = {}, []
    for r in sorted(rows, key=lambda r: r["time"]):
        t = datetime.fromisoformat(r["time"])
        if r["event"] == "reset":
            last_reset[r["user"]] = t
        elif r["event"] == "method_added":
            if r["user"] in last_reset and t - last_reset[r["user"]] <= window:
                out.append((r["user"], r["time"]))
    return out

if __name__ == "__main__":
    with open(sys.argv[1], newline="") as f:
        for user, when in suspicious(csv.DictReader(f)):
            print(user, when)
