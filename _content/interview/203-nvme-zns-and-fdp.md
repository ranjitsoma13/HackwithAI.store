---
title: What are NVMe Zoned Namespaces (ZNS) and Flexible Data Placement (FDP)?
slug: nvme-zns-and-fdp
topic: Interconnects & networking
level: Senior
description: NVMe ZNS and FDP explained - how SSD garbage collection causes write amplification, zones that must be written sequentially and reset as a whole, host-managed data placement, FDP's lighter approach with reclaim unit handles, benefits for endurance and over-provisioning, software support (file systems, RocksDB, cachelib), and trade-offs.
answer: SSDs mix data with different lifetimes inside the same flash blocks, so garbage collection must copy still-valid data around, causing write amplification. Zoned Namespaces (ZNS) expose the drive as zones that must be written sequentially and reset in one go, letting the host place data so whole zones become invalid together and the drive needs almost no garbage collection. Flexible Data Placement (FDP) is a lighter alternative: the host tags writes with placement hints so the drive can group data with similar lifetimes, without the strict sequential rules. Both improve endurance and allow less over-provisioning.
field_note:
---

## The problem

Hot and cold data written together land in the same erase blocks. When hot data is overwritten, blocks hold a mix of valid and invalid pages, and the drive copies valid pages before erasing - write amplification factors of 2-5x are common under random workloads.

## ZNS

| Rule | Meaning |
|---|---|
| Sequential writes per zone | Each zone has a write pointer |
| Zone reset | Erase/reset the whole zone at once |
| Limited open zones | Hardware limit on how many zones are active |

Benefits: write amplification near 1, very little over-provisioning, predictable latency. Costs: host software must be zone-aware (log-structured designs fit naturally).

Software: Linux zoned block devices, F2FS and btrfs zoned mode, RocksDB/ZenFS, SPDK.

## FDP

- Host passes a **placement handle** with each write; the drive groups data per handle into separate reclaim units.
- Normal random-write semantics remain, so applications change little.
- Gains most of the write-amplification benefit for workloads where lifetimes can be grouped (e.g. caches, logs vs data).
- Adopted by hyperscalers for caching systems (for example Meta's CacheLib work).

## Comparison

| | Conventional SSD | FDP | ZNS |
|---|---|---|---|
| Host changes | None | Small (hints) | Large (zone-aware) |
| Write amplification | Higher | Lower | Lowest |
| Over-provisioning needed | More | Less | Least |

## Common mistakes

- Expecting gains without separating data by lifetime.
- Ignoring open-zone limits in ZNS designs.

## Follow-up questions

- [What is an SSD's FTL?](/interview/ssd-ftl-wear-leveling/)
- [How does NVMe work under the hood?](/interview/nvme-protocol/)
- [What is NVMe over Fabrics?](/interview/nvme-over-fabrics/)
