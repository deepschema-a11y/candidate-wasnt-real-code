"""similar.py - flags pairs of résumés that share most of their phrasing."""
import re
from itertools import combinations

def shingles(text, n=5):
    words = re.findall(r"[a-z0-9]+", text.lower())
    return {tuple(words[i:i + n]) for i in range(max(0, len(words) - n + 1))}

def similar(docs, threshold=0.5):
    sets = {k: shingles(v) for k, v in docs.items()}
    out = []
    for a, b in combinations(sorted(sets), 2):
        union = sets[a] | sets[b]
        if union and len(sets[a] & sets[b]) / len(union) >= threshold:
            out.append((a, b))
    return out
