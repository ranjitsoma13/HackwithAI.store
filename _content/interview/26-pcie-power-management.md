---
title: How does PCIe power management work (D-states, L-states, ASPM)?
slug: pcie-power-management
topic: PCIe & DMA
level: Mid
description: PCIe power management explained - device D-states, link L-states, ASPM L0s and L1, L1.1 and L1.2 substates with CLKREQ#, LTR, and why enabling ASPM sometimes breaks devices.
answer: Device power states (D0, D1, D2, D3hot, D3cold) are set by software and say how much of the function is powered. Link power states (L0, L0s, L1, L2, L3) say what the link is doing. ASPM lets hardware put an idle link into L0s or L1 on its own, and L1 substates (L1.1, L1.2) save more by turning off clocks. Each step down saves power but costs exit latency, which the device must be able to tolerate.
field_note:
---

## Device states (D-states)

| State | Meaning |
|---|---|
| **D0** | Fully on |
| D1, D2 | Optional intermediate states, rarely used |
| **D3hot** | Function off, config space still reachable, main power on |
| **D3cold** | Main power removed; needs a full re-init on resume |

Software sets D0-D3hot through the PM capability's PMCSR register. D3cold needs platform help (ACPI `_PR3`, power GPIO). A device in D3hot puts its link in **L1**.

## Link states (L-states)

| State | Who enters it | Exit latency |
|---|---|---|
| **L0** | Active | - |
| **L0s** | ASPM, per direction | Below 1 us typically |
| **L1** | ASPM, or because of D3hot | Several us |
| **L1.1** | L1 + CLKREQ# deasserted, common-mode kept | Tens of us |
| **L1.2** | L1 + common-mode voltage off too | Up to ~100 us |
| L2 / L3 | Main power off (aux power / no power) | Full re-link |

**L1 substates** let a laptop SSD or Wi-Fi card idle at milliwatts. They need the **CLKREQ#** signal wired on the board.

## How ASPM decides

- Each device reports **acceptable latency** for L0s and L1 in Device Capabilities; each link reports its **exit latency** in Link Capabilities.
- The OS enables ASPM on a link only if the total exit latency along the path fits what the endpoint accepts.
- **LTR (Latency Tolerance Reporting):** the device tells the platform how much latency it can take right now, so the platform can choose deeper states when the device is idle.

## Linux

```bash
cat /sys/module/pcie_aspm/parameters/policy   # default performance [powersave] powersupersave
lspci -vv -s 02:00.0 | grep -E 'ASPM|L1Sub'
```

```c
/* In a driver, for a device with broken ASPM: */
pci_disable_link_state(pdev, PCIE_LINK_STATE_L0S | PCIE_LINK_STATE_L1);
```

Runtime PM (`pm_runtime_*`) moves idle devices to D3hot or D3cold. On resume, the PCI core restores config space; the driver restores its own device state.

## Why enabling ASPM causes bugs

- **Exit latency longer than the device really tolerates**: FIFOs overflow, audio/video glitches, dropped packets.
- **L1.2 entry/exit errata** on device or root port: completion timeouts, the device "falls off the bus", reads return `0xFFFFFFFF`.
- Firmware that doesn't wire **CLKREQ#** but advertises substates anyway.

The first debugging step is to boot with `pcie_aspm=off` (or set policy to `performance`) and see if the problem goes away.

## Common mistakes

- Mixing up D-states (device) and L-states (link). D3hot implies L1; L1 does not imply D3.
- Thinking L0s and L1 are entered by software. With ASPM the hardware decides; software only enables it.
- Forgetting state is lost in D3cold. The driver must reprogram the device on resume.

## Follow-up questions

- [What does the LTSSM do when leaving L1?](/interview/pcie-ltssm/)
- [Why do reads return 0xFFFFFFFF after a device drops off the bus?](/interview/pcie-aer-error-handling/)
- What is PME and how does a device in D3 wake the system?
