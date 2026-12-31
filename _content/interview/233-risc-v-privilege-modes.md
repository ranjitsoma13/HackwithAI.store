---
title: What are RISC-V privilege modes (M, S, U)?
slug: risc-v-privilege-modes
topic: Emerging tech
level: Senior
description: RISC-V privilege levels explained - machine mode (M) for firmware, supervisor mode (S) for operating system kernels, user mode (U) for applications, CSRs such as mstatus, mtvec and satp, traps and interrupt delegation (medeleg, mideleg), OpenSBI and the SBI interface, PMP memory protection, the hypervisor extension, and typical embedded vs Linux configurations.
answer: RISC-V defines privilege levels that control what code can do. Machine mode (M) is the most privileged and always present; firmware runs there with full access to hardware. Supervisor mode (S) is for operating system kernels and supports virtual memory through page tables. User mode (U) runs applications with restricted access. Traps such as interrupts and exceptions go to M-mode by default but can be delegated to S-mode. On Linux systems, OpenSBI firmware in M-mode provides services to the kernel through the Supervisor Binary Interface. Small microcontrollers may implement only M-mode, or M and U with physical memory protection.
field_note:
---

## Modes

| Mode | Runs | Key features |
|---|---|---|
| M (machine) | Firmware, bare-metal code, OpenSBI | Full hardware access, PMP configuration, handles traps by default |
| S (supervisor) | OS kernel (Linux) | Virtual memory (satp, Sv39/Sv48), S-mode traps |
| U (user) | Applications | No privileged CSRs; system calls via ecall |
| H extension (HS/VS/VU) | Hypervisors and guests | Two-stage address translation |

## Common configurations

| System | Modes |
|---|---|
| Simple MCU | M only |
| Secure MCU / RTOS | M + U with PMP |
| Linux-capable | M + S + U |
| Virtualisation | M + HS + VS + VU |

## Important CSRs

| CSR | Purpose |
|---|---|
| mstatus / sstatus | Global interrupt enable, previous mode |
| mtvec / stvec | Trap vector base address |
| mepc / sepc | Return address after trap |
| mcause / scause | Trap cause |
| medeleg / mideleg | Delegate exceptions/interrupts to S-mode |
| satp | Page table root and mode |
| pmpcfg / pmpaddr | Physical memory protection regions |

## Traps

1. Trap occurs: hardware saves PC in xepc, cause in xcause, switches to the handler's mode.
2. Handler runs (in M or S depending on delegation).
3. `mret` / `sret` returns to the previous mode.

## SBI

The Supervisor Binary Interface lets the kernel ask M-mode firmware for timers, inter-processor interrupts, remote fences, console output and system reset, keeping the kernel portable across hardware.

## Common mistakes

- Forgetting to delegate traps so every page fault goes to firmware.
- Misconfiguring PMP so S-mode can't access memory after boot.

## Follow-up questions

- [What is RISC-V?](/interview/risc-v/)
- [The RISC-V Vector extension](/interview/risc-v-vector-extension/)
- [What is interrupt latency?](/interview/interrupt-latency/)
