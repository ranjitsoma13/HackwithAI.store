---
title: What is a mixture-of-experts (MoE) model?
slug: mixture-of-experts
topic: AI & machine learning
level: Mid
description: Mixture-of-experts models explained - replacing one large feed-forward layer with many expert networks and a router, sparse activation (total vs active parameters), top-k routing and load balancing, expert parallelism and all-to-all communication, memory requirements, and why many frontier and open models use MoE.
answer: A mixture-of-experts model replaces some dense layers - usually the feed-forward blocks in a transformer - with many smaller "expert" networks and a router. For each token, the router picks a few experts (for example 2 or 8 out of dozens or hundreds), so only a fraction of the model's parameters do work per token. That gives the quality of a very large model at the compute cost of a much smaller one. The catch is memory: all experts must be loaded, and spreading experts across GPUs requires fast all-to-all communication.
field_note:
---

## How it works

```
token -> attention -> router -> picks top-k experts -> weighted sum of expert outputs -> next layer
```

| Term | Meaning |
|---|---|
| Total parameters | All experts plus shared layers |
| Active parameters | What one token actually uses |
| Top-k | Number of experts chosen per token |
| Shared experts | Experts every token uses, plus routed ones (used in DeepSeek-style designs) |

Example: a model with hundreds of billions of total parameters may use only a few tens of billions per token.

## Benefits

- Much lower training and inference FLOPs per token for a given quality.
- Experts can specialise (syntax, code, languages), though specialisation is not always human-interpretable.

## Challenges

- **Memory**: every expert must sit in GPU memory (or be offloaded).
- **Load balancing**: routers tend to overuse some experts; auxiliary losses or bias terms keep usage even.
- **Communication**: with expert parallelism, tokens travel to the GPUs holding their experts and back (all-to-all), which needs high-bandwidth interconnects like NVLink domains.
- **Batching**: each expert sees a smaller, uneven batch, reducing GPU efficiency.

## Serving

Inference engines group tokens per expert, place experts across GPUs, and overlap communication with compute. Large NVLink domains (such as NVL72) help MoE serving because all-to-all stays on NVLink.

## Common mistakes

- Sizing hardware by active parameters only.
- Assuming MoE is always cheaper to serve; at low traffic, memory cost dominates.

## Follow-up questions

- [What is the transformer architecture?](/interview/transformer-architecture/)
- [Data, tensor and pipeline parallelism](/interview/data-tensor-pipeline-parallelism/)
- [How does an NVL72 rack work?](/interview/nvlink-switch-and-nvl72/)
