"""jit.py - grants that outlived their window or were self-approved."""
from datetime import datetime

def problems(grants, now):
    """grants: dicts with user, approver, ends (datetime), active (bool)."""
    out = []
    for g in grants:
        if g["approver"] == g["user"]:
            out.append((g["user"], "approved own request"))
        if g["active"] and g["ends"] < now:
            out.append((g["user"], "still active after end"))
    return out

if __name__ == "__main__":
    demo = [{"user": "p1", "approver": "p1", "ends": datetime(2026, 1, 1), "active": True}]
    print(problems(demo, datetime(2026, 2, 1)))
