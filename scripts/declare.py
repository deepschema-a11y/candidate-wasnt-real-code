"""declare.py - sign-ins from a country with no declaration covering that date."""
from datetime import date

def uncovered(signins, declarations):
    """signins: [(user, date, country)]; declarations: [(user, start, end, country)]"""
    out = []
    for user, day, country in signins:
        covered = any(u == user and c == country and s <= day <= e
                      for u, s, e, c in declarations)
        if not covered:
            out.append((user, day.isoformat(), country))
    return out

if __name__ == "__main__":
    decl = [("p1", date(2026, 1, 1), date(2026, 12, 31), "GB")]
    print(uncovered([("p1", date(2026, 3, 2), "GB"), ("p1", date(2026, 3, 3), "ES")], decl))
