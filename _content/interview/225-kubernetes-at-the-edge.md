---
title: How do you run Kubernetes at the edge?
slug: kubernetes-at-the-edge
topic: Emerging tech
level: Mid
description: Kubernetes at the edge explained - why edge sites differ from cloud clusters (limited hardware, intermittent connectivity, no on-site staff), lightweight distributions (K3s, MicroK8s, k0s), single-node vs small clusters, fleet management with GitOps, KubeEdge and offline autonomy, GPUs for edge AI, security, and updates.
answer: Edge sites such as stores, factories, cell towers and vehicles often have one or a few small servers, unreliable network links and nobody on site to fix things. Running Kubernetes there gives the same deployment model as the cloud, but it needs lightweight distributions like K3s, MicroK8s or k0s that use less memory, single-node or three-node clusters, and central fleet management - usually GitOps tools that pull configuration when connectivity allows. Projects like KubeEdge keep workloads running when sites are offline. Security, remote updates and recovery from failures are the main operational challenges.
field_note:
---

## Edge vs cloud constraints

| | Cloud cluster | Edge site |
|---|---|---|
| Hardware | Many large nodes | 1-3 small nodes, sometimes ARM |
| Network | Fast, reliable | Limited, intermittent |
| Staff | Operators nearby | None on site |
| Scale | Few large clusters | Hundreds to thousands of small clusters |
| Physical security | Data center | Exposed locations |

## Lightweight distributions

| Distribution | Notes |
|---|---|
| K3s | Single binary, SQLite or embedded etcd, popular at the edge |
| MicroK8s | Snap-based, add-ons |
| k0s | Single binary, minimal host dependencies |
| KubeEdge | Cloud control plane, edge nodes keep running offline |

## Fleet management

- **GitOps** (Argo CD, Flux, Rancher Fleet): each site pulls desired state from Git; works with intermittent connectivity.
- Staged rollouts: canary sites first, automatic rollback.
- Central observability with local buffering of logs and metrics.

## Edge AI

- GPU operator or device plugins expose GPUs/NPUs to pods.
- Models pulled from a registry and cached locally.
- Inference must keep running if the uplink fails.

## Security

- Disk encryption, secure boot and TPM-based identity.
- Minimal OS images (immutable, A/B updates).
- Zero-trust networking back to the central control plane.

## Common mistakes

- Treating each edge site like a pet requiring manual fixes.
- Designs that fail when the WAN link drops.

## Follow-up questions

- [What is edge computing?](/interview/edge-computing/)
- [What is multi-access edge computing?](/interview/multi-access-edge-computing-mec/)
- [Slurm vs Kubernetes for AI](/interview/slurm-vs-kubernetes-for-ai/)
