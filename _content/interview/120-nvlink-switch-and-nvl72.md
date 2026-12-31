---
title: How does an NVL72 rack work? NVLink Switch explained
slug: nvlink-switch-and-nvl72
topic: Interconnects & networking
level: Senior
description: NVLink Switch and GB200 NVL72 explained - 72 Blackwell GPUs and 36 Grace CPUs in one NVLink domain, 18 NVLink switch chips in 9 switch trays, the copper cable spine, 130 TB/s of all-to-all bandwidth, why a larger scale-up domain helps large models and mixture-of-experts, power and cooling, and failure handling.
answer: An NVL72 rack connects 72 Blackwell GPUs so that every GPU can talk to every other at full NVLink speed (1.8 TB/s per GPU). The GPUs sit on 18 compute trays (each with two GB200 superchips), and 9 switch trays holding 18 NVLink Switch chips connect them through a copper cable spine at the back of the rack. Together they provide about 130 TB/s of bandwidth, so the rack behaves like one giant GPU for model parallelism. It draws around 120 kW or more and requires liquid cooling.
field_note:
---

## Layout

| Part | Count |
|---|---|
| Compute trays | 18, each with 2 GB200 superchips (2 Grace CPUs + 4 Blackwell GPUs) |
| GPUs / CPUs | 72 Blackwell GPUs, 36 Grace CPUs |
| NVLink switch trays | 9, each with 2 NVLink Switch chips |
| Spine | Thousands of copper cables connecting trays to switches |
| Scale-out NICs | ConnectX SuperNICs (InfiniBand or Ethernet) to other racks |

## Why one large NVLink domain helps

- **Tensor parallelism** splits each layer across GPUs and needs very high bandwidth; it stays inside the NVLink domain.
- **Mixture-of-experts** models send tokens all-to-all between experts on different GPUs.
- **Inference** of very large models can spread weights and KV cache across 72 GPUs with low latency.
- Traffic that leaves the rack goes over InfiniBand or Ethernet at a fraction of NVLink bandwidth (~800 Gb/s per GPU).

## Copper, not optics

Inside one rack the distances are short, so copper cables avoid the power and cost of optical transceivers. Future larger domains will need optics.

## Operations

- ~120-140 kW per rack, direct-to-chip liquid cooling.
- A failing GPU or tray reduces the domain; schedulers and frameworks must handle partial racks and restart jobs.
- Rack-level validation is complex; early deployments had cabling and thermal issues to work through.

## Common mistakes

- Assuming all 72 GPUs share one memory automatically; software still partitions work, but any GPU can access any other's memory over NVLink.
- Confusing NVLink bandwidth (per GPU, scale-up) with network bandwidth (scale-out).

## Follow-up questions

- [What is NVIDIA NVLink?](/interview/nvidia-nvlink/)
- [What are NVLink Fusion and UALink?](/interview/nvlink-fusion-and-ualink/)
- [How are AI cluster networks laid out?](/interview/ai-cluster-network-topology/)
