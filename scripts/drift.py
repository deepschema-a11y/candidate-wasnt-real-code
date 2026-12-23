"""drift.py - controls whose completion rate fell since the last period."""
def drift(previous, current, drop=0.05):
    """Both: {control: completion rate 0..1}."""
    return {c: (previous[c], current.get(c, 0.0))
            for c in previous
            if previous[c] - current.get(c, 0.0) > drop}

if __name__ == "__main__":
    print(drift({"live check": 0.99, "address rule": 1.0},
                {"live check": 0.88, "address rule": 1.0}))
