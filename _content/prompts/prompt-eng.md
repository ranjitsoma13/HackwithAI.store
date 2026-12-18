---
title: Prompt Engineering Fundamentals
slug: prompt-eng
tag: ai
tagname: AI
total: 25
samples: 1,2,5,14
description: Free prompt engineering prompts: upgrade a weak prompt, have the AI interview you to build a prompt, reduce hallucinations, and a reusable debugging prompt template.
---

## The 6-part prompt structure

```
ROLE:        who the model should act as, and how expert
CONTEXT:     background facts it can't know (paste them)
TASK:        exactly what to produce
CONSTRAINTS: length, tone, what to avoid, what to do when unsure
FORMAT:      the output shape (table, JSON, sections, bullet limits)
EXAMPLES:    one or two samples of good output (optional, powerful)
```

## 1. Upgrade a weak prompt

```
Here is a prompt I've been using: [paste]
And a typical disappointing output: [paste]
Diagnose why the output is weak (missing context, vague task, no
format, conflicting instructions). Then rewrite the prompt using the
structure ROLE / CONTEXT / TASK / CONSTRAINTS / FORMAT, and explain each
change in one line.
```

## 2. Interview me to build a prompt

```
I want a prompt for: [goal]. Before writing it, ask me up to 8 questions,
one at a time, about audience, inputs, quality bar, format, and edge
cases. After my answers, write the final prompt and a short note on how
to use it.
```

## 3. Handle uncertainty and stop hallucinations

```
Rewrite this prompt so the model says "I don't know" or asks for more
information instead of guessing: [paste]. Add instructions to separate
facts from assumptions and to quote sources from provided material.
```

## 4. Debugging prompt template

```
Create a reusable debugging prompt template for [language/system] that
asks for: symptom, expected vs actual behavior, evidence (logs, code,
environment), what I already tried, and forces the model to rank
hypotheses and propose the next experiment.
```

<!-- contents -->

- **Foundations:** Upgrade a weak prompt *(free sample above)*; Interview me to build a prompt *(free sample above)*; Add the right context; Make the output format exact; Handle uncertainty and stop hallucinations *(free sample above)*
- **Reasoning techniques:** Step-by-step reasoning for hard problems; Few-shot examples that actually help; Break a big task into a chain; Self-critique loop; Compare options rigorously
- **Roles & personas:** Build an expert persona; Adversarial reviewer; Explain at the right level
- **Domain templates:** Debugging prompt template *(free sample above)*; Data extraction to structured output; Summarization that keeps what matters; Writing in my voice; Learning plan generator
- **Testing & iterating:** Build a test set for a prompt; Grade outputs against criteria; Fix a prompt that's inconsistent; Shorten a bloated prompt
- **Safety & workflow:** Protect sensitive data; Turn a prompt into a reusable template; Prompt library entry
