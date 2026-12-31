---
title: What is the transformer architecture, and how does attention work?
slug: transformer-architecture
topic: AI & machine learning
level: Mid
description: The transformer architecture explained - embeddings, self-attention with queries, keys and values, multi-head attention, feed-forward layers, residual connections and normalisation, positional encoding, encoder vs decoder models, the KV cache, and why transformers suit GPUs.
answer: A transformer processes a sequence of tokens with stacked layers that each contain self-attention and a feed-forward network. In self-attention, every token produces a query, key and value vector; comparing a token's query with all keys gives weights that decide how much of each other token's value to mix in. That lets any token use information from any other in one step, and because it is all matrix multiplication it runs in parallel on GPUs. Introduced in 2017 ("Attention Is All You Need"), it underlies LLMs and most modern AI.
field_note:
---

## One transformer layer

```
x -> LayerNorm -> Multi-head self-attention -> + x (residual)
  -> LayerNorm -> Feed-forward network (MLP) -> + (residual) -> next layer
```

A model stacks dozens to over a hundred such layers.

## Self-attention step by step

1. Each token vector is multiplied by three learned matrices to get **Q** (query), **K** (key) and **V** (value).
2. Scores = Q · Kᵀ / √d: how relevant each token is to each other token.
3. Softmax turns scores into weights; in decoder models a **causal mask** hides future tokens.
4. Output = weights · V: each token becomes a weighted mix of the values it attends to.

**Multi-head attention** runs several of these in parallel with different matrices, so heads can track different relationships (syntax, coreference, position).

## Other pieces

- **Embeddings** map tokens to vectors.
- **Positional information** (RoPE in most current LLMs) tells the model token order, since attention by itself ignores it.
- **Feed-forward layers** hold much of the model's "knowledge"; in **mixture-of-experts** models they are split into experts and only a few run per token.

## Encoder, decoder, both

| Type | Example | Use |
|---|---|---|
| Encoder-only | BERT | Understanding, classification, embeddings |
| Decoder-only | GPT, Claude, Llama | Text generation (most LLMs) |
| Encoder-decoder | T5, original transformer | Translation, summarisation |

## Why it suits hardware - and its costs

- Almost everything is **matrix multiplication**, ideal for Tensor Cores.
- Attention cost grows with the **square of sequence length**, so long contexts are expensive. FlashAttention reduces memory traffic; other variants (grouped-query attention, sliding windows) cut the KV cache size.
- During generation, keys and values of past tokens are stored in the **KV cache**, which dominates memory at long contexts.

## Common mistakes

- Thinking attention "understands" meaning by itself; it is a learned weighting mechanism.
- Forgetting the feed-forward layers hold most of the parameters.
- Ignoring the quadratic cost when reasoning about long-context performance.

## Follow-up questions

- [What is a large language model?](/interview/large-language-models/)
- [What are Tensor Cores?](/interview/tensor-cores/)
- [Machine learning vs deep learning](/interview/machine-learning-vs-deep-learning/)
