"""feedback.py - average rating per step and the steps below a floor."""
from collections import defaultdict

def low_steps(rows, floor=3.5):
    """rows: list of (step, rating 1..5)."""
    by = defaultdict(list)
    for step, rating in rows:
        by[step].append(rating)
    means = {s: sum(v) / len(v) for s, v in by.items()}
    return {s: round(m, 1) for s, m in means.items() if m < floor}

if __name__ == "__main__":
    print(low_steps([("live check", 4), ("document upload", 2), ("document upload", 3)]))
