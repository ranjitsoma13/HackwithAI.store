---
title: Why are Arm server CPUs taking over the cloud? Graviton, Grace, Axion and Cobalt
slug: arm-server-cpus
topic: Computer hardware
level: Mid
description: Arm server CPUs explained - AWS Graviton, NVIDIA Grace and Vera, Google Axion, Microsoft Cobalt and Ampere, Arm Neoverse cores and licensing (CSS), why hyperscalers build their own CPUs (cost, power, control), performance per watt, software compatibility, and where x86 still leads.
answer: Hyperscalers increasingly design their own Arm-based server CPUs because owning the chip lets them optimise cost, power and features for their own data centers. AWS has Graviton, Google has Axion, Microsoft has Cobalt, and NVIDIA uses Grace and Vera in its AI systems; Ampere sells Arm server chips to others. Most are built on Arm Neoverse cores. They often deliver better performance per watt and per dollar for cloud workloads such as web services, databases and containers, and most Linux software now runs on Arm. x86 still leads in legacy enterprise software and some single-thread-heavy workloads.
field_note:
---

## The main chips

| Chip | Company | Core basis | Used for |
|---|---|---|---|
| Graviton (several generations) | AWS | Arm Neoverse | General EC2 instances |
| Axion | Google | Arm Neoverse V2 | Google Cloud VMs |
| Cobalt | Microsoft | Arm Neoverse (CSS) | Azure VMs |
| Grace / Vera | NVIDIA | Neoverse V2 / custom Arm | Hosts for NVIDIA GPUs |
| AmpereOne | Ampere | Custom Arm | Cloud and on-premises |

## Why build your own

- **Cost**: no x86 margins; designs sized for the provider's fleet.
- **Power**: data centers are power-limited; better performance per watt means more servers per megawatt.
- **Control**: custom features (security, accelerators, memory) and roadmaps.
- **Arm's model**: Neoverse cores and Compute Subsystems (CSS) shorten design time.

## Software

- Linux distributions, containers, Kubernetes, databases, Java, Go, Python and most open-source stacks support Arm64.
- Multi-architecture container images make deployment straightforward.
- Remaining friction: proprietary or old x86-only binaries, some vendor tools, and hand-tuned x86 assembly.

## Where x86 remains strong

Intel Xeon and AMD EPYC still dominate enterprise on-premises servers, Windows Server, and workloads needing the highest per-core performance or specific instructions (e.g. AVX-512, AMX).

## Common mistakes

- Assuming Arm is only for low-power devices.
- Benchmarking only peak speed instead of cost and power per unit of work.

## Follow-up questions

- [ARM vs x86](/interview/arm-vs-x86/)
- [What are the Grace and Vera CPUs for?](/interview/vera-cpu-and-grace/)
- [What is RISC-V?](/interview/risc-v/)
