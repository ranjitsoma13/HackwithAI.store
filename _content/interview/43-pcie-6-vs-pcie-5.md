---
title: PCIe 6.0 vs PCIe 5.0 - what is the difference?
slug: pcie-6-vs-pcie-5
topic: Interconnects & networking
level: Mid
description: PCIe 6.0 vs PCIe 5.0 compared - 64 GT/s vs 32 GT/s, PAM4 vs NRZ, FLIT mode and FEC, bandwidth per lane and x16, latency, who uses each one today, and why GPUs and data center hardware moved first.
answer: PCIe 6.0 doubles PCIe 5.0's rate from 32 GT/s to 64 GT/s, giving about 121 GB/s per direction on an x16 link instead of about 63 GB/s. It gets there by switching from NRZ to PAM4 signalling at the same 32 GBaud, which needs forward error correction and fixed 256-byte FLITs. PCIe 5.0 is mainstream in desktops and servers; PCIe 6.0 is arriving first in AI GPUs, NICs, CXL memory and data center SSDs.
field_note:
---

## The comparison

| | PCIe 5.0 | PCIe 6.0 |
|---|---|---|
| Released | 2019 | 2022 |
| Rate per lane | 32 GT/s | 64 GT/s |
| Signalling | NRZ (2 levels, 1 bit per symbol) | PAM4 (4 levels, 2 bits per symbol) |
| Symbol rate | 32 GBaud | 32 GBaud |
| Encoding | 128b/130b | FLIT (256 bytes), 1b/1b |
| Error handling | LCRC + replay | FEC + CRC + per-FLIT retry |
| x16 bandwidth, per direction | ~63 GB/s | ~121 GB/s |
| Low-power width change | Needs retraining | **L0p**, without stopping traffic |
| CXL version on top | CXL 1.1 / 2.0 | CXL 3.x |

## Why the jump needed PAM4

Running NRZ at 64 GBaud would push signal frequencies so high that board losses become unmanageable. PAM4 keeps the 32 GBaud symbol rate and sends two bits per symbol instead. The cost is a much smaller signal eye and more bit errors, which is why PCIe 6.0 adds FEC and FLITs. See [what changed in PCIe 6.0](/interview/pcie-gen6-flit-pam4/) for the FLIT layout.

## Who needs PCIe 6.0

- **AI servers**: GPUs, 800G network cards and DPUs need more host bandwidth. NVIDIA's Blackwell Ultra generation added PCIe 6.0 support.
- **CXL memory expanders**: CXL 3.x runs on the PCIe 6.0 physical layer.
- **Enterprise SSDs**: Gen6 NVMe drives target data centers first.
- **Desktops**: no consumer device saturates PCIe 5.0 yet, so consumer PCs will move later.

## Practical considerations

- **Signal integrity**: Gen6 boards need better materials, shorter traces or [retimers](/interview/pcie-retimer-vs-redriver/).
- **Compatibility**: a Gen6 device works in a Gen5 slot at Gen5 speed, and the other way round.
- **Latency**: FEC adds only a few nanoseconds, and FLITs make small packets more efficient.

## Common mistakes

- Saying PCIe 6.0 doubled the clock. The symbol rate stayed the same; the bits per symbol doubled.
- Adding both directions and quoting 256 GB/s as if one direction could use it.
- Expecting faster gaming. Current graphics cards barely use PCIe 5.0 x16.

## Follow-up questions

- [What is the bandwidth of every PCIe generation?](/interview/pcie-generations-bandwidth/)
- [How does NVLink compare with PCIe?](/interview/nvidia-nvlink/)
- [How does CXL build on PCIe?](/interview/cxl-vs-pcie/)
