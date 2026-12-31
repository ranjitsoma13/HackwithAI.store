---
title: What is the AI infrastructure stack, from chips to applications?
slug: ai-infrastructure
topic: Emerging tech
level: Mid
description: AI infrastructure explained layer by layer - power and facilities, accelerators and memory, servers and rack-scale systems, networking, storage, cluster orchestration (Kubernetes, Slurm), frameworks and compilers, inference serving, MLOps and observability, and what each layer means for engineers.
answer: AI infrastructure is everything needed to train and run AI models at scale, stacked in layers. At the bottom are power, cooling and data center buildings; then accelerators (GPUs, TPUs, ASICs) with HBM memory; servers and rack-scale systems; scale-up links like NVLink and scale-out networks; storage for data and checkpoints. On top run cluster schedulers, frameworks such as PyTorch and JAX, compilers and kernels, inference servers and MLOps tools. Bottlenecks move between layers, so good infrastructure engineers understand the whole stack.
field_note:
---

## The stack

| Layer | Examples | Key concern |
|---|---|---|
| Applications and agents | Chat assistants, coding agents, copilots | User experience, cost per task |
| Model serving | vLLM, TensorRT-LLM, SGLang, Triton Inference Server | Latency, throughput, cost per token |
| Training frameworks | PyTorch, JAX, Megatron, DeepSpeed | Parallelism strategy, stability |
| Compilers and kernels | CUDA, cuDNN, NCCL, XLA, Triton, ROCm | Hardware utilisation |
| Orchestration | Kubernetes, Slurm, Ray | Scheduling, fault tolerance |
| Storage | Parallel file systems, object storage, NVMe | Data throughput, checkpoint speed |
| Networking | NVLink, InfiniBand, RoCE Ethernet, 800G optics | Collective performance, congestion |
| Systems | HGX servers, NVL72 racks, TPU pods | Density, reliability |
| Chips and memory | GPUs, TPUs, ASICs, HBM | Compute, bandwidth, capacity |
| Facilities | Power, liquid cooling, buildings | Megawatts, PUE, time to build |

## Where the bottlenecks have been

- **2023-2025**: GPU supply, then HBM and CoWoS packaging.
- **Now**: power and data center construction, plus networking at very large scale.
- **Always**: software efficiency. Many clusters run well below peak because of communication stalls, poor kernels or failures.

## Key metrics

- **MFU (model FLOPs utilisation)**: how much of the hardware's peak a training job actually uses.
- **Goodput**: useful training progress after counting failures and restarts.
- **Tokens per second per GPU**, **time to first token**, and **cost per million tokens** for inference.
- **Power per rack** and **PUE** for facilities.

## Reliability at scale

Large clusters see hardware faults every few hours. Infrastructure needs automatic health checks, fast checkpointing, job restart, spare capacity and good telemetry (GPU errors, NVLink and network counters, temperatures).

## Common mistakes

- Buying accelerators without matching network, storage and power.
- Measuring peak FLOPS instead of achieved utilisation.
- Treating training and inference infrastructure as the same problem.

## Follow-up questions

- [What is inside an AI data center?](/interview/ai-data-center/)
- [What are AI chips and accelerators?](/interview/ai-chips-accelerators/)
- [What is AI cloud computing?](/interview/ai-cloud-computing/)
