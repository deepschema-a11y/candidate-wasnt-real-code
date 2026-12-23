"""payee.py - checks that payment account names match the verified name."""
import unicodedata

def norm(name):
    text = unicodedata.normalize("NFKD", name)
    text = "".join(c for c in text if not unicodedata.combining(c))
    return sorted(text.lower().replace("-", " ").replace(".", " ").split())

def matches(verified, account_holder):
    v, a = norm(verified), norm(account_holder)
    return len(set(v) & set(a)) >= 2  # two shared name parts

if __name__ == "__main__":
    print(matches("Ana María López", "ANA M LOPEZ"))
    print(matches("Daniel Mercer", "J. Ortiz Trading"))
