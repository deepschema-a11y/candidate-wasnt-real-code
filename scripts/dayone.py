"""dayone.py - shows which day one controls are still open for a new hire."""
CONTROLS = ["interviewer_present", "security_key_enrolled", "device_managed",
            "minimum_access", "buddy_assigned", "address_confirmed"]

def open_items(record):
    return [c for c in CONTROLS if not record.get(c)]

if __name__ == "__main__":
    print(open_items({"interviewer_present": True, "device_managed": True}))
