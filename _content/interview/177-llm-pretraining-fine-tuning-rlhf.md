---
title: How are LLMs trained? Pre-training, fine-tuning and RLHF explained
slug: llm-pretraining-fine-tuning-rlhf
topic: AI & machine learning
level: Mid
description: The LLM training pipeline explained - pre-training on trillions of tokens with next-token prediction, supervised fine-tuning on instructions, preference tuning (RLHF, DPO), reinforcement learning with verifiable rewards for reasoning, LoRA and parameter-efficient fine-tuning, data quality, and compute scale.
answer: LLMs are trained in stages. Pre-training teaches a transformer to predict the next token over trillions of tokens of text and code, building broad knowledge and skills; it is by far the most expensive stage. Supervised fine-tuning then trains on example conversations so the model follows instructions. Preference tuning - reinforcement learning from human feedback (RLHF) or simpler methods like DPO - shapes it toward helpful, safe answers. Newer reasoning models add large-scale reinforcement learning on tasks with checkable answers, such as maths and code. Companies and individuals then adapt models cheaply with techniques like LoRA.
field_note:
---

## The stages

| Stage | Data | Goal | Relative cost |
|---|---|---|---|
| Pre-training | Trillions of tokens (web, books, code) | General knowledge and language | Highest (thousands of GPUs for weeks-months) |
| Mid-training / continued pre-training | Curated high-quality or long-context data | Improve specific skills, extend context | Medium |
| Supervised fine-tuning (SFT) | Instruction-response examples | Follow instructions, use chat format | Low |
| Preference tuning (RLHF, DPO) | Human or AI preference comparisons | Helpfulness, safety, style | Low-medium |
| RL for reasoning | Problems with verifiable answers | Better multi-step reasoning | Medium-high and growing |

## RLHF in brief

1. Collect comparisons: which of two answers is better.
2. Train a reward model to predict those preferences.
3. Optimise the LLM to produce answers the reward model scores highly (e.g. PPO), with a penalty for drifting too far from the original model.

DPO skips the separate reward model by optimising directly on preference pairs.

## Parameter-efficient fine-tuning

- **LoRA**: freeze the model, train small low-rank matrices added to weight layers; a fraction of the memory.
- **QLoRA**: LoRA on a 4-bit quantized base model, letting large models be fine-tuned on one GPU.

## What matters most

Data quality and mixture, scale of compute, and evaluation. Fine-tuning is good for style, format and narrow skills; it is not a reliable way to add lots of new facts (use RAG).

## Common mistakes

- Thinking fine-tuning changes the base knowledge cheaply.
- Over-training on small datasets, which causes forgetting of general skills.

## Follow-up questions

- [What is tokenization?](/interview/tokenization/)
- [What is backpropagation?](/interview/backpropagation-gradient-descent/)
- [What is RAG?](/interview/rag-retrieval-augmented-generation/)
