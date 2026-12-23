"""notice.py - builds the plain notice for a role tier."""
STEPS = {"standard": ["identity document and live check"],
         "elevated": ["identity document and live check",
                      "a second live comparison"],
         "high": ["identity document and live check",
                  "a second live comparison", "one meeting in person"]}

def notice(tier, contact):
    lines = [f"Every applicant for this role completes: {', '.join(STEPS[tier])}.",
             "If a step is difficult for you, we will arrange another way.",
             f"Questions: {contact}"]
    return "\n".join(lines)

if __name__ == "__main__":
    print(notice("high", "hiring@example.com"))
