"""gaps.py - high access staff with no live contact recorded lately."""
from datetime import date

def silent(contacts, today, days=60):
    """contacts: {person: date of last live contact}"""
    return sorted(p for p, d in contacts.items() if (today - d).days > days)

if __name__ == "__main__":
    print(silent({"p1": date(2026, 1, 5), "p2": date(2026, 3, 1)}, date(2026, 3, 15)))
