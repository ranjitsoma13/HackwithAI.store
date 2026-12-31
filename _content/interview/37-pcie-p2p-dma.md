---
title: How does PCIe peer-to-peer DMA work, and what are ACS and ATS?
slug: pcie-p2p-dma
topic: PCIe & DMA
level: Senior
description: PCIe peer-to-peer (P2P) DMA explained - one device writing straight into another's BAR, switch vs root complex routing, how ACS redirect breaks or slows P2P, ATS and the device TLB, and the Linux p2pdma framework.
answer: In peer-to-peer DMA, one device reads or writes another device's BAR directly, so data moves GPU-to-NIC or NIC-to-NVMe without a copy through system memory. Under a shared switch, the switch routes the TLPs by address straight between the ports. Through the root complex, support varies. ACS can force the traffic up to the root complex for IOMMU checks, which slows or breaks P2P; ATS lets the device translate addresses ahead of time so the switch can route directly again.
field_note:
---

## The idea

```
Normal:  NIC ──MWr──> host RAM ──(CPU or DMA)──> GPU      two trips over PCIe
P2P:     NIC ──MWr──> GPU BAR                             one trip, no RAM bandwidth
```

Typical users: GPUDirect RDMA (NIC to GPU memory), NVMe-oF targets staging data in an NVMe drive's Controller Memory Buffer, and FPGA pipelines.

## Where the traffic goes

| Path | Works? |
|---|---|
| Both devices below the same switch, no ACS redirect | Yes; switch routes directly, best performance |
| Different root ports of the same root complex | Platform dependent; many root complexes don't forward it, or do so slowly |
| Across CPU sockets | Usually poor or unsupported |

The Linux helper `pci_p2pdma_distance()` checks the topology and refuses combinations it does not know to be safe.

## ACS: why P2P sometimes disappears

**Access Control Services** on switch downstream ports and root ports can force peer traffic upstream:

- **P2P Request Redirect**: send peer requests up to the root complex instead of across the switch.
- **Source Validation**, **Upstream Forwarding** and others stop devices from spoofing IDs or bypassing the IOMMU.

With redirect on, every P2P TLP goes through the root complex and IOMMU. That is what you want for VM isolation, but it costs bandwidth and may not work at all if the root complex can't route peer traffic.

## ATS: getting direct routing back with an IOMMU on

- With **Address Translation Services**, the device asks the IOMMU to translate an address ahead of time and caches the result in its own **Address Translation Cache (ATC)**.
- It then sends TLPs marked as **already translated**. ACS can be set to let translated requests go straight across the switch while untranslated ones still go up to the IOMMU.
- **PRI** (Page Request Interface) lets a device ask for pages to be faulted in, used with Shared Virtual Addressing.

## Linux p2pdma

```c
/* provider: expose part of a BAR as p2p memory */
pci_p2pdma_add_resource(pdev, bar, size, offset);
pci_p2pmem_publish(pdev, true);

/* client: allocate and map */
buf = pci_alloc_p2pmem(provider, len);
bus_addr = pci_p2pmem_virt_to_bus(provider, buf);
```

## Common mistakes

- Assuming that because both cards are in the same machine, P2P works. Check the topology (`lspci -tv`).
- Disabling ACS to get P2P working on a host that also runs VMs, removing isolation.
- Ignoring MPS: peers with different Max Payload Size settings reject each other's packets as malformed.
- Expecting CPU-cached memory semantics. A BAR is MMIO; ordering and write-combining rules apply.

## Follow-up questions

- [What are the roles of root complex, switch and endpoint?](/interview/pcie-root-complex-endpoint-switch/)
- [What is SR-IOV, and why does ACS matter for VFs?](/interview/pcie-sr-iov/)
- [How does CXL differ from PCIe for device memory?](/interview/cxl-vs-pcie/)
