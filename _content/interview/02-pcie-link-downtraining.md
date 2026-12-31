---
title: A PCIe link trains at Gen1 x1 instead of Gen3 x4. How do you debug it?
slug: pcie-link-downtraining
topic: PCIe & DMA
level: Senior
description: Step-by-step approach to debugging PCIe link downtraining - reading LnkCap, LnkSta and LnkCtl2 with lspci, checking both ends, AER errors, equalization and signal integrity.
answer: Compare what both ends can do (LnkCap) with what they negotiated (LnkSta), check the upstream port and any target-speed limit (LnkCtl2), then look for signal integrity evidence such as correctable AER errors and failed Gen3 equalization. Retrain the link to see whether it is stable or intermittent.
field_note:
---

## What the interviewer is testing

Whether you debug from evidence or start swapping boards. A good answer is a method: **measure, compare both ends, narrow down to configuration vs physical layer.**

## Step 1: confirm what was negotiated and what is possible

```bash
sudo lspci -vvv -s 01:00.0 | grep -E 'LnkCap|LnkSta|LnkCtl2'
# LnkCap: Port #0, Speed 8GT/s, Width x4 ...
# LnkSta: Speed 2.5GT/s (downgraded), Width x1 (downgraded)
cat /sys/bus/pci/devices/0000:01:00.0/current_link_speed
cat /sys/bus/pci/devices/0000:01:00.0/max_link_speed
dmesg | grep -i 'limited by'
```

The kernel often prints a line like *"available PCIe bandwidth, limited by 2.5 GT/s PCIe x1 link at 0000:00:1c.0"*. That message names the **port where the bottleneck is**, which may not be your device.

## Step 2: check the other end

A link runs at the lowest common speed and width of **both** ports. Find the upstream bridge (`lspci -t`) and read its `LnkCap` too. Common configuration causes:

- The root port or switch port only supports Gen1/Gen2 or x1.
- An x16 slot that is wired as x4 (or x1) electrically.
- Lane bifurcation set wrong in BIOS/firmware.
- `LnkCtl2` **Target Link Speed** limited to 2.5GT/s by firmware or a driver.
- On an SoC: the controller's device tree sets `max-link-speed` or `num-lanes` lower than the hardware supports.

## Step 3: look for physical-layer evidence

If configuration allows Gen3 x4 but the link still drops, suspect signal integrity or reference clock:

- **AER correctable errors** on either end: Receiver Error, Bad TLP, Bad DLLP, Replay Timer Timeout. A steady stream of these points at the channel.
- **Gen3 equalization**: `LnkSta2` shows `EqualizationComplete`, `Phase1/2/3` status bits. Failed equalization usually falls back to Gen2 or Gen1.
- **Width reduced but speed fine**: one or more lanes failed to train. Think lane swap/polarity issues, a damaged lane, or a connector problem.
- Reference clock: missing spread-spectrum agreement, wrong clock mode (common vs separate refclk), or a noisy clock.

## Step 4: retrain and observe

Setting the **Retrain Link** bit (bit 5 of Link Control) on the downstream port of the upstream bridge forces a new training sequence:

```bash
# on the upstream port, e.g. 00:1c.0
sudo setpci -s 00:1c.0 CAP_EXP+10.w=0020:0020
sudo lspci -vvv -s 01:00.0 | grep LnkSta
```

Comes up at full speed after retrain? Then the first training probably happened before the endpoint was ready (reset timing, power sequencing, PERST# deasserted too early). Drops again under load? That is signal integrity.

## Common mistakes

- Only reading the endpoint, never the upstream port.
- Confusing `LnkCap` (capability) with `LnkSta` (current state).
- Blaming the driver: link training happens in hardware before the driver loads.
- Disabling ASPM and calling it fixed without knowing why.

## Follow-up questions

- [What is LTSSM and which states would you expect to see on a protocol analyzer here?](/interview/pcie-ltssm/)
- Why does Gen3 need equalization when Gen1 and Gen2 did not? (8b/10b vs 128b/130b, higher frequency loss.)
- How would you check PERST# timing relative to power and refclk?
- [What are lane bifurcation and lane reversal?](/interview/pcie-bifurcation-lane-reversal/)
- [When do you need a retimer instead of a redriver?](/interview/pcie-retimer-vs-redriver/)
