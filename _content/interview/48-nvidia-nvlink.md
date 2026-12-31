---
title: What is NVIDIA NVLink, and how does it compare with PCIe?
slug: nvidia-nvlink
topic: Interconnects & networking
level: Mid
description: NVIDIA NVLink explained - GPU-to-GPU bandwidth by generation (NVLink 1 to 6), NVSwitch and NVLink domains, NVLink-C2C between CPU and GPU, NVLink Fusion, how it compares with PCIe and InfiniBand, and alternatives such as UALink.
answer: NVLink is NVIDIA's high-speed link between GPUs, and between GPUs and its CPUs. It gives far more bandwidth than PCIe - 1.8 TB/s per GPU on Blackwell versus about 128 GB/s for a PCIe 5.0 x16 slot - and lets GPUs read each other's memory directly. NVSwitch chips connect many GPUs into one NVLink domain, up to 72 in an NVL72 rack, so they act like one large GPU for scale-up. Traffic between racks still goes over InfiniBand or Ethernet.
field_note:
---

## Bandwidth by generation (per GPU, both directions)

| Generation | GPU | Bandwidth |
|---|---|---|
| NVLink 1 | P100 (2016) | 160 GB/s |
| NVLink 2 | V100 | 300 GB/s |
| NVLink 3 | A100 | 600 GB/s |
| NVLink 4 | H100, H200 | 900 GB/s |
| NVLink 5 | B200, B300 | 1.8 TB/s |
| NVLink 6 | Rubin | 3.6 TB/s |

For comparison, PCIe 5.0 x16 is about 128 GB/s in both directions combined, and PCIe 6.0 x16 about 256 GB/s.

## Scale-up vs scale-out

| | Scale-up (inside the domain) | Scale-out (between domains) |
|---|---|---|
| Link | NVLink + NVSwitch | InfiniBand or Ethernet (RoCE) |
| Size | 8 GPUs (HGX) to 72 GPUs (NVL72) | Thousands to hundreds of thousands of GPUs |
| Bandwidth per GPU | ~1.8-3.6 TB/s | ~400-800 Gb/s per NIC |
| Semantics | Direct load/store into other GPUs' memory | Messages and RDMA |

Model parallelism (tensor and expert parallelism) needs the fast scale-up domain; data parallelism tolerates the slower scale-out network.

## NVSwitch and the NVLink domain

- In an 8-GPU HGX server, NVSwitch chips on the board give every GPU full bandwidth to every other GPU.
- In GB200 and GB300 NVL72, dedicated NVLink switch trays connect 72 GPUs across the rack over a copper spine.
- NVSwitch can also run collective operations (SHARP) inside the switch, cutting the data each GPU has to send.

## NVLink-C2C and NVLink Fusion

- **NVLink-C2C** links a Grace or Vera CPU to its GPUs at 900 GB/s or more, with cache coherence, so the GPU can use CPU memory almost like its own.
- **NVLink Fusion** (announced 2025) licenses NVLink so other companies' CPUs and accelerators can join an NVLink domain.

## Alternatives

- **UALink**: an open scale-up standard backed by AMD, Intel, Google and others.
- **AMD Infinity Fabric**: links Instinct GPUs.
- **PCIe and CXL**: universal, but much slower for GPU-to-GPU traffic.

## Common mistakes

- Treating NVLink as a networking replacement. It connects one rack-scale domain; you still need a network between domains.
- Mixing one-way and two-way numbers. NVIDIA quotes bidirectional bandwidth.
- Assuming any GPU supports NVLink. Recent GeForce cards don't.

## Follow-up questions

- [PCIe 6.0 vs PCIe 5.0](/interview/pcie-6-vs-pcie-5/)
- [InfiniBand vs Ethernet for AI clusters](/interview/infiniband-vs-ethernet/)
- [What is new in Blackwell's GB200 NVL72?](/interview/nvidia-blackwell-architecture/)
