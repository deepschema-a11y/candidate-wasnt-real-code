"""pack.py - lists what is still missing from a law enforcement report."""
NEEDED = {"delivery_addresses": "where equipment or mail was sent",
          "identifiers": "names, emails, phone numbers, profiles",
          "network": "IP addresses and times",
          "payments": "accounts paid and amounts",
          "documents": "images and documents supplied",
          "timeline": "dated account of events"}

def missing(pack):
    return [f"{k}: {v}" for k, v in NEEDED.items() if not pack.get(k)]

if __name__ == "__main__":
    print("\n".join(missing({"identifiers": ["a@example.com"]})))
