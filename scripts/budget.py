"""budget.py - yearly cost of the controls per tier."""
def yearly(hires, costs):
    """hires: {tier: count}; costs: {tier: cost per hire}."""
    return sum(n * costs[t] for t, n in hires.items())

if __name__ == "__main__":
    hires = {"standard": 60, "elevated": 25, "high": 5}
    costs = {"standard": 15, "elevated": 80, "high": 600}
    print(f"per year: {yearly(hires, costs):,}")
