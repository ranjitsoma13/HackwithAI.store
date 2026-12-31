---
title: What is a BMC, and how are servers managed remotely (IPMI, Redfish)?
slug: bmc-and-server-management
topic: Computer hardware
level: Mid
description: Baseboard management controllers explained - the separate always-on microcontroller in servers, out-of-band management (power control, sensors, serial console, virtual media, firmware updates), IPMI vs Redfish, OpenBMC, security risks, and how BMCs are used to operate large fleets and GPU servers.
answer: A baseboard management controller (BMC) is a small independent computer on a server motherboard, usually an Arm SoC with its own network port and firmware. It runs whenever the server has power, even if the main CPUs are off or crashed. Administrators use it to power-cycle the machine, read temperatures, fans and power, view the console, mount installation images and update firmware - all remotely. Older tools speak IPMI; modern fleets use the Redfish REST API, and many hyperscalers run open-source OpenBMC firmware.
field_note:
---

## What a BMC can do

| Function | Example |
|---|---|
| Power control | On, off, reset, power cycle |
| Sensors | CPU/GPU temperatures, fan speeds, voltages, power draw |
| Logs | System event log: memory errors, PSU failures |
| Console | Serial-over-LAN, KVM (remote screen and keyboard) |
| Virtual media | Mount an ISO to install an OS |
| Firmware | Update BIOS, BMC, NIC and GPU firmware |
| Inventory | Report installed CPUs, DIMMs, drives, GPUs |

## IPMI vs Redfish

| | IPMI | Redfish |
|---|---|---|
| Era | 1998 onward | 2015 onward (DMTF) |
| Interface | Binary protocol (`ipmitool`) | REST/JSON over HTTPS |
| Security | Weak by modern standards | TLS, modern auth |
| Extensibility | Limited | Schemas for storage, GPUs, PCIe, power |

```bash
ipmitool -I lanplus -H bmc-host -U admin chassis power status
curl -k -u admin https://bmc-host/redfish/v1/Systems
```

## Vendors and firmware

Dell iDRAC, HPE iLO, Lenovo XClarity, Supermicro IPMI, and OpenBMC (Linux-based open firmware used by Meta, Google, Microsoft and others). Common BMC chips come from ASPEED.

## Security

BMCs have full control of the server, so a compromised BMC is serious. Put BMC ports on an isolated management network, change default passwords, keep firmware patched.

## In GPU clusters

BMCs report GPU temperatures and power, collect hardware error logs, and let operators reboot or reimage nodes automatically when health checks fail.

## Common mistakes

- Exposing BMC interfaces to the internet.
- Forgetting BMC firmware in patch cycles.

## Follow-up questions

- [What hardware goes into a data center server?](/interview/data-center-hardware/)
- [What is a DPU or SmartNIC?](/interview/dpu-smartnic/)
- [What is the Open Compute Project?](/interview/open-compute-project/)
