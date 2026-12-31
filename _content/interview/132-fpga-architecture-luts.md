---
title: How does an FPGA work? LUTs, flip-flops, DSP blocks and routing explained
slug: fpga-architecture-luts
topic: Semiconductors & chipmaking
level: Mid
description: FPGA architecture explained - lookup tables (LUTs) and flip-flops in logic blocks, programmable routing, block RAM, DSP slices, hard IP (PCIe, transceivers, CPU cores), the bitstream and configuration memory, the HDL-to-bitstream flow, timing closure, and where FPGAs are used today.
answer: An FPGA is a chip full of small configurable logic blocks connected by programmable wiring. Each block contains lookup tables (LUTs) - tiny memories that can implement any logic function of a few inputs - and flip-flops to store state. Around them are block RAMs, DSP slices for fast multiply-accumulate, and hard IP such as PCIe controllers, high-speed transceivers and sometimes Arm cores. A configuration bitstream, generated from Verilog or VHDL, sets every LUT and routing switch, so the same chip can become a different circuit after reprogramming.
field_note:
---

## The building blocks

| Block | What it does |
|---|---|
| LUT (e.g. 6-input) | Implements any boolean function of its inputs (a 64-entry truth table) |
| Flip-flop | Stores one bit per clock; builds registers and state machines |
| Carry chain | Fast adders and counters |
| Programmable routing | Switch boxes connecting blocks; often most of the chip area and delay |
| Block RAM | Dual-port on-chip memory (tens of Kb per block) |
| DSP slice | Hard multiplier/accumulator for signal processing and AI |
| Hard IP | PCIe, Ethernet MACs, transceivers, memory controllers, Arm cores (SoC FPGAs) |

## From code to bitstream

1. Write RTL in Verilog, SystemVerilog or VHDL (or use HLS from C++).
2. **Synthesis**: convert RTL into a netlist of LUTs, flip-flops, RAMs and DSPs.
3. **Place and route**: assign each element to a physical location and connect the routing.
4. **Timing analysis**: check every path meets the clock period (timing closure).
5. Generate the **bitstream** and load it (from flash at power-up, or over JTAG/PCIe).

## FPGAs vs ASICs

FPGAs are reprogrammable and need no mask costs, but run at a few hundred MHz and use more power and area per function than a custom ASIC. They shine at low-to-medium volume, prototyping, and workloads that change.

## Where they are used

- ASIC prototyping and emulation.
- Telecom and 5G radio, networking (packet processing, SmartNICs).
- Low-latency trading, industrial control, aerospace and defence.
- Video processing and some AI inference.

Main vendors: AMD (Xilinx) and Altera, plus Lattice and Microchip for low-power parts.

## Common mistakes

- Writing RTL like software; hardware runs in parallel and must meet timing.
- Ignoring clock domain crossings, which cause metastability bugs.

## Follow-up questions

- [ASIC vs FPGA vs GPU](/interview/asic-vs-fpga-vs-gpu/)
- [What is the ASIC design flow?](/interview/asic-design-flow/)
- [What is an SoC?](/interview/what-is-an-soc/)
