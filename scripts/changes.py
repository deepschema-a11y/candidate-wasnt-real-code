"""changes.py - changes requested between offer and start."""
WATCH = {"address": "call verified number",
         "bank": "payroll confirmation",
         "phone": "confirm by video",
         "start_date": "check checks are complete",
         "device": "security approval"}

def actions(changes):
    return [(c, WATCH[c]) for c in changes if c in WATCH]

if __name__ == "__main__":
    print(actions(["address", "device", "shirt size"]))
