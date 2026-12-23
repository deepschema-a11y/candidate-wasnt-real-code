"""record.py - one hiring record that several teams append to."""
ALLOWED = {"talent": {"applied", "interviewed"},
           "verification": {"identity_passed"},
           "it": {"device_shipped", "account_issued"},
           "payroll": {"payee_confirmed"}}

def add(record, team, event, when):
    if event not in ALLOWED.get(team, set()):
        raise ValueError(f"{team} may not record {event}")
    record.append((when, team, event))
    return sorted(record)

def out_of_order(record):
    order = [e for _, _, e in sorted(record)]
    return ("account_issued" in order and
            ("identity_passed" not in order or
             order.index("account_issued") < order.index("identity_passed")))
