---
title: What are co-packaged optics (CPO)?
slug: co-packaged-optics-cpo
topic: Semiconductors & chipmaking
level: Senior
description: Co-packaged optics explained - moving optical engines from pluggable transceivers into the switch or processor package, why electrical SerDes reach and power force the change, laser sources (external laser modules), power savings per bit, NVIDIA Spectrum-X and Quantum-X photonics switches, Broadcom CPO, serviceability and reliability concerns.
answer: In a normal switch, the chip sends electrical signals across the circuit board to pluggable optical transceivers at the front panel, which convert them to light. At 200 Gb/s per lane, driving those long electrical paths costs a lot of power. Co-packaged optics put the optical engines right next to the switch chip inside the same package, so the electrical path is millimetres long. That cuts interconnect power per bit substantially and allows more bandwidth per switch. Lasers are usually kept in separate replaceable modules. NVIDIA and Broadcom have announced CPO switches for AI networks.
field_note:
---

## Pluggable vs co-packaged

| | Pluggable transceivers | Co-packaged optics |
|---|---|---|
| Location of optics | Front panel modules (OSFP, QSFP-DD) | Inside the switch/ASIC package |
| Electrical path | Long PCB traces, needs strong SerDes and DSPs | Millimetres |
| Power per 800G port | Roughly 15+ W for DSP-based modules | Several times lower (vendor claims) |
| Serviceability | Hot-swap a failed module | Optics fixed; lasers external and replaceable |
| Maturity | Very mature, multi-vendor | Early deployment |

## Why now

- SerDes speeds doubled to 200G per lane; electrical reach on PCBs keeps shrinking.
- AI clusters need hundreds of thousands of optical links; transceiver power and cost add up to megawatts.
- Silicon photonics can now be built in high volume next to logic.

## Building blocks

- **Photonic integrated circuits**: modulators, waveguides, photodetectors in silicon.
- **External laser source (ELS)** modules feed light in through fibre, keeping the hot, failure-prone part replaceable.
- **Fibre attach** to the package.
- Packaging from foundries such as TSMC's COUPE platform.

## Products and plans

NVIDIA announced Quantum-X (InfiniBand) and Spectrum-X (Ethernet) Photonics switches with CPO; Broadcom has shipped CPO versions of its Tomahawk switches. CPO on GPUs and accelerators themselves is the next step for larger scale-up domains.

## Concerns

- Reliability and repair: a failed optical engine can mean replacing the switch.
- Yield of combined electronic and photonic packages.
- Standards and multi-vendor interoperability.

## Common mistakes

- Thinking CPO removes lasers from the system; it moves them to external modules.
- Assuming CPO replaces all pluggables soon; both will coexist for years.

## Follow-up questions

- [What is silicon photonics?](/interview/silicon-photonics/)
- [What are linear pluggable optics (LPO)?](/interview/linear-pluggable-optics-lpo/)
- [What is an optical interconnect?](/interview/optical-interconnect/)
