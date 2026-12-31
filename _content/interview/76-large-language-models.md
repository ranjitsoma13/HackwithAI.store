---
title: What is a large language model (LLM), and how does it work?
slug: large-language-models
topic: AI & machine learning
level: Mid
description: Large language models explained - tokens and embeddings, decoder-only transformers, next-token prediction, parameters and context windows, pretraining, instruction tuning and RLHF, reasoning models, mixture of experts, RAG, and practical limits like hallucination and cost.
answer: An LLM is a neural network, almost always a decoder-only transformer, trained to predict the next token of text. Text is split into tokens, each turned into a vector (embedding), and passed through dozens of transformer layers whose attention lets every token use information from earlier ones. Trained on trillions of tokens, the model learns grammar, facts and reasoning patterns; instruction tuning and reinforcement learning then make it follow requests. At inference it generates one token at a time, sampling from its predicted probabilities.
field_note:
---

## The pipeline

```
"The GPU is fast"  -> tokenizer -> [791, 22265, 374, 5043]
                   -> embeddings (vectors of e.g. 4,096-16,384 numbers)
                   -> N transformer layers (attention + feed-forward)
                   -> probabilities over the vocabulary for the next token
                   -> sample a token, append it, repeat
```

## Key terms

| Term | Meaning |
|---|---|
| **Token** | A word piece; English averages about 0.75 words per token |
| **Parameters** | The learned weights, from ~1B (on-device) to over 1T |
| **Context window** | How many tokens the model can attend to at once; now 128K to over 1M |
| **Mixture of Experts (MoE)** | Only a few "expert" sub-networks run per token, so a huge model costs less per token |
| **Temperature** | Randomness when sampling the next token |
| **Reasoning model** | Trained to think step by step before answering; uses more tokens for harder problems |

## How an LLM is trained

1. **Pretraining**: next-token prediction on trillions of tokens of web text, books and code.
2. **Supervised fine-tuning**: examples of good instruction-following.
3. **Reinforcement learning** (from human or AI feedback, or from verifiable rewards such as passing tests) to make it more helpful, honest and better at reasoning.

## Making LLMs useful in products

- **RAG (retrieval-augmented generation)**: fetch relevant documents and put them in the prompt, so answers are grounded in current or private data.
- **Tool use**: let the model call search, code execution or APIs; the basis of agents.
- **Fine-tuning / LoRA**: adapt a model to a domain or style cheaply.

## Limits

- Hallucination, especially on niche facts.
- Cost and latency grow with model size and context length.
- Attention cost grows quickly with context; long-context serving needs lots of memory for the KV cache.

## Common mistakes

- Assuming parameters equal knowledge or intelligence; data quality and training method matter as much.
- Treating the context window as memory that persists between sessions.
- Ignoring tokenisation effects (counting, spelling, non-English text use more tokens).

## Follow-up questions

- [What is the transformer architecture?](/interview/transformer-architecture/)
- [Training vs inference](/interview/ai-training-vs-inference/)
- [What is agentic AI?](/interview/agentic-ai/)
