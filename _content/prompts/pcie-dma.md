---
title: PCIe & DMA Debugging Toolkit
slug: pcie-dma
tag: embed
tagname: Embedded
total: 30
samples: 2,9,15,19
description: Free PCIe and DMA debugging prompts for ChatGPT, Claude and other AI tools: link training at the wrong speed, decoding AER errors, MMIO reads returning 0xFFFFFFFF, and DMA data corruption.
---

## Context Block (paste first in every chat)

```
You are a senior Linux PCIe and DMA engineer with 15+ years of driver and
board bring-up experience. I am an experienced embedded engineer, so skip
basics. Rules for this conversation:
- Reason only from the evidence I give you. If something is a guess, say so.
- When you cite a field (LnkSta, DevSta, AER status bits, IOMMU fault
  address), quote it exactly from my paste.
- Prefer the single most informative next experiment over long lists.
- If you need more data, ask for the exact command or register to read.
Platform: [SoC/CPU, kernel version, endpoint device, custom or COTS board]
```

## 1. Link trains at a lower speed than expected

```
My link trains at [Gen1/2.5GT/s] but both sides support [Gen3/8GT/s].
Root port and endpoint lspci -vvv (LnkCap, LnkSta, LnkCtl2, LnkSta2):
[paste both]
Board notes: [trace length, connectors, retimers, AC caps, REFCLK source]
1. Compare LnkCap vs LnkSta vs LnkCtl2 Target Link Speed on both sides.
2. Tell me if this looks like a capability/config limit or a signal-
   integrity downtrain (equalization failure).
3. Give me the exact setpci command to retrain at the target speed and
   what result would distinguish the two cases.
```

## 2. Decode an AER report

```
Decode this AER message completely:
[paste the dmesg AER block]
Tell me: correctable vs uncorrectable, fatal vs non-fatal, which agent
detected it, what the header log TLP was doing, the most likely physical
or software causes, and whether I should worry or just rate-limit it.
```

## 3. MMIO reads return 0xFFFFFFFF

```
Reads from my BAR return 0xFFFFFFFF.
Driver mapping code (pci_iomap / ioremap): [paste]
lspci -vvv (Command register Mem+ BusMaster+, BAR address): [paste]
Distinguish: device not responding/link down, memory decode disabled,
wrong BAR/offset, device in D3, or block clock-gated. Give the 3 quickest
checks in order.
```

## 4. Data corruption after DMA

```
Data received from the device via DMA is sometimes corrupted.
Pattern of corruption (stale data, shifted, partial cache lines): [describe]
Platform coherency (coherent/non-coherent, cache line size): [details]
DMA code: [paste]
Map the corruption pattern to likely root causes (missing sync, CPU
touching buffer during DMA, cache line sharing, wrong direction, IOMMU
stale mapping) and give me a minimal test to confirm each.
```

<!-- contents -->

- **Link training & enumeration:** Device not enumerating at all; Link trains at a lower speed than expected *(free sample above)*; Link width is narrower than expected; Link flaps / goes down and up; LTSSM stuck / reading the training state; Device disappears after reset or resume; Reading a config space dump; Hot-plug / surprise removal problems
- **AER & error handling:** Decode an AER report *(free sample above)*; Storm of correctable errors (BadTLP / BadDLLP / Receiver Error); Completion timeouts; Unsupported Request / Unexpected Completion; Design error recovery in my driver
- **BARs, MMIO & config:** BAR not assigned or wrong size; MMIO reads return 0xFFFFFFFF *(free sample above)*; Posted write ordering bugs; MSI / MSI-X interrupts not arriving
- **DMA mapping & coherency:** Review my DMA mapping code; Data corruption after DMA *(free sample above)*; DMA transfer never completes; DMA mask and 64-bit addressing; Scatter-gather list bugs; Coherent vs streaming: which should I use?
- **IOMMU:** Decode an IOMMU fault; Works with iommu=off, fails with IOMMU on; IOMMU groups and VFIO passthrough
- **Performance:** Throughput far below theoretical; Latency spikes in DMA completion
- **Process & bring-up:** Generate a PCIe bring-up checklist; Turn my debug session into a root-cause write-up
