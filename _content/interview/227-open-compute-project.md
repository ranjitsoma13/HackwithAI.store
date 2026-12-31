---
title: What is the Open Compute Project (OCP)?
slug: open-compute-project
topic: Emerging tech
level: Junior
description: Open Compute Project explained - an open hardware community started by Facebook in 2011, open designs for servers, racks (Open Rack with 48 V busbars), power, storage, networking and cooling, OCP NIC 3.0 and accelerator modules (OAM), Caliptra root of trust, influence on hyperscale and AI data centers, and how vendors certify products.
answer: The Open Compute Project is a community, started by Facebook (now Meta) in 2011, that shares hardware designs for data centers openly, much like open-source software. Members such as Microsoft, Google, Meta, Intel, AMD, NVIDIA and many vendors publish specifications for servers, racks, power shelves, storage, network switches, cooling and management. Well-known results include Open Rack with 48 V busbars, the OCP NIC 3.0 card format, the OCP Accelerator Module (OAM), and the Caliptra silicon root of trust. Many AI racks borrow from or contribute to OCP designs.
field_note:
---

## Why it started

Hyperscalers wanted cheaper, more efficient hardware without vendor-specific features they didn't need, and found that sharing designs lowered costs for everyone.

## Notable specifications

| Area | Examples |
|---|---|
| Racks and power | Open Rack v3 (21-inch wide, 48 V busbar, power shelves, battery backup units) |
| Servers | Multi-host and modular server designs |
| NICs | OCP NIC 3.0 form factor (now standard on many servers) |
| Accelerators | OAM module and universal baseboard (UBB) |
| Security | Caliptra root of trust, platform attestation |
| Management | Redfish profiles, OpenBMC |
| Cooling | Advanced cooling solutions, liquid cooling and immersion guidelines |
| Networking | Open switch hardware, SONiC network OS (community collaboration) |

## AI relevance

- Large AI racks contributed to OCP (for example rack and power designs for very high-density GPU racks).
- OAM lets accelerators from different vendors share baseboards.
- 48 V and higher-voltage power distribution designs support 100+ kW racks.

## For vendors and buyers

- "OCP Accepted" and "OCP Inspired" product labels.
- Buyers get multiple sources for similar hardware.
- Regional OCP summits share deployment experience.

## Common mistakes

- Assuming OCP hardware is only for hyperscalers; colocation and telcos use it too.
- Confusing OCP NIC 3.0 with a networking protocol; it's a card form factor.

## Follow-up questions

- [What is a hyperscale data center?](/interview/hyperscale-data-center/)
- [What is a BMC?](/interview/bmc-and-server-management/)
- [What is PUE?](/interview/pue-data-center-efficiency/)
