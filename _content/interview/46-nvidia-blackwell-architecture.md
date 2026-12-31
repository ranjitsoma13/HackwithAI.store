---
title: What is new in NVIDIA's Blackwell architecture (B200, GB200, RTX 50)?
slug: nvidia-blackwell-architecture
topic: GPUs & NVIDIA
level: Mid
description: NVIDIA Blackwell explained - the two-die B200 GPU, 208 billion transistors, FP4 and the second-generation Transformer Engine, 192 GB HBM3E, NVLink 5, the GB200 superchip and NVL72 rack, Blackwell Ultra (B300), and how consumer RTX 50 cards use the same architecture.
answer: Blackwell is NVIDIA's 2024-2025 GPU architecture. The data center B200 joins two reticle-sized dies with a 10 TB/s link so software sees one GPU of 208 billion transistors. It adds FP4 and FP6 support in a second-generation Transformer Engine, carries 192 GB of HBM3E at 8 TB/s, and uses NVLink 5 at 1.8 TB/s per GPU. GB200 pairs two B200s with a Grace CPU, and the GB200 NVL72 rack links 72 GPUs into one NVLink domain. The RTX 50 series brings the architecture to gaming with GDDR7 and DLSS 4.
field_note:
---

## The B200 GPU

| Feature | B200 (Blackwell) | H100 (Hopper) for comparison |
|---|---|---|
| Dies | 2, joined by a 10 TB/s die-to-die link | 1 |
| Transistors | 208 billion | 80 billion |
| Process | TSMC 4NP | TSMC 4N |
| Memory | 192 GB HBM3E, 8 TB/s | 80 GB HBM3, 3.35 TB/s |
| Lowest precision | FP4 | FP8 |
| NVLink | Gen 5, 1.8 TB/s | Gen 4, 900 GB/s |
| Power | Up to ~1,000-1,200 W | Up to 700 W |

The reticle limit caps how big one die can be. Blackwell gets around it by stitching two maximum-size dies together so tightly that they behave as one GPU with one memory space.

## What the new features are for

- **FP4 and the second-generation Transformer Engine**: picks precision per layer and scales values in small blocks (micro-scaling, NVFP4), roughly doubling inference throughput over FP8 with little accuracy loss.
- **NVLink 5 and NVLink Switch**: lets up to 72 GPUs share memory at full speed, so a large model can be split across them.
- **Decompression engine**: speeds up database and analytics work.
- **RAS engine and confidential computing**: health monitoring for huge clusters, and encrypted GPU memory for sensitive models.

## GB200 and NVL72

- **GB200 superchip**: one Grace CPU (72 Arm cores) plus two B200 GPUs, linked by NVLink-C2C at 900 GB/s.
- **GB200 NVL72**: 36 Grace CPUs and 72 Blackwell GPUs in one liquid-cooled rack, connected by NVLink switches into a single 130 TB/s domain. It draws around 120 kW, far beyond what air cooling can handle.

## Blackwell Ultra (B300, GB300)

The 2025 refresh keeps the architecture but raises HBM3E to 288 GB per GPU (12-high stacks) and FP4 throughput by about 1.5x, and adds PCIe 6.0 support. Memory bandwidth stays around 8 TB/s.

## Consumer Blackwell: RTX 50

The GeForce RTX 50 series (RTX 5090, 5080 and down) uses the same SM design with fifth-generation Tensor Cores and fourth-generation RT cores, plus GDDR7 memory. Its headline gaming feature is **DLSS 4 Multi Frame Generation**, which generates up to three frames for each rendered one.

## Common mistakes

- Treating FP4 throughput as directly comparable to Hopper's FP8 numbers. Compare at the same precision.
- Thinking the two dies show up as two GPUs. Software sees one.
- Forgetting facility needs: NVL72 racks require liquid cooling and very high rack power.

## Follow-up questions

- [What comes after Blackwell: the Vera Rubin platform](/interview/nvidia-vera-rubin/)
- [What is NVLink and why does it matter?](/interview/nvidia-nvlink/)
- [H100 vs H200: what changed?](/interview/nvidia-h100-vs-h200/)
