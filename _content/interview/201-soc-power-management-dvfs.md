---
title: How does SoC power management work? DVFS, clock gating and power domains
slug: soc-power-management-dvfs
topic: Semiconductors & chipmaking
level: Mid
description: SoC power management explained - dynamic voltage and frequency scaling (DVFS) and operating performance points, clock gating, power gating and power domains, retention, idle states (C-states) vs performance states (P-states), power management ICs, firmware and OS roles (cpufreq, cpuidle, SCMI), and thermal throttling.
answer: An SoC saves power by doing as little as possible at the lowest voltage possible. Dynamic voltage and frequency scaling (DVFS) lowers clock speed and supply voltage together when full performance isn't needed; since dynamic power scales with voltage squared times frequency, this saves a lot. Clock gating stops the clock to idle logic, and power gating cuts supply to whole blocks or cores, optionally keeping state in retention cells. The operating system and power-management firmware choose these states based on load, deadlines and temperature.
field_note:
---

## Techniques

| Technique | What it does | Saves |
|---|---|---|
| Clock gating | Stops the clock to idle registers | Dynamic power |
| DVFS | Lowers voltage and frequency together | Dynamic power (strongly) |
| Power gating | Turns off supply to a block | Leakage too |
| Retention | Keeps key state with a tiny supply while the block is off | Faster wake-up |
| Body biasing (some processes) | Shifts transistor thresholds | Leakage vs speed trade-off |

## Power equation

`P_dynamic ≈ C x V² x f`, plus leakage that grows with voltage and temperature.

## States

- **P-states / OPPs**: operating performance points (voltage-frequency pairs) for active running.
- **C-states / idle states**: deeper states turn off more (clock-gated → power-gated → cluster off) with longer wake-up times.

## Who controls it

- **OS**: Linux `cpufreq` governors (schedutil) pick frequencies; `cpuidle` picks idle states; devfreq for GPUs and memory.
- **Firmware/SCP**: a power-management microcontroller sequences voltage rails and clocks; Arm SCMI is the standard interface.
- **PMIC**: generates the voltage rails; changes voltage on request.
- **Thermal framework**: lowers OPPs when temperature limits are reached.

## Embedded considerations

- Choosing idle states that meet interrupt-latency requirements.
- Drivers must save and restore device state across power gating (runtime PM).
- Wake-up sources and their latency.

## Common mistakes

- Racing to idle vs running slowly: sometimes finishing fast and sleeping saves more energy.
- Forgetting that deep idle states increase interrupt latency.

## Follow-up questions

- [What is an SoC?](/interview/what-is-an-soc/)
- [What is a network-on-chip?](/interview/noc-network-on-chip/)
- [What is interrupt latency?](/interview/interrupt-latency/)
