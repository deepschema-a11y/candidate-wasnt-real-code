"""gate.py - can this application move to offer?"""
REQUIRED = {"standard": {"identity"},
            "elevated": {"identity", "live_compare"},
            "high": {"identity", "live_compare", "in_person"}}

def blockers(app):
    missing = REQUIRED[app["tier"]] - set(app.get("passed", ()))
    if app.get("open_concern"):
        missing.add("open concern")
    return sorted(missing)

if __name__ == "__main__":
    print(blockers({"tier": "high", "passed": ["identity"]}))
