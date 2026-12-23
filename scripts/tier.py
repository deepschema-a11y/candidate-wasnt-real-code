"""tier.py - picks a verification tier from the access a role will have."""
HIGH = {"production", "secrets", "payments", "admin"}
ELEVATED = {"source code", "customer data", "finance system"}

def tier(access):
    a = {x.strip().lower() for x in access}
    if a & HIGH:
        return "high"
    if a & ELEVATED:
        return "elevated"
    return "standard"

if __name__ == "__main__":
    for role, access in {"web developer": ["source code"],
                         "site reliability": ["production", "secrets"],
                         "designer": ["internal tools"]}.items():
        print(f"{role}: {tier(access)}")
