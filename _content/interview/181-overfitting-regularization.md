---
title: What is overfitting, and how do you prevent it?
slug: overfitting-regularization
topic: AI & machine learning
level: Junior
description: Overfitting explained - when a model memorises training data instead of learning patterns, spotting it with training vs validation curves, underfitting, the bias-variance trade-off, and fixes (more data, augmentation, regularisation, dropout, weight decay, early stopping, simpler models, cross-validation), plus data leakage.
answer: A model overfits when it learns the training data too well - including its noise and quirks - so it scores highly on training examples but poorly on new data. You spot it when training loss keeps falling while validation loss stops improving or rises. The fixes are to give the model more or more varied data, limit its effective complexity with regularisation (weight decay, dropout), stop training at the best validation point, or use a simpler model. The opposite problem, underfitting, means the model is too simple to capture the pattern at all.
field_note:
---

## Diagnosing

| Training error | Validation error | Diagnosis |
|---|---|---|
| High | High | Underfitting: model too simple or undertrained |
| Low | Much higher | Overfitting |
| Low | Low, close to training | Good fit |

Always keep a validation set the model never trains on, and a final test set used only once.

## Fixes for overfitting

| Technique | How it helps |
|---|---|
| More data | Harder to memorise; patterns generalise |
| Data augmentation | Random crops, flips, noise, paraphrases create variety |
| Weight decay (L2) | Penalises large weights |
| Dropout | Randomly disables neurons during training |
| Early stopping | Stop when validation loss stops improving |
| Smaller model or fewer features | Less capacity to memorise |
| Cross-validation | Better estimate of generalisation on small datasets |

## Data leakage

Validation looks great but production fails when information from the test set leaks into training: duplicates across splits, features computed using future data, or normalisation fitted on the whole dataset. It looks like a perfect model but is really a broken evaluation.

## Large models

Very large neural networks trained on huge datasets often generalise well even when they could memorise. Overfitting still appears in fine-tuning on small datasets: watch validation metrics and use small learning rates and few epochs.

## Common mistakes

- Tuning hyperparameters on the test set.
- Random splits for time-series data, which leak the future.

## Follow-up questions

- [How do neural networks learn?](/interview/backpropagation-gradient-descent/)
- [Machine learning vs deep learning](/interview/machine-learning-vs-deep-learning/)
- [How are LLMs trained?](/interview/llm-pretraining-fine-tuning-rlhf/)
