"""retention_check.py - log sources kept for less than the target."""
def short(sources, target_days=365):
    """sources: {name: days_kept}"""
    return sorted((days, name) for name, days in sources.items() if days < target_days)

if __name__ == "__main__":
    for days, name in short({"sign-ins": 30, "repository": 180, "cloud audit": 400}):
        print(f"{name}: {days} days")
