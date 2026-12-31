---
title: Foundry vs IDM vs fabless - how is the chip industry organised?
slug: foundry-vs-idm-vs-fabless
topic: Semiconductors & chipmaking
level: Junior
description: Chip industry business models explained - fabless designers (NVIDIA, AMD, Qualcomm, Apple, Broadcom), pure-play foundries (TSMC, GlobalFoundries, UMC), integrated device manufacturers (Intel, Samsung, Texas Instruments, Micron), OSAT packaging companies, EDA and IP suppliers, equipment makers, and why the industry split this way.
answer: Fabless companies design chips but don't own factories; NVIDIA, AMD, Qualcomm, Apple and Broadcom are examples. Foundries such as TSMC manufacture chips designed by others. Integrated device manufacturers (IDMs) like Intel, Samsung, Texas Instruments and the memory makers design and build their own chips, and some also offer foundry services. Around them are EDA tool vendors, IP licensors like Arm, equipment makers such as ASML and Applied Materials, and OSAT companies that package and test chips. The split exists because leading-edge fabs cost tens of billions of dollars, so sharing them across many customers is more efficient.
field_note:
---

## The models

| Model | Designs | Manufactures | Examples |
|---|---|---|---|
| Fabless | Yes | No (uses foundries) | NVIDIA, AMD, Qualcomm, Apple, Broadcom, MediaTek |
| Pure-play foundry | Customers' designs | Yes | TSMC, GlobalFoundries, UMC, SMIC |
| IDM | Yes | Yes (mostly own fabs) | Intel, Samsung, Texas Instruments, Micron, SK hynix, Infineon |
| IDM + foundry | Both | Yes | Samsung Foundry, Intel Foundry |
| OSAT | No | Packaging and test | ASE, Amkor, JCET |

## The wider ecosystem

- **EDA**: Synopsys, Cadence, Siemens EDA.
- **IP**: Arm (CPU cores), Synopsys and Cadence (interface IP), RISC-V cores from several vendors.
- **Equipment**: ASML (lithography), Applied Materials, Lam Research, Tokyo Electron, KLA.
- **Materials**: wafers, photoresists, specialty gases.

## Why the split happened

- Leading-edge fabs now cost US$20 billion or more each and need huge volume to pay off.
- Foundries spread that cost across hundreds of customers.
- Fabless firms focus their money on design and software.

## Trade-offs

| | Fabless + foundry | IDM |
|---|---|---|
| Capital needs | Low for designer | Very high |
| Control of process | Limited; shared roadmap | Full; can co-optimise design and process |
| Supply risk | Depends on foundry capacity | Own capacity, but costly if underused |

## Common mistakes

- Thinking NVIDIA or Apple make their own chips in their own factories.
- Ignoring packaging (OSAT, CoWoS) as part of manufacturing.

## Follow-up questions

- [What is TSMC?](/interview/tsmc-foundry/)
- [Where are TSMC's fabs?](/interview/tsmc-arizona-and-global-fabs/)
- [What is the ASIC design flow?](/interview/asic-design-flow/)
