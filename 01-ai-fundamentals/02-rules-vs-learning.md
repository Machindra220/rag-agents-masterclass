# Lesson 2 — Rules vs learning: how computers learn patterns

Module 01 · Beginner · About 3 hours · [Module home](README.md)

## 1. Learning objectives
- Explain the difference between a rule-based system and a learned one.
- Describe what "training" and "model" mean.
- Run both kinds of spam filter and compare them fairly.

## 2. Prerequisites
Lesson 1. Basic Python ([Module 00](../00-prerequisites/README.md)) helps you read the code; you can still run it without.

## 3. Fundamentals

| | Rule-based | Learned (modern AI) |
|---|---|---|
| Who supplies the knowledge | A person writes `if` rules | The program finds patterns in examples |
| You give it | Rules + data → answers | Data + answers → a **model** |
| To improve it | Edit rules | Add or fix examples, then retrain |
| Explaining a decision | Easy | Often hard |

- **Training:** building the model from examples.
- **Model:** what was learned, stored as numbers.
- **Inference:** using the model on something new.
- **Label:** the correct answer attached to an example (`spam` or `ham`, where ham means a wanted message).

## 4. Why is it needed?
Rules break when the world varies. A spammer writes `W1N CA$H` and your rule for "win" never matches. A rule for "free"
also catches a friend asking "Are you free for lunch?".

## 5. Internal working
The learned filter counts how often each word appears in spam and in ham. For a new message it asks, for each label,
"how likely are these words if the message had this label?" and picks the more likely one. This method is called
**Naive Bayes**. "Naive" because it pretends words are independent of each other.

Two details in the code: it adds 1 to every count, so a word seen in only one class never produces a zero; and it adds
logarithms instead of multiplying many tiny numbers.

## 6. Components

| Part of `spam_lab.py` | Job |
|---|---|
| `TRAIN`, `TEST` | Labelled examples, kept separate |
| `words` | Turns text into a list of words |
| `rule_filter` | Human-written knowledge |
| `train` | Counts words: this is the learning |
| `learned_filter` | Inference |
| `evaluate` | Compares answers with labels |

## 7. Architecture diagram
```mermaid
flowchart LR
    subgraph Rules
        H[Human writes rules] --> P1[Program]
        M1[New message] --> P1 --> O1[spam or ham]
    end
    subgraph Learning
        E[Labelled examples] --> T[Training] --> Mo[Model]
        M2[New message] --> Mo --> O2[spam or ham]
    end
```

## 8. Real-world example
Banks often combine both: fixed rules for things that must never happen (block a card reported stolen) and learned
models for fuzzy judgements (does this purchase look unusual?).

## 9. Python implementation
Full code: [`labs/spam_lab.py`](labs/spam_lab.py). The learning step is only this:

```python
def train(examples):
    counts = {"spam": Counter(), "ham": Counter()}
    totals = Counter()
    for label, text in examples:
        counts[label].update(words(text))   # how often each word appears per label
        totals[label] += 1                  # how many messages per label
    return counts, totals
```

Run it from the repository root:

```bash
python3 01-ai-fundamentals/labs/spam_lab.py
```

Output when run with Python 3.13:

```text
Rules on TEST: 4/8 correct
  expected spam got ham  | Verify your password or your account will close
  expected spam got ham  | W1N CA$H today, tap the link
  expected spam got ham  | Exclusive reward waiting, limited time
  expected ham  got spam | Are you free for lunch on Friday?

Learned on TRAIN: 12/12 correct

Learned on TEST: 7/8 correct
  expected spam got ham  | W1N CA$H today, tap the link
```

What to notice:
- **Perfect on TRAIN proves little.** It has already seen those messages. Judge a model on data it has not seen.
- The learned filter used words nobody listed as rules, such as "password".
- It still fails on `W1N CA$H`: it never saw those spellings. **A model knows only what its examples carry.**
- Eight test messages are far too few for a real conclusion. One message changes the score by 12.5 points.

## 10. Hands-on exercise
Change one thing at a time, predict the result, then run.
1. Add two words to `RULE_WORDS` to catch the missed spam. Did you break any ham?
2. Add three training messages with tricks like `W1N`. Does the learned filter improve?
3. Write six new test messages **before** changing anything else, including two hard ham.
4. Never add a test message to the training data. Why would that spoil the score?

## 11. Troubleshooting
| Problem | Check |
|---|---|
| `python3: command not found` | On Windows try `python` |
| `No such file` | Run from the repository root |
| Score got worse after adding data | Is a label wrong? Are the classes very unbalanced? |

## 12. Best practices
Keep training and test data separate, look at the individual mistakes and not only the score, and start with the
simplest thing that works. In a real product you would also monitor new mistakes and retrain.

## 13. Limitations and trade-offs
Rules: predictable and cheap, but brittle. Learning: adapts, but needs good examples, can copy their bias and is
harder to explain. Missing spam and blocking real mail have different costs; decide which matters more.

## 14. Interview questions
- **Beginner:** What is a model? What is a label?
- **Intermediate:** Why evaluate on unseen data?
- **Advanced:** Why does Naive Bayes work reasonably although words are not independent?

## 15. Knowledge check
1. In which approach do you supply the answers along with the data?
2. The filter scores 100% on training data. Is it good?
3. Name one case where you would choose rules.

<details><summary>Answers</summary>

1. Learning (supervised).
2. Unknown until tested on unseen data.
3. When the rule is exact and must always hold, or there are no examples.
</details>

## 16. Completion checklist
- [ ] I ran the lab and can explain each mistake it printed.
- [ ] I completed exercises 1–3 and wrote down the results.
- [ ] I can explain training, model, inference and label.
