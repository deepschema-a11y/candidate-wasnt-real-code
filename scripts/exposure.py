"""exposure.py - a range for the cost of one successful fraudulent hire."""
def total(items):
    """items: {name: (low, high)}"""
    return (sum(low for low, _ in items.values()),
            sum(high for _, high in items.values()))

if __name__ == "__main__":
    case = {"wages before discovery": (8000, 40000),
            "investigation": (10000, 60000),
            "rehire and onboarding": (15000, 30000),
            "incident response": (0, 250000),
            "legal and notification": (5000, 150000)}
    low, high = total(case)
    print(f"estimated range: {low:,} to {high:,}")
