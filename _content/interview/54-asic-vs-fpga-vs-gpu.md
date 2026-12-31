---
title: ASIC vs FPGA vs GPU - when do you build a custom chip?
slug: asic-vs-fpga-vs-gpu
topic: Semiconductors & chipmaking
level: Mid
description: ASIC vs FPGA vs GPU vs CPU compared - flexibility, performance per watt, unit cost, NRE and time to market, examples like Google TPU and Bitcoin miners, how ASIC design flows work, and how to decide which one fits a workload.
answer: An ASIC (application-specific integrated circuit) is a chip designed for one job. It gives the best performance per watt and lowest unit cost at volume, but costs tens to hundreds of millions of dollars and one to three years to design, and can't change after tape-out. An FPGA is reprogrammable hardware - good for prototypes, low volumes and low-latency pipelines. A GPU is a programmable parallel processor - the flexible choice for AI and other changing workloads.
field_note:
---

## Comparison

| | CPU | GPU | FPGA | ASIC |
|---|---|---|---|---|
| Flexibility | Highest | High | Reconfigurable hardware | Fixed after manufacture |
| Performance per watt (on its target) | Low | Good | Good | Best |
| Upfront cost (NRE) | None | None | Low | Very high ($10M to $500M+) |
| Unit cost at volume | Medium | High | High | Lowest |
| Time to deploy | Days | Days | Weeks to months | 1-3 years |
| Latency | Variable | Higher (batching) | Lowest, deterministic | Very low |
| Examples | Any server | NVIDIA, AMD GPUs | AMD Versal, Intel Agilex | Google TPU, AWS Trainium, Bitcoin miners, phone ISPs |

## When an ASIC makes sense

1. **Volume is huge** - millions of units, or a hyperscaler running one workload on hundreds of thousands of chips.
2. **The algorithm is stable** - it won't change before the chip ships.
3. **Power or cost dominates** - mobile devices, or data centers where electricity is the main cost.
4. You have, or can buy, a design team and a foundry slot.

Examples: Google built TPUs once it was clear neural networks would be a long-term workload; Bitcoin moved from GPUs to FPGAs to ASICs as the hash algorithm was fixed forever.

## When an FPGA wins

- Low or medium volume where an ASIC can't repay its NRE.
- **Deterministic, very low latency**: high-frequency trading, 5G radio, network packet processing.
- Prototyping an ASIC design before tape-out.
- Standards still changing, so hardware must be updated in the field.

## When a GPU wins

- Workloads change often (AI research, new model types).
- You need a mature software ecosystem now.
- You need to buy capacity in months, not years.

## The ASIC design flow, briefly

Specification → RTL design (Verilog/SystemVerilog) → verification (often 50%+ of the effort) → synthesis → place and route → timing and power sign-off → **tape-out** → fab → bring-up and test. A respin after a bug can cost months and millions of dollars.

## Common mistakes

- Comparing an ASIC's peak numbers with a GPU's without counting NRE and time to market.
- Assuming FPGAs are always slower; for streaming, fixed-latency tasks they often beat GPUs.
- Forgetting software: a custom chip needs compilers and drivers, often the hardest part.

## Follow-up questions

- [What are AI chips: GPU, TPU, NPU and ASIC?](/interview/ai-chips-accelerators/)
- [What is an SoC?](/interview/what-is-an-soc/)
- [What are chiplets?](/interview/chiplet-architecture/)
