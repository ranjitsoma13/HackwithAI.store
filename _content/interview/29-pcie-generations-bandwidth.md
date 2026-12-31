---
title: What is the bandwidth of each PCIe generation, and what does GT/s mean?
slug: pcie-generations-bandwidth
topic: PCIe & DMA
level: Junior
description: PCIe Gen1 to Gen7 compared - GT/s vs GB/s, 8b/10b vs 128b/130b vs PAM4 and FLIT encoding, per-lane and x16 bandwidth, and why real throughput is lower than the headline number.
answer: GT/s is the raw transfer rate per lane: how many bits per second go down the wire, including encoding overhead. Gen1 and Gen2 use 8b/10b (20% overhead), Gen3 to Gen5 use 128b/130b (about 1.5%), and Gen6 and Gen7 use PAM4 signalling with 256-byte FLITs and FEC. Usable bandwidth roughly doubles every generation, from 250 MB/s per lane per direction at Gen1 to about 3.9 GB/s at Gen5 and about 7.5 GB/s at Gen6.
field_note:
---

## The table to know

| Gen | Rate per lane | Encoding | Per lane, per direction | x16, per direction |
|---|---|---|---|---|
| 1.0 | 2.5 GT/s | 8b/10b | 250 MB/s | 4 GB/s |
| 2.0 | 5 GT/s | 8b/10b | 500 MB/s | 8 GB/s |
| 3.0 | 8 GT/s | 128b/130b | ~985 MB/s | ~15.8 GB/s |
| 4.0 | 16 GT/s | 128b/130b | ~1.97 GB/s | ~31.5 GB/s |
| 5.0 | 32 GT/s | 128b/130b | ~3.94 GB/s | ~63 GB/s |
| 6.0 | 64 GT/s | PAM4, 1b/1b, FLIT + FEC | ~7.5 GB/s | ~121 GB/s |
| 7.0 | 128 GT/s | PAM4, FLIT + FEC | ~15 GB/s | ~242 GB/s |

PCIe is **full duplex**: each direction has its own pair, so marketing numbers that say "x16 Gen5 = 128 GB/s" add both directions together.

## GT/s vs GB/s

- **GT/s** (gigatransfers per second) counts symbols on the wire per lane, including encoding bits.
- With NRZ signalling (Gen1 to Gen5), one transfer is one bit. **8 GT/s x 128/130 / 8 = 985 MB/s.**
- Gen3 moved from 8b/10b to 128b/130b instead of going to 10 GT/s. Overhead fell from 20% to about 1.5%, so 8 GT/s nearly doubled Gen2's usable bandwidth.
- Gen6 uses **PAM4**: four voltage levels, 2 bits per symbol at 32 GBaud. That needs forward error correction, so data travels in fixed 256-byte **FLITs**.

## Why you never see the headline number

- **TLP overhead**: every packet carries a 12 or 16-byte header, a sequence number, an LCRC and framing. A 256-byte payload is about 90% efficient; a 64-byte payload is closer to 70%.
- **DLLPs**: ACKs and flow-control updates share the link.
- **Reads cost twice**: a read request goes one way and the completions come back the other, and the number of outstanding reads (tags) limits throughput on long-latency paths.
- **Max Payload Size and Max Read Request Size** set how big the packets can get.
- The link may have trained at a **lower speed or width** than the slot allows.

Rule of thumb: plan for about 80% of the per-direction number for large DMA transfers.

## Compatibility

Any generation works with any other. Both ends advertise their speeds and widths during link training and settle on the highest common one. A Gen5 SSD in a Gen3 slot works at Gen3 speed.

## Common mistakes

- Comparing GT/s across Gen2 and Gen3 without accounting for the encoding change.
- Quoting bidirectional bandwidth as if one direction could use all of it.
- Forgetting the link width. A "Gen4" device in an x4 slot gets a quarter of an x16 link.

## Follow-up questions

- [A link trains at Gen1 x1 instead of Gen3 x4. How do you debug it?](/interview/pcie-link-downtraining/)
- [How do Max Payload Size and Max Read Request Size affect throughput?](/interview/pcie-max-payload-read-request-size/)
- [What changed in PCIe 6.0 with PAM4 and FLIT mode?](/interview/pcie-gen6-flit-pam4/)
