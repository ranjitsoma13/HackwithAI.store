---
title: What is the ASIC design flow, from RTL to tape-out?
slug: asic-design-flow
topic: Semiconductors & chipmaking
level: Mid
description: The ASIC design flow explained - specification and architecture, RTL design, verification (simulation, UVM, formal, emulation), logic synthesis, design for test, floorplanning, place and route, clock tree synthesis, timing closure (STA), physical verification (DRC, LVS), sign-off, GDSII tape-out, and bring-up.
answer: Building a custom chip goes from an architecture spec to RTL code (Verilog/SystemVerilog) that describes the logic. Verification teams simulate and formally check it, often spending more effort than design. Synthesis turns RTL into a gate-level netlist for a target process; physical design then floorplans, places the cells, builds the clock tree and routes the wires. Static timing analysis, power analysis and physical checks (DRC, LVS) must all pass before the layout is sent to the foundry as GDSII or OASIS - the tape-out. Months later, first silicon returns for bring-up.
field_note:
---

## The flow

| Stage | Output | Key tools/checks |
|---|---|---|
| Architecture | Spec, performance model | C++/Python models |
| RTL design | Verilog/SystemVerilog | Lint, CDC checks |
| Verification | Coverage, bug reports | Simulation (UVM), formal, emulation on FPGAs or emulators |
| Synthesis | Gate-level netlist | Timing constraints (SDC) |
| DFT | Scan chains, BIST, test patterns | ATPG |
| Floorplan | Block placement, power grid, I/O | Area, power budget |
| Place and route | Placed and routed layout | Congestion, timing |
| Clock tree synthesis | Balanced clock network | Skew, power |
| Sign-off | Clean layout | STA, IR drop, EM, DRC, LVS, antenna |
| Tape-out | GDSII/OASIS to foundry | Mask making |
| Bring-up | Working silicon | Lab test, firmware, errata |

## Why verification dominates

A bug found after tape-out can cost a new mask set (millions of dollars at advanced nodes) and months of delay. Teams use constrained random testing, coverage metrics, formal proofs for control logic, and hardware emulation to run real software before silicon exists.

## Timing closure

Static timing analysis checks every path against the clock across process, voltage and temperature corners. Fixes include resizing cells, buffering, pipelining, or changing the floorplan.

## EDA vendors

Synopsys, Cadence and Siemens EDA dominate commercial tools. Open-source flows (OpenROAD, Yosys) exist for older nodes and education.

## Common mistakes

- Starting physical design before the RTL is stable, causing repeated churn.
- Underestimating DFT and test cost.
- Treating first silicon as final; most chips need a metal fix or respin.

## Follow-up questions

- [How does an FPGA work?](/interview/fpga-architecture-luts/)
- [ASIC vs FPGA vs GPU](/interview/asic-vs-fpga-vs-gpu/)
- [What are wafer yield and defect density?](/interview/wafer-yield-and-defect-density/)
