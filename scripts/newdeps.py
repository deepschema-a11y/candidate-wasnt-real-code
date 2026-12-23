"""newdeps.py - lists dependencies added between two requirements files."""
import re
import sys

def names(text):
    out = set()
    for line in text.splitlines():
        m = re.match(r"\s*([A-Za-z0-9_.\-]+)", line)
        if m and not line.lstrip().startswith(("#", "-")):
            out.add(m[1].lower().replace("_", "-"))
    return out

if __name__ == "__main__":
    before, after = (open(p).read() for p in sys.argv[1:3])
    for name in sorted(names(after) - names(before)):
        print("new:", name)
