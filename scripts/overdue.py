"""overdue.py - open concerns older than the promised time."""
from datetime import date, timedelta

def working_days(start, end):
    days = (start + timedelta(i) for i in range(1, (end - start).days + 1))
    return sum(d.weekday() < 5 for d in days)

def overdue(concerns, today, limit=2):
    """concerns: list of (reference, opened: date)."""
    return [ref for ref, opened in concerns if working_days(opened, today) > limit]

if __name__ == "__main__":
    print(overdue([("C-7", date(2026, 3, 2)), ("C-9", date(2026, 3, 6))], date(2026, 3, 9)))
