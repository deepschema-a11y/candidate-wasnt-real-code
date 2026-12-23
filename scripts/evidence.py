"""evidence.py - a tamper-evident manifest of collected files."""
import hashlib
import json
import sys
from datetime import datetime, timezone
from pathlib import Path

def manifest(folder):
    previous, entries = "0" * 64, []
    for p in sorted(Path(folder).rglob("*")):
        if not p.is_file():
            continue
        digest = hashlib.sha256(p.read_bytes()).hexdigest()
        previous = hashlib.sha256((previous + digest).encode()).hexdigest()
        entries.append({"file": str(p.relative_to(folder)),
                        "sha256": digest, "chain": previous})
    return {"made": datetime.now(timezone.utc).isoformat(), "entries": entries}

if __name__ == "__main__":
    print(json.dumps(manifest(sys.argv[1]), indent=2))
