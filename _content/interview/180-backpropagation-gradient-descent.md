---
title: How do neural networks learn? Backpropagation and gradient descent explained
slug: backpropagation-gradient-descent
topic: AI & machine learning
level: Junior
description: Backpropagation and gradient descent explained simply - loss functions, gradients as the direction of steepest increase, the chain rule propagating errors backward through layers, learning rate, mini-batch stochastic gradient descent, optimizers like Adam, vanishing gradients, and what a training step looks like in PyTorch.
answer: A neural network learns by adjusting its weights to reduce a loss - a number measuring how wrong its predictions are. Backpropagation uses the chain rule from calculus to compute, for every weight, how much the loss would change if that weight changed slightly (its gradient), working backward from the output layer to the input. Gradient descent then nudges each weight a small step in the direction that lowers the loss. Repeating this over millions of mini-batches of data gradually turns random weights into a useful model.
field_note:
---

## One training step

1. **Forward pass**: feed a batch of inputs through the network to get predictions.
2. **Loss**: compare predictions with targets (cross-entropy for classification and LLMs, mean squared error for regression).
3. **Backward pass**: backpropagation computes the gradient of the loss with respect to every weight.
4. **Update**: `w = w - learning_rate x gradient` (or a smarter optimizer rule).

```python
for x, y in loader:
    pred = model(x)
    loss = loss_fn(pred, y)
    loss.backward()        # backpropagation
    optimizer.step()       # gradient descent update
    optimizer.zero_grad()
```

## Key ideas

| Term | Meaning |
|---|---|
| Learning rate | Step size; too large diverges, too small learns slowly |
| Mini-batch SGD | Estimate gradients from a small batch instead of the whole dataset |
| Epoch | One pass over the training data |
| Adam / AdamW | Optimizers that adapt step size per weight using gradient history; the default for transformers |
| Learning-rate schedule | Warm-up then decay for stable training |

## Problems and fixes

- **Vanishing/exploding gradients** in deep networks: residual connections, normalisation layers, careful initialisation, gradient clipping.
- **Local minima and saddle points**: in practice, large networks with SGD-style noise train well.
- **Memory**: backprop stores activations from the forward pass; activation checkpointing trades compute for memory.

## Why GPUs

Forward and backward passes are mostly matrix multiplications; the backward pass costs roughly twice the forward pass.

## Common mistakes

- Forgetting to zero gradients between steps.
- Tuning everything except the learning rate, which matters most.

## Follow-up questions

- [Machine learning vs deep learning](/interview/machine-learning-vs-deep-learning/)
- [What is overfitting?](/interview/overfitting-regularization/)
- [What is the difference between training and inference?](/interview/ai-training-vs-inference/)
