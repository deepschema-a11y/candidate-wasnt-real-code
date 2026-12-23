"""make_sample_data.py - writes invented CSV files for trying the scripts."""
import csv

FILES = {
    "cases.csv": [["id", "stage", "concern", "confirmed"],
                  ["1", "interview", "yes", "no"], ["2", "offer", "no", "no"]],
    "applications.csv": [["id", "name", "email", "phone"],
                         ["1", "A Stone", "a.stone@example.com", "555 010 7788"],
                         ["2", "B Reed", "breed@example.com", "555-010-7788"]],
    "shipments.csv": [["person", "verified_address", "ship_address"],
                      ["p1", "4 Elm St", "4 Elm St."],
                      ["p2", "9 Oak Rd", "27 Pine Ave"]],
    "inventory.csv": [["host", "software"], ["lt-01", "AnyDesk 9"],
                      ["lt-02", "Editor"]],
    "staff.csv": [["person", "tier", "last_verified"],
                  ["p1", "high", "2026-01-10"], ["p2", "standard", "2025-01-01"]],
    "hires.csv": [["id", "checks_done_before_access", "days_added", "alternative_used"],
                  ["1", "yes", "4", "no"], ["2", "no", "1", "yes"]],
}

if __name__ == "__main__":
    for name, rows in FILES.items():
        with open(name, "w", newline="") as f:
            csv.writer(f).writerows(rows)
        print("wrote", name)
