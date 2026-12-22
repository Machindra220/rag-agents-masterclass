# Lesson 3 — The AI family tree and key terms

Module 01 · Beginner · About 2 hours · [Module home](README.md)

## 1. Learning objectives
- Explain how AI, ML, deep learning, generative AI, foundation models, LLMs and agentic AI relate.
- Use the core vocabulary correctly.

## 2. Prerequisites
Lessons 1 and 2.

## 3. Fundamentals

| Term | Plain meaning | Example |
|---|---|---|
| **AI** | Software doing tasks that seem to need intelligence | Route planning |
| **Machine learning (ML)** | AI that learns patterns from data | The spam filter in Lesson 2 |
| **Deep learning** | ML using neural networks with many layers | Photo recognition |
| **Generative AI** | Models that create new content | Text, images, audio, code |
| **Foundation model** | A large model trained on broad data, then reused for many tasks | A model you can adapt or prompt for your task |
| **Large language model (LLM)** | A foundation model mainly for language | GPT, Claude, Gemini, Llama |
| **Agentic AI** | A **system** in which a model chooses steps and uses tools towards a goal | An assistant that looks up an order and drafts a reply |

## 4. Why is it needed?
These words are often used as if they mean the same thing. Knowing the difference tells you what to learn next and
what a product can really do.

## 5. Internal working
The first three nest inside one another. The rest are not simply more boxes inside:

- Modern generative AI is mostly built with deep learning (simpler generators existed before).
- Foundation models can handle text, images or audio; **LLMs are the language kind**.
- Agentic AI describes **how a model is used**: model + tools + memory + a loop.

## 6. Components

| Agentic system part | Job |
|---|---|
| Model (often an LLM) | Decides the next step |
| Tools | Search, calculate, call an API |
| Memory | Keeps what happened |
| Loop and limits | Repeats until done, and stops safely |

## 7. Architecture diagram
```mermaid
flowchart TB
    subgraph AI["Artificial Intelligence"]
        R[Rule-based systems]
        subgraph ML["Machine Learning"]
            C[Classic methods:<br/>Naive Bayes, decision trees]
            subgraph DL["Deep Learning"]
                subgraph FM["Foundation models"]
                    L[LLMs]
                    O[Image, audio and<br/>multimodal models]
                end
            end
        end
    end
    FM -. produce content .-> G[Generative AI]
    L -. plus tools, memory, loop .-> A[Agentic AI]
```

This is a teaching picture: real boundaries are fuzzier than boxes.

## 8. Real-world example
"Where is my order?" in a shop's chat:

| Piece | Family member |
|---|---|
| Block messages containing a card number | Rule |
| Sort the message as delivery, refund or other | ML |
| Write a friendly reply | LLM (generative AI) |
| Look up the order, then decide whether to raise a ticket | Agentic |

## 9. Python implementation
None needed. The lab is in Lesson 2; you build real agents in [Module 11](../11-ai-agents-fundamentals/README.md).

## 10. Hands-on exercise
1. Draw the family tree from memory, with your own example in each part.
2. Classify ten products as **rule-based**, **ML** or **generative**, and justify each. "Cannot tell from outside" is a valid answer if you say what you would need to know.

## 11. Troubleshooting
| Mix-up | Correction |
|---|---|
| "AI = ChatGPT" | ChatGPT is one product built on an LLM |
| "All ML is deep learning" | Decision trees and Naive Bayes are not |
| "Every chatbot is an agent" | It is an agent only if the model chooses steps or actions |
| "All generative AI is an LLM" | Image generators are often not LLMs |

## 12. Best practices
When someone says "we use AI", ask: which kind, on what data, and who checks the output?

## 13. Limitations and trade-offs
Moving from rules to agents adds flexibility and also cost, unpredictability and testing effort. Use the simplest member of the family that solves the problem.

## 14. Interview questions
- **Beginner:** Is every LLM a foundation model? Is every foundation model an LLM?
- **Intermediate:** What turns an LLM application into an agent?
- **Advanced:** When would a classic ML model beat an LLM?

## 15. Knowledge check
1. Which contains which: ML and deep learning?
2. Give a generative model that is not an LLM.
3. What four parts did we list for an agentic system?

<details><summary>Answers</summary>

1. ML contains deep learning.
2. An image generator.
3. Model, tools, memory, loop with limits.
</details>

## 16. Completion checklist
- [ ] I drew the family tree from memory.
- [ ] I classified ten products with reasons.
- [ ] My glossary is written (below).

## Module deliverable
In [IMPLEMENTATION_LOG.md](../IMPLEMENTATION_LOG.md), add a one-page glossary **in your own words** (AI, narrow AI,
rule, model, training, inference, label, ML, deep learning, generative AI, foundation model, LLM, agent) and your
family-tree drawing. You are done when you can explain each term to a non-technical person.
