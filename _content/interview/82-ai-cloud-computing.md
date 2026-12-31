---
title: What is AI cloud computing, and how do GPU clouds work?
slug: ai-cloud-computing
topic: AI & machine learning
level: Junior
description: AI cloud computing explained - renting GPUs and accelerators from hyperscalers (AWS, Azure, Google Cloud) and GPU clouds (CoreWeave and others), IaaS vs managed AI platforms vs model APIs, pricing models, capacity reservations, data gravity and egress costs, and when to rent vs buy.
answer: AI cloud computing means renting the infrastructure for AI - GPUs, TPUs, high-speed networks and storage - or ready-made AI services from a cloud provider instead of buying hardware. You can rent raw GPU servers by the hour, use managed platforms that handle training and deployment, or simply call hosted models through an API. Hyperscalers (AWS, Microsoft Azure, Google Cloud, Oracle) compete with specialised GPU clouds such as CoreWeave, Lambda and Nebius.
field_note:
---

## Three layers of AI cloud

| Layer | What you get | Examples |
|---|---|---|
| **Infrastructure (IaaS)** | GPU or TPU virtual machines, bare-metal servers, clusters | AWS EC2 P5/P6, Azure ND, Google Cloud A3/A4 and TPU, CoreWeave |
| **Platforms** | Managed training, fine-tuning, deployment, MLOps | Amazon SageMaker and Bedrock, Azure AI Foundry, Vertex AI |
| **Model APIs** | Call a hosted model per token | Anthropic, OpenAI, Google Gemini APIs, open models on hosted endpoints |

## How you pay

- **On-demand**: hourly, most flexible, most expensive, sometimes unavailable for top GPUs.
- **Reserved / committed**: one to three years at a discount; how large training clusters are usually secured.
- **Spot / preemptible**: cheap but can be reclaimed; fine for fault-tolerant jobs.
- **Per token**: for model APIs; no infrastructure to manage.

## Rent vs buy

| Rent (cloud) | Buy (on-premises) |
|---|---|
| Bursty or uncertain demand | GPUs busy most of the time for years |
| Need the newest GPUs quickly | Strict data sovereignty or air-gapped needs |
| No data center space or power | Already have facilities, power and staff |
| Want managed services | Want full control of the stack |

## Things that surprise people

- **Egress fees** for moving data out of a cloud can be large; keep training data near the GPUs ("data gravity").
- **Capacity**: top GPUs can be sold out; large clusters need reservations months ahead.
- **Network matters**: a cluster for distributed training needs InfiniBand or RDMA Ethernet between nodes, not just many separate GPU VMs.
- **Utilisation**: idle reserved GPUs still cost money.

## Common mistakes

- Comparing only hourly GPU prices, ignoring storage, networking and egress.
- Running distributed training on instances without a fast interconnect.
- Using raw GPUs for something a model API would do more cheaply.

## Follow-up questions

- [What is a hyperscale data center?](/interview/hyperscale-data-center/)
- [What is the AI infrastructure stack?](/interview/ai-infrastructure/)
- [How do you choose the best GPU for AI?](/interview/best-gpu-for-ai/)
