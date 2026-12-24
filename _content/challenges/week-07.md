---
week: 7
title: FreeRTOS ADC interrupt - why does the scheduler crash after hours?
topic: RTOS
date: 2026-12-25
description: Predict the Bug #7 - a FreeRTOS ADC interrupt runs fine on the bench, but in the field the kernel's lists get corrupted after hours. Find the priority bug and the fix.
A: Priority 2 is more urgent than configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY (5), so kernel critical sections don't mask the ADC interrupt and it can change the queue and task lists while the kernel is halfway through updating them
B: xQueueSendFromISR() stores a pointer to sample, a local variable that no longer exists by the time the task reads the queue
C: portYIELD_FROM_ISR() switches to the woken task in the middle of the ADC interrupt, so the interrupt's stack frame gets mixed up with the task's stack
D: When the queue is full, xQueueSendFromISR() blocks inside the interrupt and stalls the scheduler, so the ISR must check the queue with uxQueueMessagesWaitingFromISR() first
correct: A
verdict: On Cortex-M, FreeRTOS critical sections only mask interrupts with a priority number of 5 or higher, by writing BASEPRI. The ADC interrupt runs at 2, so it can fire inside a critical section and modify the queue and the kernel's lists while they are half-updated. Any interrupt that calls a FromISR function needs a priority number between 5 and 15.
---

```c
#include <stdint.h>
#include "FreeRTOS.h"
#include "queue.h"
#include "board.h"   /* CMSIS device header, ADC registers */

/* Cortex-M4, 4 NVIC priority bits. From FreeRTOSConfig.h:
 *   configLIBRARY_LOWEST_INTERRUPT_PRIORITY       15
 *   configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY   5
 * A task blocks in xQueueReceive(sample_q, ...) and filters the samples. */

static QueueHandle_t sample_q;

void adc_init(void)
{
    sample_q = xQueueCreate(32, sizeof(uint16_t));
    ADC1->CR |= ADC_CR_EOCIE;
    NVIC_SetPriority(ADC1_IRQn, 2);
    NVIC_EnableIRQ(ADC1_IRQn);
}

void ADC1_IRQHandler(void)
{
    BaseType_t woken = pdFALSE;
    uint16_t sample = ADC1->DR;   /* reading DR clears the EOC flag */

    xQueueSendFromISR(sample_q, &sample, &woken);
    portYIELD_FROM_ISR(woken);
}
```

<!-- answer -->

## What goes wrong

On Cortex-M a **lower priority number means a more urgent interrupt**. `NVIC_SetPriority(ADC1_IRQn, 2)` makes the ADC interrupt more urgent than anything at 3 to 15.

The FreeRTOS Cortex-M3/M4 ports don't disable all interrupts in a critical section. `taskENTER_CRITICAL()` in a task, and the mask that every `...FromISR()` function takes internally, write `configMAX_SYSCALL_INTERRUPT_PRIORITY` into the BASEPRI register. With 4 priority bits that is `5 << 4 = 0x50`, and BASEPRI then blocks every interrupt whose priority number is **5 or higher**. Interrupts at 0 to 4 are never delayed by the kernel. That is on purpose: it lets you have interrupts with no RTOS-added latency. The price is the rule in the FreeRTOS documentation: an interrupt above that level must not call any FreeRTOS function, `FromISR` versions included.

The ADC handler breaks that rule. Now follow what can happen:

1. The filter task calls `xQueueReceive()`. Inside, the kernel enters a critical section to take an item out of the queue: it copies the data, decrements the queue's item count, and may move tasks between the queue's event lists and the ready list.
2. Halfway through, a conversion completes. BASEPRI is at 0x50, the ADC interrupt is at 0x20, so it is not masked and preempts the kernel.
3. `xQueueSendFromISR()` changes the same queue: it copies the sample in, increments the item count with a plain read-modify-write, and may move the filter task from the queue's waiting list to the ready list.
4. The interrupt returns and the kernel finishes its update using values it read before the interrupt. The item count is now off by one, or a list node points at something that was just moved.

The same applies to any other interrupt at priority 5 to 15 that is in the middle of its own `FromISR` call, or to the tick interrupt updating the delayed-task lists.

What you see depends on which structure got hit: a queue that reports items it doesn't have, a task that is never woken again, or a hard fault inside `vListInsert()` or `uxListRemove()` hours later, in code that has nothing to do with the ADC. A comment inside `vListInsert()` in the FreeRTOS source lists an interrupt with a wrong priority as one of the most common causes of a hang in that function.

Why it passes bench testing: the window is a handful of instructions inside a critical section, and the interrupt has to land in exactly that window. On the bench the ADC is triggered at a low rate, few other tasks or interrupts are running and test runs are short. In the field, with a faster sample rate, more traffic and days of uptime, it eventually lines up.

## The fix

Put the interrupt at or below the syscall level, i.e. a priority number from 5 to 15:

```c
void adc_init(void)
{
    sample_q = xQueueCreate(32, sizeof(uint16_t));
    ADC1->CR |= ADC_CR_EOCIE;
    NVIC_SetPriority(ADC1_IRQn, configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY);   /* 5 */
    NVIC_EnableIRQ(ADC1_IRQn);
}
```

Note the two versions of the constant: `NVIC_SetPriority()` takes the unshifted number (5) and shifts it into the top bits itself, so use the `configLIBRARY_...` value here. `configMAX_SYSCALL_INTERRUPT_PRIORITY` is the shifted value (0x50) that goes into BASEPRI.

If the ADC really needs priority 2, for example because a control loop can't tolerate the kernel's critical sections, keep it at 2 but don't touch FreeRTOS from it. Write the sample into a ring buffer that only this interrupt writes and only one consumer reads, and then set pending a lower-priority interrupt (for example an unused peripheral IRQ at 6) with `NVIC_SetPendingIRQ()`. That second handler can call `xQueueSendFromISR()` or `vTaskNotifyGiveFromISR()` safely.

## How you'd catch it before shipping

- Define `configASSERT()`, at least in test builds. The Cortex-M3/M4 ports then check the current interrupt's priority on each `FromISR` call (`vPortValidateInterruptPriority()`) and stop at the assert the first time the ADC handler runs, instead of corrupting memory hours later.
- Set every interrupt priority explicitly in one table. All configurable interrupts reset to priority 0, the most urgent level, so an interrupt you forgot to configure is above the syscall level by default.
- With the STM32 HAL or other vendor code that uses priority grouping, use all priority bits for preemption priority (no sub-priority). The FreeRTOS port assert checks this too.

## Why not the other options?

- **B.** FreeRTOS queues copy by value. `xQueueSendFromISR()` copies `sizeof(uint16_t)` bytes from `&sample` into the queue's own storage before it returns, so it doesn't matter that `sample` goes away when the handler exits.
- **C.** On Cortex-M, `portYIELD_FROM_ISR()` only sets the PendSV exception pending, and only when `woken` is `pdTRUE`. PendSV runs at the lowest priority, so the actual context switch happens after the ADC handler (and any other active interrupt) has returned.
- **D.** `FromISR` functions never block. If the queue is full, `xQueueSendFromISR()` returns `errQUEUE_FULL` straight away and the sample is dropped. Checking the return value to count overruns is a good idea, but a dropped sample doesn't corrupt anything.

More on this: [What contributes to interrupt latency, and how do you measure and reduce it?](/interview/interrupt-latency/)
