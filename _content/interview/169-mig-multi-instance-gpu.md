---
title: What is MIG (Multi-Instance GPU)?
slug: mig-multi-instance-gpu
topic: GPUs & NVIDIA
level: Mid
description: NVIDIA Multi-Instance GPU explained - partitioning an A100, H100, H200 or Blackwell GPU into up to seven isolated instances with dedicated SMs, L2 slices and memory, MIG profiles, hardware isolation vs time-slicing and MPS, Kubernetes integration, use cases for inference and multi-tenant clusters, and limitations.
answer: MIG splits one data center GPU into up to seven smaller, fully isolated GPU instances. Each instance gets its own SMs, slice of L2 cache, memory controllers and portion of memory, so one tenant's job can't slow down or read another's. That's different from time-slicing, where workloads take turns on the whole GPU, and from MPS, which shares SMs between processes without full isolation. MIG suits running many small inference services or giving several users a guaranteed share of an expensive GPU.
field_note:
---

## Sharing options compared

| | Time-slicing | MPS | MIG |
|---|---|---|---|
| How | Contexts take turns | Processes share SMs concurrently | Hardware partitions |
| Memory isolation | No | Limited | Yes |
| Performance isolation | No | Partial | Yes (dedicated SMs, L2, bandwidth) |
| Fault isolation | Weak | Weak | Strong |
| Granularity | Any | Any | Fixed profiles |

## Profiles (H100 80 GB example)

| Profile | Compute share | Memory |
|---|---|---|
| 1g.10gb | 1/7 | 10 GB |
| 2g.20gb | 2/7 | 20 GB |
| 3g.40gb | 3/7 | 40 GB |
| 7g.80gb | Whole GPU | 80 GB |

Profiles can be mixed (for example 3g + 2g + 2 x 1g) within limits.

## Using it

```bash
sudo nvidia-smi -i 0 -mig 1                 # enable MIG mode
sudo nvidia-smi mig -cgi 1g.10gb,1g.10gb -C  # create instances
nvidia-smi -L                               # list MIG devices
```

In Kubernetes, the NVIDIA device plugin and GPU Operator expose MIG instances as schedulable resources.

## Use cases

- Many small models or low-traffic inference endpoints.
- Notebooks and development environments for multiple users.
- Guaranteed quality of service in multi-tenant clouds.

## Limitations

- Fixed partition sizes; repartitioning requires idle instances.
- No NVLink peer-to-peer between instances; not for large multi-GPU training.
- Not available on GeForce cards.

## Common mistakes

- Using MIG for jobs that need the whole GPU's memory bandwidth.
- Confusing MIG with vGPU (which virtualises GPUs for VMs, optionally on top of MIG).

## Follow-up questions

- [Consumer vs data center GPUs](/interview/consumer-vs-datacenter-gpu/)
- [What is serverless inference?](/interview/serverless-inference/)
- [Slurm vs Kubernetes for AI](/interview/slurm-vs-kubernetes-for-ai/)
