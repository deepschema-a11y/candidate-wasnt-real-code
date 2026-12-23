"""travel.py - pairs of sign-ins too far apart for the time between them.

Each event: (datetime, latitude, longitude)
"""
from math import asin, cos, radians, sin, sqrt

def km(a, b):
    la1, lo1, la2, lo2 = map(radians, (a[1], a[2], b[1], b[2]))
    h = sin((la2 - la1) / 2) ** 2 + cos(la1) * cos(la2) * sin((lo2 - lo1) / 2) ** 2
    return 2 * 6371 * asin(sqrt(h))

def impossible(events, max_kmh=900):
    ev = sorted(events)
    out = []
    for a, b in zip(ev, ev[1:]):
        hours = max((b[0] - a[0]).total_seconds() / 3600, 1 / 60)
        d = km(a, b)
        if d > 300 and d / hours > max_kmh:
            out.append((a, b, round(d)))
    return out
