---
title: What is SR-IOV, and how do physical and virtual functions work?
slug: pcie-sr-iov
topic: PCIe & DMA
level: Senior
description: PCIe SR-IOV explained - physical functions vs virtual functions, the SR-IOV capability (TotalVFs, NumVFs, offset, stride, VF BARs), ARI, enabling VFs in Linux, VFIO passthrough, IOMMU isolation and ACS.
answer: SR-IOV lets one PCIe device present many lightweight virtual functions (VFs) next to its physical function (PF). Each VF has its own Requester ID, BARs and MSI-X vectors, so it can be assigned straight to a VM or container and do DMA without the hypervisor in the data path. The PF driver creates the VFs and manages shared resources; the IOMMU keeps each VF's DMA inside its own VM.
field_note:
---

## PF vs VF

| | Physical Function (PF) | Virtual Function (VF) |
|---|---|---|
| Config space | Full | Minimal; many fields read from the PF |
| Discovery | Normal enumeration | Appears when NumVFs is set |
| BARs | Its own | Carved from the PF's **VF BAR** windows |
| Driver | Host PF driver (manages the device) | VF driver, often in the guest |
| Can configure the device? | Yes | Only its own queues; asks the PF for the rest |

## The SR-IOV capability

An extended capability in the PF's config space:

- **TotalVFs**: how many VFs the hardware supports.
- **NumVFs**: how many are enabled now.
- **First VF Offset** and **VF Stride**: where the VFs' Routing IDs start and how far apart they are.
- **VF BAR0-5**: one window per BAR, split evenly among all VFs.
- **VF Enable**: turns them on.

With **ARI** (Alternative Routing-ID Interpretation), the 5-bit device and 3-bit function fields merge into one 8-bit function number, so one device can have up to 256 functions instead of 8. VFs can also spill onto extra bus numbers.

## Linux

```bash
cat /sys/bus/pci/devices/0000:3b:00.0/sriov_totalvfs
echo 8 > /sys/bus/pci/devices/0000:3b:00.0/sriov_numvfs     # creates 8 VFs
lspci | grep -i "virtual function"
```

The PF driver implements `.sriov_configure` and calls `pci_enable_sriov(pdev, n)`. To give a VF to a VM, bind it to `vfio-pci` and pass it through.

## How isolation works

- Each VF issues DMA with **its own Requester ID**, so the IOMMU can give each one a separate page table.
- **ACS** on switches and root ports stops VFs (or other devices) from sending peer-to-peer traffic around the IOMMU. Without it, devices end up in the same IOMMU group and cannot be assigned separately.
- **FLR** on a VF resets just that VF when the VM restarts.

## SR-IOV vs alternatives

| | Passthrough whole device | SR-IOV VF | Emulated / virtio |
|---|---|---|---|
| Performance | Native | Near native | Lower; hypervisor in the path |
| Sharing | One VM | Many VMs | Many VMs |
| Live migration | Hard | Hard (needs vendor support) | Easy |

## Common mistakes

- Expecting VFs to have full config space. Many fields, including Vendor ID (which reads 0xFFFF on a VF), come from the PF.
- Forgetting the PF driver must stay loaded: removing it destroys the VFs.
- Blaming the device when VFs share an IOMMU group. That is usually missing ACS on the platform.

## Follow-up questions

- [What is in PCIe configuration space?](/interview/pcie-config-space/)
- [What reset types does PCIe have, including FLR?](/interview/pcie-reset-types/)
- [How does peer-to-peer DMA interact with ACS and the IOMMU?](/interview/pcie-p2p-dma/)
