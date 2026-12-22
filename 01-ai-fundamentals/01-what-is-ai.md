# Lesson 1 — What is Artificial Intelligence?

Module 01 · Beginner · About 2 hours · [Module home](README.md)

## 1. Learning objectives
- Say what AI is in one plain sentence.
- Tell narrow AI from general AI.
- Describe the main turning points in AI history.
- Spot AI in everyday products.

## 2. Prerequisites
None.

## 3. Fundamentals
**Artificial Intelligence (AI)** is the field of building software that does tasks we would normally say need human
intelligence: recognising a face, understanding a sentence, choosing a route, recommending a film.

AI is a **field**, not one program or technique. A chess program, a spam filter and a chatbot are all AI, built in very different ways.

| Kind | Meaning | Exists today? |
|---|---|---|
| **Narrow AI** | Good at particular tasks | Yes. Every product you use |
| **General AI (AGI)** | Could learn and do any intellectual task a person can | No agreed example. Definitions and timelines are debated |

A chatbot that answers on many subjects feels general. It is still safest to treat it as a powerful tool with gaps:
it can be excellent at one question and confidently wrong at the next.

**An intelligent system** runs a loop: take in information, decide, act, and sometimes use the result to do better.

## 4. Why is it needed?
Some problems cannot be solved by writing exact steps. Try writing rules that recognise a cat in any photo: any
pose, lighting or colour. AI methods handle problems like this, where the pattern is real but too messy to spell out.

It differs from ordinary programming and automation: a script that renames files follows fixed steps and needs no intelligence.

## 5. Internal working
There are two broad ways to make a system act intelligently:

1. **Write the knowledge in** as rules.
2. **Learn the knowledge** from examples.

Lesson 2 compares them in code.

## 6. Components

| Component | Job | Example: maps app |
|---|---|---|
| Input | Information coming in | Your location, traffic speeds |
| Knowledge or model | What the system "knows" | Road network, learned travel times |
| Decision | Choose an output | Best route |
| Action | Do or show something | Turn-by-turn directions |
| Feedback | Learn how it went | Actual journey time |

## 7. Architecture diagram
```mermaid
flowchart LR
    I[Input] --> D[Decide using<br/>rules or a model] --> A[Action]
    A --> F[Result and feedback] -. improves .-> D
```

## 8. Real-world example
An email service reads a new message (input), judges whether it looks like spam (decision), moves it to a folder
(action), and learns when you press "Not spam" (feedback).

| Year | Turning point |
|---|---|
| 1950 | Alan Turing asks whether machines can think and proposes an imitation test |
| 1956 | The Dartmouth workshop gives the field the name "artificial intelligence" |
| 1966 | ELIZA imitates conversation using simple pattern rules |
| 1970s–1990s | Expert systems built from hand-written rules; periods of lost funding called **AI winters** |
| 1997 | IBM's Deep Blue beats the world chess champion |
| 2012 | A deep neural network (AlexNet) wins a major image-recognition contest by a wide margin |
| 2016 | AlphaGo beats a top Go player |
| 2017 | The Transformer design is published; today's language models build on it |
| 2022 | ChatGPT brings generative AI to a mass audience |
| 2023 on | Attention moves towards **agents** that use tools to carry out tasks |

The pattern to remember: progress came from better methods, much more data and much more computing power **together**.

## 9. Python implementation
No code in this lesson. The first code is the lab in Lesson 2.

## 10. Hands-on exercise
List ten pieces of software you used this week. For each, write its input, its decision and its action, then mark it
"probably uses AI" or "fixed steps" and say why.

## 11. Troubleshooting
| Confusion | Fix |
|---|---|
| "AI means robots" | Most AI is software with no body |
| "Anything automatic is AI" | Ask: is there a judgement under uncertainty, or only fixed steps? |
| "It understands because it sounds fluent" | Fluency is not proof of correctness |

## 12. Best practices
Ask what task the system does, how it was built and how you would know it was wrong. Before using AI at all, check
whether fixed steps would do the job; they are cheaper and easier to test.

## 13. Limitations and trade-offs
AI output can be wrong, biased by the examples it learned from, hard to explain, and weak in situations unlike its training.

## 14. Interview questions
- **Beginner:** What is the difference between AI and automation?
- **Intermediate:** Give a problem where rules are better than learning.
- **Advanced:** Why is it hard to define or measure general intelligence?

## 15. Knowledge check
1. Is a calculator AI?
2. Name one reason progress sped up after 2012.
3. What is narrow AI?

<details><summary>Answers</summary>

1. Normally no: it follows exact arithmetic steps.
2. Deep neural networks, large datasets and GPU computing came together.
3. AI that is good at particular tasks, not any task.
</details>

## 16. Completion checklist
- [ ] I can define AI to a friend without jargon.
- [ ] I can draw the input → decide → act → feedback loop.
- [ ] I completed the ten-software exercise.
