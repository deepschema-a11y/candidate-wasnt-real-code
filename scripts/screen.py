"""screen.py - checks that a screening note has what later rounds need."""
FIELDS = ("work_location", "latest_role", "start_date", "claim_1", "claim_2",
          "process_explained")

def incomplete(note):
    return [f for f in FIELDS if not str(note.get(f, "")).strip()]

if __name__ == "__main__":
    print(incomplete({"work_location": "Leeds", "claim_1": "ran a migration"}))
