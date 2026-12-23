"""terms.py - overlap of technical terms between two sets of interview notes."""
import re

STOP = {"the", "and", "that", "with", "then", "from", "they", "was", "for"}

def terms(text):
    return {w for w in re.findall(r"[a-z]{4,}", text.lower()) if w not in STOP}

def overlap(a, b):
    ta, tb = terms(a), terms(b)
    return round(len(ta & tb) / max(1, min(len(ta), len(tb))), 2)
