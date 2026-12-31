---
title: What is GDDR7, and what changed from GDDR6X?
slug: gddr7-memory
topic: GPUs & NVIDIA
level: Mid
description: GDDR7 explained - the JEDEC graphics memory standard used on RTX 50 GPUs, PAM3 signalling vs GDDR6X PAM4 and GDDR6 NRZ, per-pin speeds from 28 to 32+ Gb/s, 2 GB and 3 GB chips, bandwidth on 128- to 512-bit buses, power improvements, and where it is used beyond gaming.
answer: GDDR7 is the graphics memory standard published by JEDEC in 2024 and used on NVIDIA's GeForce RTX 50 series. It sends three voltage levels per symbol (PAM3), carrying 1.5 bits per symbol, which lets each pin run at around 28-32 Gb/s at launch with a roadmap to higher speeds. That is a big jump over GDDR6 (NRZ, up to ~20 Gb/s) and Micron's GDDR6X (PAM4, ~21-24 Gb/s). An RTX 5090's 512-bit bus with GDDR7 reaches about 1.8 TB/s. GDDR7 also adds 3 GB chips, enabling odd capacities such as 24 GB on a 256-bit bus.
field_note:
---

## Generations

| | GDDR6 | GDDR6X | GDDR7 |
|---|---|---|---|
| Signalling | NRZ (2 levels) | PAM4 (4 levels) | PAM3 (3 levels) |
| Per-pin speed | 14-20 Gb/s | 19-24 Gb/s | 28-32+ Gb/s |
| Standard | JEDEC | Micron proprietary | JEDEC |
| Chip density | Up to 2 GB | Up to 2 GB | 2 GB, 3 GB |

## Why PAM3

PAM4 packs 2 bits per symbol but has small eyes and needs more power and complex receivers. PAM3 is a compromise: 1.5 bits per symbol with larger margins than PAM4, so higher speeds are reachable at reasonable power and cost.

## Bandwidth examples

`bandwidth = bus width (bits) x per-pin rate / 8`

| Card class | Bus | Rate | Bandwidth |
|---|---|---|---|
| RTX 5090 | 512-bit | 28 Gb/s | ~1.79 TB/s |
| RTX 5080 | 256-bit | 30 Gb/s | ~960 GB/s |
| Mid-range | 128-bit | 28 Gb/s | ~448 GB/s |

## Beyond gaming

- Workstation GPUs with large GDDR7 capacities (e.g. 96 GB on RTX PRO 6000 Blackwell).
- Some AI inference accelerators choose GDDR7 over HBM for lower cost per gigabyte.

## Common mistakes

- Comparing per-pin speeds without multiplying by bus width.
- Assuming a newer memory type always means more bandwidth; a narrow bus can cancel it out.

## Follow-up questions

- [HBM vs GDDR7](/interview/hbm-vs-gddr7/)
- [GeForce RTX 5090 vs RTX 5080](/interview/nvidia-rtx-5090-vs-5080/)
- [What is DDR5?](/interview/ddr5-vs-ddr4/)
