---
title: How is GPU cloud capacity priced? On-demand, reserved, spot and per-token
slug: gpu-cloud-pricing-models
topic: AI & machine learning
level: Junior
description: GPU cloud pricing explained - on-demand per-hour pricing, reserved capacity and committed contracts, spot or preemptible instances, GPU-hour vs per-token API pricing, hidden costs (storage, networking egress, idle time), utilisation, and how to choose for training, fine-tuning and inference.
answer: GPU clouds sell capacity in a few ways. On-demand instances are billed by the hour or second with no commitment but cost the most and may be unavailable at busy times. Reserved or committed capacity - often months or years for whole clusters - gives lower rates and guaranteed access. Spot or preemptible instances are much cheaper but can be taken back at short notice, which suits fault-tolerant jobs. For inference, many teams skip renting GPUs and pay per token through model APIs. Real cost also depends on utilisation, storage, networking and engineering time.
field_note:
---

## Pricing models

| Model | Commitment | Price | Risk | Good for |
|---|---|---|---|---|
| On-demand | None | Highest | Availability | Short experiments, bursts |
| Reserved / committed | Months-years | Lower | Paying for idle time | Steady training and serving |
| Spot / preemptible | None | Much lower | Interruption | Checkpointed training, batch inference |
| Per-token API | None | Per million tokens | Vendor dependence | Inference without managing GPUs |
| Dedicated endpoints | Hourly per model replica | Medium | Capacity planning | Predictable private inference |

## Hidden costs

- Persistent storage and fast file systems for datasets and checkpoints.
- Data egress fees when moving data out.
- Idle GPUs during debugging, queueing or low traffic.
- Networking tiers (InfiniBand/RoCE clusters cost more than single instances).
- Engineering time for drivers, orchestration and failures.

## Utilisation is everything

`effective cost per useful GPU-hour = price / utilisation`

A cheap reserved cluster at 40% utilisation can cost more per unit of work than on-demand at 90%.

## Choosing

- **Large pre-training**: reserved clusters with fast interconnect.
- **Fine-tuning and research**: on-demand or spot with checkpoints.
- **Inference**: per-token APIs for variable traffic; dedicated GPUs when traffic is high and steady, or for privacy and customisation.

## Common mistakes

- Comparing hourly GPU prices without checking interconnect, storage and availability.
- Running spot jobs without frequent checkpoints.

## Follow-up questions

- [What is AI cloud computing?](/interview/ai-cloud-computing/)
- [What is serverless inference?](/interview/serverless-inference/)
- [What is the KV cache?](/interview/kv-cache/)
