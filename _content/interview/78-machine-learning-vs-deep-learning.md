---
title: Machine learning vs deep learning - what is the difference?
slug: machine-learning-vs-deep-learning
topic: AI & machine learning
level: Junior
description: Machine learning vs deep learning explained - AI, ML and DL as nested fields, supervised, unsupervised and reinforcement learning, classic algorithms vs neural networks, feature engineering vs learned features, data and compute needs, and when each is the right tool.
answer: Machine learning is the broad field of systems that learn patterns from data instead of following hand-written rules. Deep learning is a subset that uses neural networks with many layers, which learn their own features directly from raw data such as pixels, audio or text. Classic ML (linear models, decision trees, gradient boosting) works well on structured, tabular data with less compute. Deep learning dominates images, speech and language but needs much more data and GPU power.
field_note:
---

## How they nest

```
Artificial intelligence  (any technique making machines act intelligently, including rules)
 └─ Machine learning     (learn from data)
     └─ Deep learning    (many-layer neural networks)
         └─ Generative AI / LLMs (large deep-learning models that generate content)
```

## Side by side

| | Classic machine learning | Deep learning |
|---|---|---|
| Models | Linear/logistic regression, decision trees, random forests, gradient boosting (XGBoost), SVMs, k-means | CNNs, RNNs, transformers, diffusion models |
| Features | Often engineered by humans | Learned automatically from raw data |
| Data needed | Hundreds to millions of rows | Millions to trillions of examples |
| Hardware | CPU is often enough | GPUs or accelerators |
| Interpretability | Often easier | Harder ("black box") |
| Best at | Tabular business data, forecasting, fraud scoring | Vision, speech, language, generation |

## Types of learning (apply to both)

- **Supervised**: learn from labelled examples (email → spam or not).
- **Unsupervised**: find structure without labels (clustering customers).
- **Self-supervised**: create labels from the data itself (predict the next word); how LLMs are pretrained.
- **Reinforcement learning**: learn by trial and reward (game playing, robot control, LLM fine-tuning).

## How a neural network learns, briefly

Layers of weighted sums and non-linear functions transform the input. A loss function measures the error, **backpropagation** computes how each weight affects it, and **gradient descent** nudges every weight to reduce it. Repeat over the data many times.

## Choosing

- Spreadsheet-like data with clear columns: start with gradient-boosted trees.
- Images, audio, text, or very large datasets: deep learning.
- Little data: classic ML, or fine-tune a pretrained deep model.

## Common mistakes

- Using deep learning on small tabular datasets where XGBoost wins.
- Saying AI and ML are the same; rule-based systems are AI but not ML.
- Forgetting data quality matters more than model choice in most projects.

## Follow-up questions

- [What is the transformer architecture?](/interview/transformer-architecture/)
- [What is generative AI?](/interview/generative-ai/)
- [Training vs inference](/interview/ai-training-vs-inference/)
