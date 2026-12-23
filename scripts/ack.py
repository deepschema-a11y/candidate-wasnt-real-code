"""ack.py - staff who have not acknowledged the current rules version."""
def pending(staff, acknowledgements, version):
    done = {p for p, v in acknowledgements if v == version}
    return sorted(set(staff) - done)

if __name__ == "__main__":
    print(pending(["p1", "p2"], [("p1", "2026.2"), ("p2", "2025.1")], "2026.2"))
