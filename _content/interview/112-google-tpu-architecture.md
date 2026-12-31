---
title: What is a Google TPU, and how is it different from a GPU?
slug: google-tpu-architecture
topic: AI & machine learning
level: Mid
description: Google TPUs explained - tensor processing units built around large matrix units (systolic arrays), HBM, a vector unit and SparseCores, TPU pods linked by inter-chip interconnect and optical circuit switches, how they are programmed through XLA with JAX or PyTorch, and how they compare with NVIDIA GPUs.
answer: A TPU (tensor processing unit) is Google's custom AI accelerator. Each chip is built around matrix multiply units implemented as systolic arrays, plus vector and scalar units and HBM memory. Thousands of TPUs are connected into pods by a dedicated inter-chip interconnect, with optical circuit switches to reconfigure the topology. Programs are compiled by XLA from JAX, TensorFlow or PyTorch. TPUs give up some of the GPU's general-purpose flexibility in exchange for efficiency at large-scale matrix math, and they are available only through Google Cloud.
field_note:
---

## Inside a TPU chip

| Unit | Role |
|---|---|
| Matrix multiply units (MXU) | Large systolic arrays doing BF16/INT8/FP8 multiply-accumulate |
| Vector unit | Activations, normalisation, element-wise ops |
| Scalar unit | Control flow, address calculation |
| HBM | High-bandwidth memory for weights and activations |
| SparseCore (recent generations) | Accelerates embedding lookups used in recommender models |
| ICI links | Chip-to-chip interconnect for scaling to pods |

## TPU vs GPU

| | TPU | NVIDIA GPU |
|---|---|---|
| Design | Fixed-function matrix units, compiler-scheduled | Many SMs with CUDA cores and Tensor Cores, hardware-scheduled threads |
| Programming | XLA compiler (JAX, PyTorch/XLA, TensorFlow) | CUDA, cuDNN, PyTorch, JAX, Triton and more |
| Scale-up | ICI torus topologies, pods of thousands of chips | NVLink domains (e.g. 72 GPUs), then InfiniBand or Ethernet |
| Availability | Google Cloud only | Every cloud, on-premises |
| Flexibility | Best for dense tensor workloads | Broad: graphics, HPC, custom kernels |

## Pods and optical switching

TPU pods connect chips in 3D torus layouts. Google uses optical circuit switches (mirrors that redirect light) to reconnect slices of a pod, route around failures and build different topologies for different jobs.

## Generations

Google has shipped many generations since the first inference-only TPU in 2015 (v2 through v5, Trillium as the sixth, and Ironwood as the seventh, aimed at inference). Gemini models are trained and served on TPUs, and some outside AI labs rent large TPU capacity too.

## Common mistakes

- Thinking TPUs are only for TensorFlow; JAX and PyTorch/XLA are common.
- Comparing chip-level FLOPS without considering pod-scale networking and software.
- Assuming custom kernels port easily; TPU performance depends on the XLA compiler.

## Follow-up questions

- [What is a systolic array?](/interview/systolic-array/)
- [What are AI chips and accelerators?](/interview/ai-chips-accelerators/)
- [ASIC vs FPGA vs GPU](/interview/asic-vs-fpga-vs-gpu/)
