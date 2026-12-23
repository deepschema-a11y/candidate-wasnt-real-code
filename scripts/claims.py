"""claims.py - picks earlier claims for the next round to revisit."""
import random

def pick(claims, n=2, seed=None):
    """claims: list of (round, text)."""
    rng = random.Random(seed)
    return rng.sample(claims, min(n, len(claims)))

if __name__ == "__main__":
    print(pick([("screen", "led a database move"),
                ("tech", "wrote the on-call runbook"),
                ("design", "chose queues over cron")], seed=7))
