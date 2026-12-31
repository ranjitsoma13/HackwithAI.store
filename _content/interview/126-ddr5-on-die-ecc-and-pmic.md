---
title: What is DDR5 on-die ECC, and why does DDR5 have a PMIC on the module?
slug: ddr5-on-die-ecc-and-pmic
topic: Computer hardware
level: Mid
description: DDR5 reliability and power features explained - on-die ECC inside each DRAM chip vs side-band ECC on ECC DIMMs, why on-die ECC is not full ECC, the PMIC that moves voltage regulation onto the module, two 32-bit subchannels, the SPD hub and temperature sensors, and what they mean for servers and PCs.
answer: DDR5 chips include on-die ECC: each DRAM chip corrects single-bit errors inside itself before data leaves the chip, which became necessary as DRAM cells got smaller. It does not protect data on the bus or report errors to the system, so servers still use ECC DIMMs with extra chips for full end-to-end protection. DDR5 also moved voltage regulation from the motherboard onto each module with a PMIC (power management IC), giving cleaner power at higher speeds, and split each module into two independent 32-bit subchannels.
field_note:
---

## On-die ECC vs side-band ECC

| | On-die ECC (every DDR5 chip) | Side-band ECC (ECC DIMMs) |
|---|---|---|
| Where | Inside each DRAM chip | Extra chips on the module; controller checks |
| Protects | Cell array errors inside the chip | Data end to end, including the bus |
| Visible to OS | No | Yes: corrected/uncorrected error reporting |
| Purpose | Improve yield and reliability of dense DRAM | System-level data integrity |

DDR5 ECC RDIMMs use 80-bit channels (2 x 40-bit subchannels: 32 data + 8 ECC bits each). Consumer non-ECC DDR5 is still "non-ECC" from the system's point of view.

## The PMIC

- DDR4 got its voltages from regulators on the motherboard.
- DDR5 modules receive 12 V (servers) or 5 V (client) and the PMIC generates the DRAM voltages locally.
- Benefits: better regulation close to the chips, and board designs that scale to more modules.
- Downside: more cost and heat on the module; PMIC quality matters for overclocking.

## Other DDR5 changes

- **Two 32-bit subchannels** per module improve efficiency for small accesses.
- **SPD hub** with an I3C-capable bus and **temperature sensors** on the module.
- **Burst length 16**, more bank groups, same-bank refresh.

## Why it matters

- Servers: still require RDIMMs with ECC; on-die ECC is not a substitute.
- PCs: on-die ECC improves stability but won't report errors.
- Embedded designers choose between DDR5, LPDDR5X and ECC options based on reliability needs.

## Common mistakes

- Advertising consumer DDR5 as "ECC memory" because of on-die ECC.
- Forgetting that RDIMMs, UDIMMs and SODIMMs are not interchangeable in DDR5.

## Follow-up questions

- [What is DDR5, and how is it different from DDR4?](/interview/ddr5-vs-ddr4/)
- [LPDDR5X vs DDR5](/interview/lpddr5x-vs-ddr5/)
- [What hardware goes into a data center server?](/interview/data-center-hardware/)
