"""challenge.py - picks an unpredictable, ordinary action for a live check."""
import secrets

WORDS = ["river", "copper", "window", "seven", "garden", "pencil",
         "orange", "bridge", "candle", "harbor", "violet", "saddle"]
ACTIONS = ["write these words on paper and hold it up: {w}",
           "say these words, then write the last one: {w}",
           "hold any object beside your face and say: {w}"]

def challenge():
    words = ", ".join(secrets.SystemRandom().sample(WORDS, 3))
    return secrets.choice(ACTIONS).format(w=words)

if __name__ == "__main__":
    print(challenge())
