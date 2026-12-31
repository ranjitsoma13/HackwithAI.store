---
title: What comes after PCIe 6.0? PCIe 7.0 and 8.0 explained
slug: pcie-7-and-8-roadmap
topic: Interconnects & networking
level: Mid
description: The PCIe roadmap after 6.0 - PCIe 7.0 at 128 GT/s (spec released 2025) and PCIe 8.0 at 256 GT/s in development, what stays the same (PAM4, FLIT mode, backward compatibility), bandwidth per x16 link, the push toward optics, and which products need it first.
answer: PCI-SIG keeps doubling the transfer rate roughly every three years. PCIe 7.0, released in June 2025, runs at 128 GT/s per lane using the same PAM4 signalling and FLIT mode as PCIe 6.0, giving about 256 GB/s each way on an x16 link (512 GB/s total). PCIe 8.0 is in development at 256 GT/s. The main challenges are signal loss on copper, power and cost, so retimers, better board materials and optical links become more important. Data center AI, networking and CXL devices adopt each generation first.
field_note:
---

## The roadmap

| Generation | Rate per lane | Encoding | x16 bandwidth per direction | Spec year |
|---|---|---|---|---|
| PCIe 5.0 | 32 GT/s | NRZ, 128b/130b | ~64 GB/s | 2019 |
| PCIe 6.0 | 64 GT/s | PAM4, FLIT with FEC | ~128 GB/s | 2022 |
| PCIe 7.0 | 128 GT/s | PAM4, FLIT with FEC | ~256 GB/s | 2025 |
| PCIe 8.0 | 256 GT/s (target) | In development | ~512 GB/s | Targeted for later this decade |

## What stays the same

- **Backward compatibility**: a PCIe 7.0 device trains down to older speeds.
- **FLIT mode and FEC** from PCIe 6.0 carry over, so latency behaviour is similar.
- **Software model**: config space, BARs, MSI-X and drivers look the same to the OS.

## What gets harder

- **Channel reach**: higher frequencies lose more signal per inch of PCB trace, so boards need low-loss materials, shorter traces or retimers.
- **Power** per lane for SerDes and equalisation.
- **Optics**: PCI-SIG has an optical work group so PCIe can run over fibre for rack-scale links.

## Who needs it

AI accelerators and NICs (800G and 1.6T Ethernet need more host bandwidth), CXL memory devices, and fast storage. Desktop PCs usually lag several years because consumer GPUs and SSDs rarely saturate PCIe 5.0.

## Common mistakes

- Quoting bidirectional totals as if they were one-way bandwidth.
- Assuming each new generation lands in PCs right away.
- Forgetting that a link runs at the speed of its slowest partner.

## Follow-up questions

- [PCIe 6.0 vs PCIe 5.0](/interview/pcie-6-vs-pcie-5/)
- [How do signal integrity limits shape PCIe at 64 GT/s and beyond?](/interview/pcie-signal-integrity-at-64gt/)
- [Retimer vs redriver](/interview/pcie-retimer-vs-redriver/)
