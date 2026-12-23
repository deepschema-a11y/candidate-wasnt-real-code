"""variant.py - gives each candidate a stable, different variant of a task."""
import hashlib

LIMITS = [50, 75, 120, 200]
WINDOWS = [30, 60, 90]

def variant(candidate_id, task="rate-limiter"):
    h = hashlib.sha256(f"{task}:{candidate_id}".encode()).digest()
    return {"limit": LIMITS[h[0] % len(LIMITS)],
            "window_seconds": WINDOWS[h[1] % len(WINDOWS)]}

if __name__ == "__main__":
    for c in ("C-1041", "C-1042", "C-1043"):
        print(c, variant(c))
