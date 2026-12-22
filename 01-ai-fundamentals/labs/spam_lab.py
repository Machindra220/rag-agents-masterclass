"""Module 01 lab: hand-written rules vs a program that learns from examples.

Run from the repository root (no packages needed):
    python3 01-ai-fundamentals/labs/spam_lab.py
"""
import math
import re
from collections import Counter

# Messages used to build (train) both filters.
TRAIN = [
    ("spam", "Win a FREE prize now, click here"),
    ("spam", "Congratulations! You won a lottery, claim your money"),
    ("spam", "Free offer: click to claim your reward"),
    ("spam", "Urgent: your account is blocked, verify your password now"),
    ("spam", "Earn money from home, limited offer"),
    ("spam", "Claim your free gift card today"),
    ("ham", "Are we still meeting for lunch tomorrow?"),
    ("ham", "Please review the attached project report"),
    ("ham", "Your order has shipped and arrives Monday"),
    ("ham", "Can you send me the meeting notes?"),
    ("ham", "Happy birthday! See you at dinner"),
    ("ham", "The server maintenance is planned for Sunday"),
]

# Messages neither filter has seen: the honest test.
TEST = [
    ("spam", "You have won a free holiday, claim it now"),
    ("spam", "Verify your password or your account will close"),
    ("spam", "W1N CA$H today, tap the link"),
    ("spam", "Exclusive reward waiting, limited time"),
    ("ham", "Are you free for lunch on Friday?"),
    ("ham", "I forgot my password, can you help me reset it?"),
    ("ham", "Click the link in the meeting invite to join"),
    ("ham", "The project report is ready for review"),
]


def words(text):
    return re.findall(r"[a-z0-9$']+", text.lower())


# ---------- 1. Rule-based: a human writes the knowledge ----------
RULE_WORDS = {"free", "win", "won", "prize", "claim", "lottery"}


def rule_filter(text):
    return "spam" if RULE_WORDS & set(words(text)) else "ham"


# ---------- 2. Learned: the program counts words in labelled examples ----------
def train(examples):
    counts = {"spam": Counter(), "ham": Counter()}
    totals = Counter()
    for label, text in examples:
        counts[label].update(words(text))
        totals[label] += 1
    return counts, totals


def learned_filter(model, text):
    counts, totals = model
    vocabulary = set(counts["spam"]) | set(counts["ham"])
    scores = {}
    for label in counts:
        score = math.log(totals[label] / sum(totals.values()))
        size = sum(counts[label].values())
        for word in words(text):
            if word in vocabulary:  # +1 so that an unseen word never gives probability zero
                score += math.log((counts[label][word] + 1) / (size + len(vocabulary)))
        scores[label] = score
    return max(scores, key=scores.get)


def evaluate(name, classify, data):
    wrong = [(label, classify(text), text) for label, text in data if classify(text) != label]
    print(f"\n{name}: {len(data) - len(wrong)}/{len(data)} correct")
    for label, got, text in wrong:
        print(f"  expected {label:4} got {got:4} | {text}")


if __name__ == "__main__":
    model = train(TRAIN)
    evaluate("Rules on TEST", rule_filter, TEST)
    evaluate("Learned on TRAIN", lambda t: learned_filter(model, t), TRAIN)
    evaluate("Learned on TEST", lambda t: learned_filter(model, t), TEST)
