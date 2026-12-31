---
title: What is Open RAN?
slug: open-ran
topic: Interconnects & networking
level: Mid
description: Open RAN explained - splitting the radio access network into radio unit, distributed unit and centralized unit with open interfaces (O-RAN Alliance fronthaul split 7.2x), mixing vendors, virtualised RAN on commercial servers with accelerators, the RAN Intelligent Controller (RIC) and xApps, benefits, integration challenges and real deployments.
answer: A traditional mobile radio network uses tightly integrated equipment from one vendor. Open RAN breaks the radio access network into standard parts - the radio unit (RU) on the tower, the distributed unit (DU) and the centralized unit (CU) - with open, specified interfaces between them, so operators can mix vendors. Much of the processing runs as software on commercial servers (virtualised or cloud RAN), sometimes with accelerators. A RAN Intelligent Controller lets third-party apps optimise the network. The goals are more competition and flexibility; the challenges are integration, performance and energy efficiency.
field_note:
---

## The split

| Unit | Location | Function |
|---|---|---|
| RU (radio unit) | At the antenna | RF, beamforming, lower PHY (in split 7.2x) |
| DU (distributed unit) | Cell site or edge | Upper PHY, MAC, RLC; strict real-time |
| CU (centralized unit) | Regional data center | PDCP, RRC; less time-critical |

Fronthaul (RU-DU) uses the O-RAN split 7.2x over Ethernet with eCPRI; timing via PTP/SyncE.

## Key pieces

- **Open interfaces** defined by the O-RAN Alliance.
- **vRAN / cloud RAN**: DU/CU software on servers with Kubernetes; Layer-1 acceleration on FPGAs, ASICs, GPUs or CPU instruction extensions.
- **RIC (RAN Intelligent Controller)**: near-real-time and non-real-time controllers running xApps/rApps for traffic steering, energy saving and interference management.

## Benefits

- Vendor diversity and supply chain resilience.
- Software upgrades and new features faster.
- Shared hardware with edge computing and AI workloads.

## Challenges

- Multi-vendor integration and testing.
- Matching the energy efficiency and performance of integrated base stations, especially for massive MIMO.
- Security across more interfaces.
- Operations complexity.

## Status

Several operators run large Open RAN or vRAN deployments, while many networks adopt open interfaces gradually alongside traditional equipment. AI-RAN efforts explore running RAN and AI on the same GPU-equipped servers.

## Common mistakes

- Equating Open RAN with "white-box everything"; many deployments are single-vendor vRAN with open interfaces.
- Ignoring timing and synchronisation requirements in fronthaul.

## Follow-up questions

- [What is 5G-Advanced, and what will 6G bring?](/interview/5g-advanced-and-6g/)
- [What is multi-access edge computing?](/interview/multi-access-edge-computing-mec/)
- [What are satellite (NTN) 5G networks?](/interview/ntn-satellite-5g/)
