"""score.py - a transparent review priority from independent signals.

The score orders a review queue. It does not decide anything about a person.
"""
WEIGHTS = {"ship_address_changed": 2, "payee_name_mismatch": 3,
           "unapproved_remote_tool": 4, "unexpected_location": 2,
           "kvm_device_seen": 4, "shared_contact_detail": 2}

def review_priority(signals):
    known = sorted(set(signals) & set(WEIGHTS))
    total = sum(WEIGHTS[s] for s in known)
    if total >= 6 or len(known) >= 3:
        level = "review today"
    elif total >= 3:
        level = "review this week"
    else:
        level = "record only"
    return level, total, known

if __name__ == "__main__":
    print(review_priority(["ship_address_changed", "unapproved_remote_tool"]))
