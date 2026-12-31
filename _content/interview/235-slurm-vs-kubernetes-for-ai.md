---
title: Slurm vs Kubernetes for AI workloads - which should you use?
slug: slurm-vs-kubernetes-for-ai
topic: Emerging tech
level: Mid
description: Slurm vs Kubernetes for AI compared - batch job scheduling with gang scheduling, partitions and fair-share in Slurm, container orchestration and services in Kubernetes, GPU scheduling, topology awareness, multi-node training, inference serving, hybrid approaches (Slurm on Kubernetes, Kueue, Volcano), and how teams choose.
answer: Slurm is the traditional HPC batch scheduler: users submit jobs requesting nodes and GPUs, and Slurm queues them, starts all parts of a multi-node job together, enforces fair-share between teams and is topology-aware. It's the standard for large training runs. Kubernetes orchestrates containers and long-running services with autoscaling, rolling updates and rich networking, making it the natural home for inference and ML platforms, but it needed add-ons like Kueue or Volcano for batch-style gang scheduling and quotas. Many AI organisations use both, or run Slurm-style scheduling on Kubernetes.
field_note:
---

## Comparison

| | Slurm | Kubernetes |
|---|---|---|
| Model | Batch jobs in queues | Declarative pods, services, controllers |
| Gang scheduling | Native | Via Kueue, Volcano, JobSet, LeaderWorkerSet |
| Fair-share, quotas, priorities | Mature | Kueue, ResourceQuotas |
| Topology awareness | Strong (switch-aware placement) | Improving (topology-aware scheduling plugins) |
| Long-running services | Awkward | Native |
| Autoscaling | Limited | Native |
| Containers | Supported (Pyxis/Enroot, Apptainer) | Native |
| User experience | sbatch/srun, shared file systems | kubectl/YAML, platform UIs |

## Typical usage

- **Large pre-training runs**: Slurm (or Slurm-like schedulers) on bare-metal clusters with InfiniBand.
- **Inference and model serving**: Kubernetes.
- **Fine-tuning, experiments, pipelines**: either; Kubernetes if the platform team already runs it.

## Hybrid options

- Slurm running on Kubernetes-managed infrastructure (for example Slinky and similar operators).
- Kubernetes batch stack: Kueue + JobSet + MPI/PyTorch operators.
- Separate clusters with shared storage and identity.

## Example Slurm job

```bash
#!/bin/bash
#SBATCH --nodes=16
#SBATCH --gpus-per-node=8
#SBATCH --time=48:00:00
srun python train.py --config big.yaml
```

## Choosing

- Existing team skills and tooling matter more than features.
- Need for services and autoscaling favours Kubernetes.
- Very large tightly coupled jobs with strict placement favour Slurm.

## Common mistakes

- Running multi-node training on Kubernetes without gang scheduling, causing partial starts and deadlocked GPUs.
- Ignoring health checks and automatic node draining for failing GPUs in either system.

## Follow-up questions

- [Kubernetes at the edge](/interview/kubernetes-at-the-edge/)
- [Data, tensor and pipeline parallelism](/interview/data-tensor-pipeline-parallelism/)
- [What is an AI supercomputer?](/interview/ai-supercomputer/)
