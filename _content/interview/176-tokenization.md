---
title: What is tokenization in LLMs?
slug: tokenization
topic: AI & machine learning
level: Junior
description: LLM tokenization explained - splitting text into tokens, byte-pair encoding (BPE) and SentencePiece, vocabulary size, why a token is roughly 3-4 characters of English, special tokens, how tokenization affects cost, context limits, multilingual text, code and arithmetic, and common pitfalls.
answer: Language models don't read characters or words directly; they read tokens - pieces of text from a fixed vocabulary, often 32,000 to 200,000+ entries. A tokenizer such as byte-pair encoding (BPE) learns common chunks from training data, so frequent words become single tokens while rare words split into several pieces. In English a token averages roughly three to four characters, or about three-quarters of a word. Token counts determine API cost, context limits and speed, and tokenization quirks explain some odd model behaviour with spelling, numbers and non-English text.
field_note:
---

## How BPE works

1. Start with bytes (or characters) as the vocabulary.
2. Count the most frequent adjacent pair in the training text and merge it into a new token.
3. Repeat until the vocabulary reaches the target size.

Result: "the" is one token; "tokenization" might be "token" + "ization"; a rare name splits into several pieces.

## Example

```
"PCIe link training failed" ->  ["PC", "Ie", " link", " training", " failed"]   (illustrative)
```

Exact splits depend on the model's tokenizer.

## Why it matters

| Area | Effect |
|---|---|
| Cost and limits | Pricing and context windows are counted in tokens |
| Speed | Generation speed is tokens per second |
| Languages | Languages under-represented in training data use more tokens per word: higher cost, shorter effective context |
| Code | Whitespace and symbols tokenize differently across models |
| Spelling and counting | Models see tokens, not letters, so "how many r's in strawberry" is harder |
| Numbers | Digits may group unevenly, hurting arithmetic; many tokenizers split numbers into single digits or small groups |

## Special tokens

Markers for start/end of text, chat roles (system, user, assistant) and tool calls. Chat templates insert them; mismatched templates degrade output.

## Common mistakes

- Estimating cost by word count instead of running the tokenizer.
- Assuming the same text has the same token count across models.

## Follow-up questions

- [What is a large language model?](/interview/large-language-models/)
- [How are LLMs pre-trained, fine-tuned and aligned?](/interview/llm-pretraining-fine-tuning-rlhf/)
- [What is the transformer architecture?](/interview/transformer-architecture/)
