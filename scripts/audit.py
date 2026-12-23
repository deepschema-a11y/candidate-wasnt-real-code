"""audit.py - scores the ten questions: 0 no answer, 1 partial, 2 solid."""
def result(scores):
    total = sum(scores)
    band = "urgent" if total < 8 else "gaps" if total < 15 else "sound"
    worst = [i + 1 for i, s in enumerate(scores) if s == 0]
    return total, band, worst

if __name__ == "__main__":
    print(result([1, 0, 0, 1, 0, 1, 2, 1, 0, 0]))
