---
title: What is generative AI, and how does it work?
slug: generative-ai
topic: AI & machine learning
level: Junior
description: Generative AI explained - models that create text, images, audio, video and code, how LLMs predict tokens, how diffusion models generate images, pretraining and fine-tuning, multimodal models, limitations like hallucination, and the hardware it runs on.
answer: Generative AI is a class of models that create new content - text, code, images, audio, video - instead of only classifying or predicting a number. Large language models generate text one token at a time by predicting the most likely next token, learned from huge amounts of training data. Image and video generators mostly use diffusion models that start from noise and remove it step by step, guided by a text prompt. These models are pretrained on massive datasets on GPU clusters, then fine-tuned to follow instructions.
field_note:
---

## Generative vs traditional AI

| | Traditional (discriminative) | Generative |
|---|---|---|
| Output | A label or number ("spam", "cat", 0.87) | New content (a paragraph, an image) |
| Examples | Fraud detection, image classification | ChatGPT, Claude, Gemini, Midjourney, Sora |
| Learns | Boundaries between classes | The distribution of the data itself |

## The main model families

| Family | Generates | How |
|---|---|---|
| **LLMs** (transformers) | Text, code | Predicts the next token repeatedly |
| **Diffusion models** | Images, video, audio | Learns to remove noise; generation runs that in reverse from pure noise |
| **Multimodal models** | Text from images, images from text, speech | Shared transformer over several input types |
| GANs (older) | Images | Generator and discriminator networks compete |

## How a model is built

1. **Pretraining**: learn from trillions of tokens (or billions of images) to predict missing or next data. Takes thousands of GPUs for weeks to months.
2. **Fine-tuning**: train on instructions and examples so it follows requests.
3. **Alignment**: reinforcement learning from human or AI feedback so outputs are helpful and safe.
4. **Inference**: serve it to users, which is where most ongoing compute goes.

## Limitations

- **Hallucination**: produces confident but false statements, because it generates plausible text rather than looking facts up. Retrieval (RAG) and tools reduce this.
- **Knowledge cutoff**: knows nothing after its training data unless given search or documents.
- **Cost**: large models need expensive GPUs and lots of power to train and serve.
- **Copyright, bias and misuse** concerns around training data and outputs.

## Where it is going

From single answers to **agentic AI** - models that plan and use tools to finish multi-step tasks - and to multimodal models that see, hear and speak.

## Common mistakes

- Treating a model's output as a database lookup.
- Confusing generative AI with all of AI; most deployed ML is still classification and prediction.
- Assuming bigger is always better; smaller tuned models often win on cost and latency.

## Follow-up questions

- [What is a large language model?](/interview/large-language-models/)
- [What is agentic AI?](/interview/agentic-ai/)
- [What is the transformer architecture?](/interview/transformer-architecture/)
