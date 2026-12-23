"""lookalike.py - flags domains that resemble yours."""
from difflib import SequenceMatcher

def resembles(domain, real, threshold=0.8):
    d, r = domain.lower(), real.lower()
    if d == r:
        return False
    stem = r.split(".")[0]
    return stem in d.split(".")[0] or SequenceMatcher(None, d, r).ratio() >= threshold

if __name__ == "__main__":
    for d in ["harbor-ridge-careers.example", "harborridge.example", "cedar.example"]:
        print(d, resembles(d, "harborridge.example"))
