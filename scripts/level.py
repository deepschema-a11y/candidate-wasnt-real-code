"""level.py - the highest level for which every requirement is met."""
NEEDS = [{"verify_before_offer", "managed_laptop", "verified_address", "contact"},
         {"cross_stage_compare", "staged_access", "strong_signin", "plan"},
         {"reverify_triggers", "weekly_review", "yearly_exercise"},
         {"rule_precision", "control_tests", "findings_closed"}]

def level(have):
    reached = 0
    for i, need in enumerate(NEEDS, 1):
        if need <= set(have):
            reached = i
        else:
            break
    return reached

if __name__ == "__main__":
    print(level(NEEDS[0] | {"plan"}))
