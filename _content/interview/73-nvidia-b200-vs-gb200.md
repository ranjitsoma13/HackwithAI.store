---
title: NVIDIA B200 vs GB200 - what is the difference?
slug: nvidia-b200-vs-gb200
topic: GPUs & NVIDIA
level: Mid
description: NVIDIA B200 vs GB200 explained - the B200 GPU in 8-GPU HGX servers with x86 CPUs vs the GB200 Grace Blackwell superchip, NVLink-C2C, the GB200 NVL72 rack-scale system, power and cooling, when each makes sense, and the GB300 / B300 refresh.
answer: B200 is the Blackwell GPU itself. In an HGX B200 server, eight B200s connect through NVSwitch and sit alongside ordinary x86 CPUs, usually air or liquid cooled at about 1,000 W per GPU. GB200 is a superchip that pairs one Grace Arm CPU with two B200 GPUs over NVLink-C2C. Its main form is the GB200 NVL72 rack, where 72 GPUs share one NVLink domain - far better for serving and training the largest models, but it needs liquid cooling and about 120 kW per rack.
field_note:
---

## Side by side

| | HGX B200 (8x B200) | GB200 NVL72 |
|---|---|---|
| Building block | 8-GPU baseboard in an x86 server | Superchip: 1 Grace CPU + 2 B200 GPUs |
| CPU | Intel Xeon or AMD EPYC (separate) | NVIDIA Grace, 72 Arm cores, linked by NVLink-C2C (900 GB/s) |
| NVLink domain | 8 GPUs | **72 GPUs** across the rack |
| GPU power | ~1,000 W | ~1,200 W |
| Cooling | Air or liquid | Liquid required |
| Unit you buy | A server | A whole rack (~120 kW) |
| Fits existing data centers? | Mostly | Needs new power and cooling |

## Why NVL72 matters

- **One big memory pool**: about 13.5 TB of HBM3E reachable at NVLink speed, so trillion-parameter models (especially mixture-of-experts) can be split across GPUs without slow network hops.
- **Inference at scale**: expert and tensor parallelism need all-to-all traffic, which a 72-GPU NVLink domain handles far better than eight-GPU islands linked by InfiniBand.
- NVIDIA quotes large gains over H100 for real-time inference of very large models; most of that comes from the NVLink domain plus FP4.

## Why HGX B200 is still popular

- Slots into standard racks and existing x86 software and operations.
- Easier to buy in small quantities and to cool.
- Plenty for models that fit in 8 GPUs (1.4 TB of HBM).

## The Grace CPU's role

Grace's LPDDR5X memory (up to 480 GB per CPU) is coherently reachable by the GPUs over NVLink-C2C. Workloads can spill data like KV caches or embeddings to CPU memory far faster than over PCIe.

## The refresh: B300 and GB300

Blackwell Ultra keeps the same system designs (HGX B300, GB300 NVL72) with 288 GB of HBM3E per GPU and about 1.5x FP4 throughput. Next comes Vera Rubin.

## Common mistakes

- Treating "GB200" as a faster GPU. The GPUs are the same B200 silicon; the difference is the CPU pairing and the rack-scale NVLink domain.
- Ordering NVL72 racks without the facility power and liquid cooling to run them.
- Assuming x86 software runs unchanged on Grace; most Linux AI stacks do, but check any x86-only binaries.

## Follow-up questions

- [What is new in Blackwell?](/interview/nvidia-blackwell-architecture/)
- [What is NVLink?](/interview/nvidia-nvlink/)
- [What comes next: Vera Rubin](/interview/nvidia-vera-rubin/)
