---
title: SLC vs MLC vs TLC vs QLC - how does SSD NAND flash work?
slug: ssd-nand-tlc-qlc
topic: Computer hardware
level: Mid
description: SSD NAND flash explained - floating gate and charge trap cells, storing 1 to 4 bits per cell (SLC, MLC, TLC, QLC, PLC), 3D NAND layer counts, why more bits mean lower endurance and slower writes, SLC caching, program/erase cycles, and how to choose drives for consumer, data center and AI storage.
answer: An SSD stores data as electric charge in NAND flash cells. Each cell holds a level of charge that represents bits: one bit with two levels (SLC), two bits with four levels (MLC), three bits with eight levels (TLC) or four bits with sixteen levels (QLC). Packing more bits per cell lowers cost per gigabyte but makes levels harder to tell apart, so writes are slower and the cell wears out after fewer program/erase cycles. Modern 3D NAND stacks hundreds of layers vertically, and most drives use TLC or QLC with an SLC cache for fast bursts.
field_note:
---

## Bits per cell

| Type | Bits/cell | Voltage levels | Typical endurance (P/E cycles) | Use |
|---|---|---|---|---|
| SLC | 1 | 2 | ~50,000-100,000 | Caches, industrial |
| MLC | 2 | 4 | ~3,000-10,000 | Older enterprise |
| TLC | 3 | 8 | ~1,000-3,000 | Most consumer and data center SSDs |
| QLC | 4 | 16 | ~300-1,000 | High-capacity, read-heavy storage |
| PLC | 5 | 32 | Lower still | In development |

## 3D NAND

Instead of shrinking cells sideways, manufacturers stack them vertically: 200 to 300+ layers in current products, built as tall channels etched through alternating layers. Most now use charge-trap cells rather than floating gates.

## Why writes are slower and wear out

- Programming a cell to one of 16 precise levels takes several careful steps.
- Each program/erase cycle damages the oxide slightly; over time charge leaks faster and errors rise.
- Controllers use strong ECC (LDPC) and read-retry to keep data correct.

## SLC caching

Part of a TLC or QLC drive runs in SLC mode as a write buffer. Bursts are fast until the cache fills; then writes drop to native TLC/QLC speed.

## Choosing drives

- **Endurance** rating: DWPD (drive writes per day) or TBW (terabytes written).
- **AI and analytics**: high-capacity QLC (60-120+ TB drives) suits read-heavy datasets; TLC suits checkpoint-heavy write workloads.
- **Consumer**: TLC with DRAM or HMB cache for consistent performance.

## Common mistakes

- Judging an SSD only by burst speed; sustained writes after the cache fills can be far lower.
- Using QLC drives for write-heavy logging or databases.

## Follow-up questions

- [What is an SSD's FTL, and how does wear levelling work?](/interview/ssd-ftl-wear-leveling/)
- [NVMe vs SATA SSD](/interview/nvme-vs-sata-ssd/)
- [How does NVMe work under the hood?](/interview/nvme-protocol/)
