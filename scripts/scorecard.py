"""scorecard.py - weighted comparison of suppliers, 0 to 5 per line."""
WEIGHTS = {"attack": 30, "coverage": 15, "fairness": 20,
           "privacy": 20, "integration": 5, "support": 10}

def score(ratings):
    return round(sum(WEIGHTS[k] * ratings.get(k, 0) for k in WEIGHTS) / 5, 1)

if __name__ == "__main__":
    print("A", score({"attack": 4, "coverage": 3, "fairness": 3,
                      "privacy": 4, "integration": 5, "support": 3}))
    print("B", score({"attack": 3, "coverage": 5, "fairness": 2,
                      "privacy": 3, "integration": 4, "support": 4}))
