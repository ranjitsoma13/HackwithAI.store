---
title: How do diffusion models generate images and video?
slug: diffusion-models
topic: AI & machine learning
level: Mid
description: Diffusion models explained - adding noise in a forward process and learning to remove it, the denoising network (U-Net or diffusion transformer), latent diffusion with a VAE, text conditioning and classifier-free guidance, sampling steps and fast samplers, flow matching, video diffusion, and compute costs.
answer: A diffusion model learns to reverse noise. During training, real images are gradually corrupted with random noise, and a neural network learns to predict and remove that noise at each step. To generate, you start from pure noise and run the network repeatedly, removing a little noise each time until a clean image appears, guided by a text prompt. Most modern systems work in a compressed latent space produced by an autoencoder, use transformers as the denoiser, and need far fewer steps thanks to better samplers and flow-matching training. Video models extend the same idea across frames.
field_note:
---

## Training

1. Take an image (or its latent from a VAE encoder).
2. Pick a random noise level t and add that much Gaussian noise.
3. The model predicts the noise (or the clean image, or a velocity), conditioned on t and the text embedding.
4. Minimise the error between prediction and target.

## Generation

```
random noise -> denoise step -> ... -> denoise step -> latent -> VAE decoder -> image
```

Classic models used ~50 steps; modern samplers and distilled models use 4-30, and some one-step models exist.

## Key components

| Component | Role |
|---|---|
| VAE | Compresses images to latents (e.g. 8x smaller per side) so diffusion is cheaper |
| Denoiser | U-Net (earlier) or diffusion transformer (DiT) |
| Text encoder | CLIP or T5-style models produce prompt embeddings |
| Guidance | Classifier-free guidance strengthens prompt adherence |

## Flow matching

Many recent models (including Stable Diffusion 3 and FLUX) train with flow matching / rectified flow, learning straighter paths from noise to data, which allows fewer sampling steps.

## Video

Video diffusion models denoise 3D latents (space and time) with transformers, needing far more compute and memory; temporal consistency is the main challenge.

## Costs

Each generated image runs the denoiser many times, so inference cost scales with steps and resolution. Distillation, caching and quantisation reduce it.

## Common mistakes

- Thinking diffusion models retrieve stored images; they generate from learned distributions.
- Confusing diffusion with autoregressive LLM generation; both can be transformers but generate differently.

## Follow-up questions

- [What is generative AI?](/interview/generative-ai/)
- [What is the transformer architecture?](/interview/transformer-architecture/)
- [What is RAG?](/interview/rag-retrieval-augmented-generation/)
