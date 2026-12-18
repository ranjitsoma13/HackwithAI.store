---
title: GPIO & Interrupt Debugging Pack
slug: gpio-irq
tag: embed
tagname: Embedded
total: 25
samples: 1,7,8,17
description: Free GPIO and interrupt debugging prompts for AI tools: a GPIO that won't change state, an interrupt that never fires, interrupt storms, and ISR vs process-context races.
---

## Context Block (paste first in every chat)

```
You are a senior embedded engineer expert in GPIO, pin control, interrupt
controllers (GIC, NVIC, PLIC, vendor INTCs) and Linux/RTOS interrupt
handling. I am experienced; skip basics.
Rules: reason from my evidence, label guesses, quote register values or
DT properties exactly, and prefer the single most informative next
experiment.
Environment: [Linux kernel version / RTOS / bare-metal], SoC: [name],
board: [name/rev]
```

## 1. GPIO does not change state

```
I set GPIO [line] to [high/low] but the pin does not change (measured at
[test point] with [scope/meter]).
Code or command used: [paste: gpioset / gpiod API / register writes]
Pinmux / DT pinctrl config: [paste]
/sys/kernel/debug/gpio and pinctrl debugfs output: [paste]
Walk the chain in order: pinmux function, direction, output enable,
open-drain/push-pull, drive strength, external load or conflict. Which
link does my evidence fail to prove, and how do I test it?
```

## 2. Interrupt never fires

```
My GPIO interrupt never fires.
Request code (request_irq / devm_request_threaded_irq / HAL init): [paste]
DT interrupts / interrupt-parent / trigger type: [paste]
/proc/interrupts line (count stays at 0): [paste]
Scope: the pin [does/does not] toggle with edges of [timing].
Check: IRQ mapping, trigger type, mask/enable at GPIO block and interrupt
controller, wake/clock gating, and the handler return value. Which check
first?
```

## 3. Interrupt fires continuously (storm)

```
My interrupt fires continuously / the kernel disables it ("nobody cared").
dmesg: [paste]
Handler: [paste]
Trigger type configured: [level-high / level-low / edge]
Explain whether the source is never being cleared, the trigger type is
wrong (level vs edge), or the line is genuinely toggling. Show the fix
in the handler and what to check on the scope.
```

## 4. Race between ISR and process context

```
Here is my driver's shared state and the code paths touching it (ISR,
workqueue, ioctl/read): [paste]
Find every race: unprotected shared data, lock type mismatches
(spin_lock vs spin_lock_irqsave), sleeping in atomic context, and
lost-wakeup patterns. Show the corrected locking.
```

<!-- contents -->

- **GPIO configuration:** GPIO does not change state *(free sample above)*; Translate a schematic net into correct DT / pin config; Active-low confusion; Pin conflict / pinmux claimed by another driver; Voltage levels and pull resistors; Migrating from sysfs GPIO to libgpiod
- **Interrupt setup:** Interrupt never fires *(free sample above)*; Interrupt fires continuously (storm) *(free sample above)*; Level vs edge: choosing the trigger; Shared interrupt line; Threaded IRQ design; Bare-metal / RTOS ISR review
- **Latency & timing:** Measure interrupt latency properly; Latency spikes; CPU affinity and IRQ placement; Missed edges at high frequency
- **Races & concurrency:** Race between ISR and process context *(free sample above)*; Lost wakeup / event dropped; Disabling interrupts correctly
- **Debouncing & noisy inputs:** Design a debounce strategy; Debounce code review; EMI / glitch on interrupt line
- **Power, wake & bring-up:** GPIO wake from suspend; Interrupt lost across suspend/resume; GPIO/IRQ bring-up checklist
