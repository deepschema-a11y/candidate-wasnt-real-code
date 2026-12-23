"""scores.py - shows disagreement between interviewers and across rounds."""
def spread(scores):
    """scores: {round: {interviewer: 1..5}}"""
    out = {}
    for name, by_person in scores.items():
        v = list(by_person.values())
        out[name] = (round(sum(v) / len(v), 1), max(v) - min(v))
    return out

def sharp_drop(scores, order, points=1.5):
    avg = spread(scores)
    return [(a, b) for a, b in zip(order, order[1:])
            if avg[a][0] - avg[b][0] >= points]
