"""impact.py - pass rate of each group relative to the highest.

passes: {group: (passed, total)}
"""
def ratios(passes):
    rates = {g: p / t for g, (p, t) in passes.items() if t}
    top = max(rates.values(), default=0)
    return {g: round(r / top, 2) for g, r in rates.items()} if top else {}

if __name__ == "__main__":
    for group, ratio in ratios({"A": (190, 200), "B": (140, 190)}).items():
        flag = "  review" if ratio < 0.8 else ""
        print(f"{group}: {ratio}{flag}")
