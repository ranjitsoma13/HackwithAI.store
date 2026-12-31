---
title: What is an SSD's flash translation layer (FTL), and how does wear levelling work?
slug: ssd-ftl-wear-leveling
topic: Computer hardware
level: Senior
description: The SSD flash translation layer explained - logical-to-physical mapping, why NAND can't overwrite in place (pages vs erase blocks), garbage collection, write amplification, over-provisioning, wear levelling, TRIM, the mapping table in DRAM or HMB, power-loss protection, and how this affects performance.
answer: NAND flash can only write to empty pages and can only erase whole blocks of hundreds of pages at once. The flash translation layer (FTL) in the SSD controller hides this from the host: it keeps a table mapping each logical block address to a physical page, writes new data to fresh pages, marks old copies invalid, and later runs garbage collection to move valid data out of mostly-invalid blocks and erase them. Wear levelling spreads writes evenly so no block wears out early. The extra internal writes cause write amplification, which affects speed and lifetime.
field_note:
---

## Why an FTL is needed

| NAND rule | Consequence |
|---|---|
| Write unit is a page (~16 KB) | Small writes may waste space |
| Erase unit is a block (many MB) | Can't overwrite one page in place |
| Each block survives limited P/E cycles | Writes must be spread out |

## What the FTL does

- **Mapping**: logical address → physical page, stored in DRAM on the SSD (about 1 GB of DRAM per 1 TB of flash) or in host memory (HMB) on DRAM-less drives.
- **Out-of-place writes**: new data goes to a fresh page; the old page becomes invalid.
- **Garbage collection**: pick blocks with many invalid pages, copy the valid pages elsewhere, erase the block.
- **Wear levelling**: move cold (rarely changed) data off low-wear blocks so all blocks age evenly.
- **Bad block management** and **ECC**.

## Write amplification

`WAF = bytes written to flash / bytes written by host`

Random small writes to a nearly full drive push WAF up, slowing writes and wearing the drive faster.

Reduce it with:

- **Over-provisioning**: spare flash hidden from the host (enterprise drives reserve more).
- **TRIM / Deallocate**: the OS tells the drive which blocks are free, so GC doesn't copy dead data.
- **Sequential or large writes**.
- **ZNS or FDP**: let the host place data so the drive does less garbage collection.

## Power-loss protection

Enterprise SSDs have capacitors to flush in-flight data and mapping updates on power loss; consumer drives may lose recently written data.

## Common mistakes

- Benchmarking a fresh, empty drive and expecting the same steady-state performance.
- Filling consumer SSDs to 100%, which leaves GC little room.

## Follow-up questions

- [SLC vs MLC vs TLC vs QLC](/interview/ssd-nand-tlc-qlc/)
- [What are NVMe ZNS and FDP?](/interview/nvme-zns-and-fdp/)
- [How does NVMe work under the hood?](/interview/nvme-protocol/)
