"""reuse.py - finds contact details shared by applicants with different names.

applications.csv: id,name,email,phone
"""
import csv
import re
import sys
from collections import defaultdict

def shared(rows):
    seen = defaultdict(set)
    for r in rows:
        digits = re.sub(r"\D", "", r["phone"])[-9:]
        local, _, domain = r["email"].lower().partition("@")
        local = local.split("+")[0].replace(".", "")
        name = " ".join(r["name"].lower().split())
        if digits:
            seen[("phone", digits)].add(name)
        if local:
            seen[("email", f"{local}@{domain}")].add(name)
    return {k: sorted(v) for k, v in seen.items() if len(v) > 1}

if __name__ == "__main__":
    with open(sys.argv[1], newline="") as f:
        for (kind, value), names in shared(csv.DictReader(f)).items():
            print(f"shared {kind} {value}: {', '.join(names)}")
