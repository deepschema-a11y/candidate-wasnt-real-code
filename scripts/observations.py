"""observations.py - a dated, factual log that refuses vague entries."""
from datetime import date

VAGUE = ("seems", "feels", "weird", "off", "suspicious", "vibe")

def add(log, what, who, when=None):
    words = what.lower().split()
    if len(words) < 6 or any(w.strip(".,") in VAGUE for w in words):
        raise ValueError("describe what was seen or heard, with detail")
    log.append({"date": (when or date.today()).isoformat(),
                "by": who, "what": what})
    return log
