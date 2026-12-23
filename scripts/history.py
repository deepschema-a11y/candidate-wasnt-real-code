"""history.py - flags a repository account whose activity is mostly recent.

commits.csv: repo,authored,committed    (ISO dates)
"""
import csv
import sys
from datetime import date

def imported_share(rows, gap_days=365):
    """Share of commits authored long before they were committed."""
    old = sum((date.fromisoformat(r["committed"][:10])
               - date.fromisoformat(r["authored"][:10])).days > gap_days
              for r in rows)
    return round(old / len(rows), 2) if rows else 0.0

if __name__ == "__main__":
    with open(sys.argv[1], newline="") as f:
        print("share of old commits added later:", imported_share(list(csv.DictReader(f))))
