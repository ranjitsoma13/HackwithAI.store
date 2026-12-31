---
title: What is a DPU or SmartNIC?
slug: dpu-smartnic
topic: Computer hardware
level: Mid
description: DPUs and SmartNICs explained - network cards with on-board CPU cores and accelerators, offloading networking, storage and security from host CPUs, NVIDIA BlueField, AMD Pensando, Intel IPUs, AWS Nitro, use in cloud isolation and AI clusters (SuperNICs), and how they are programmed.
answer: A SmartNIC is a network card that can process packets itself instead of handing everything to the host CPU. A DPU (data processing unit) goes further: it adds its own Arm cores, memory and hardware accelerators, effectively a small computer on the NIC. DPUs offload virtual switching, firewalling, encryption, storage protocols such as NVMe over Fabrics, and telemetry, freeing host CPU cores and isolating infrastructure software from tenants. Examples include NVIDIA BlueField, AMD Pensando, Intel IPU and AWS Nitro cards.
field_note:
---

## NIC generations

| Type | What it does |
|---|---|
| Basic NIC | Sends and receives packets; checksum and segmentation offloads |
| SmartNIC | Programmable packet processing (FPGA or ASIC pipelines) |
| DPU / IPU | SmartNIC + general-purpose cores, memory and accelerators; runs its own OS |
| SuperNIC (AI) | NIC optimised for GPU-to-GPU RDMA traffic in AI clusters (e.g. ConnectX-8) |

## What gets offloaded

- **Networking**: virtual switches (OVS), overlay networks (VXLAN), load balancing.
- **Security**: firewalls, IPsec/TLS encryption, tenant isolation.
- **Storage**: NVMe-oF initiators/targets, compression, presenting remote storage as local NVMe devices.
- **Telemetry and control**: monitoring and the cloud control plane.

## Why clouds use them

AWS Nitro moved hypervisor, networking and storage functions onto dedicated cards, so nearly all host CPU cores can be sold to customers and the infrastructure is isolated from tenant code. Other clouds follow similar designs.

## In AI clusters

- DPUs on the frontend/storage network handle tenant isolation and storage.
- High-speed NICs on the backend network handle RDMA between GPUs.

## Programming

Vendor SDKs (NVIDIA DOCA, AMD Pensando SDK), DPDK, P4 for packet pipelines, and Linux running on the DPU's Arm cores.

## Common mistakes

- Expecting a DPU to speed up every workload; gains are in infrastructure overhead and isolation.
- Underestimating the operational complexity of a second OS per server.

## Follow-up questions

- [What is RDMA and RoCE?](/interview/rdma-and-roce/)
- [What is NVMe over Fabrics?](/interview/nvme-over-fabrics/)
- [What hardware goes into a data center server?](/interview/data-center-hardware/)
