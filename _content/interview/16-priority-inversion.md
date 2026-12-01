---
title: What is priority inversion, and how do you prevent it?
slug: priority-inversion
topic: RTOS
level: Mid
description: Priority inversion in real-time systems explained - the three-task scenario, the Mars Pathfinder resets, priority inheritance vs priority ceiling, and FreeRTOS mutex vs binary semaphore.
answer: Priority inversion happens when a high-priority task waits on a lock held by a low-priority task, and a medium-priority task preempts the low one, so the high task is delayed by unrelated work for an unbounded time. Prevent it with priority inheritance or priority ceiling mutexes and short critical sections.
field_note:
---

## The three-task scenario

1. **Low** (L) takes mutex M.
2. **High** (H) wakes up, tries to take M, and blocks. That is expected: L will release it soon.
3. **Medium** (M-task) wakes up. It doesn't need the mutex, but it outranks L, so it preempts L.
4. Now H waits for L, which waits for the medium task, for as long as that task runs. **H is effectively running at the lowest priority.**

The inversion in step 2 is bounded and normal. Step 3 makes it **unbounded**, and that is the bug.

## The famous case: Mars Pathfinder (1997)

After landing, Pathfinder kept resetting. A high-priority bus management task shared a mutex-protected information bus with a low-priority meteorological data task. A medium-priority communications task ran long enough to keep the low task from releasing the mutex. A watchdog noticed the bus task hadn't completed and reset the system. VxWorks supported priority inheritance, but it was off for that mutex. Engineers reproduced the bug on a ground replica and enabled inheritance by uploading a patch to the spacecraft.

## Fixes

**Priority inheritance.** When H blocks on M, the holder L temporarily runs at H's priority, so the medium task can't preempt it. When L releases M, it drops back. This is supported by most RTOS mutexes and by Linux rt_mutex and PI futexes (`PTHREAD_PRIO_INHERIT`).

**Priority ceiling (or immediate ceiling) protocol.** Each mutex gets a ceiling equal to the highest priority of any task that uses it. Taking the mutex immediately raises the holder to the ceiling. This also prevents deadlock between tasks sharing ceiling-protected resources, and bounds blocking to one critical section, but you have to know every user of each mutex in advance (`PTHREAD_PRIO_PROTECT`).

**Design fixes**:

- Keep critical sections short.
- Avoid sharing resources across priority levels. Hand data off through queues instead.
- For very short sections, disable preemption or interrupts briefly.

## A detail that catches people out

In FreeRTOS, `xSemaphoreCreateMutex()` gives you priority inheritance, but `xSemaphoreCreateBinary()` does **not**. Using a binary semaphore as a lock reintroduces the bug. Binary semaphores are for signaling (ISR to task), mutexes are for mutual exclusion.

## Follow-up questions

- Does priority inheritance handle nested locks? (Transitive inheritance is needed; some RTOSes only partly support it.)
- How would you detect priority inversion in a running system? (Trace tools like Tracealyzer or SystemView, or ftrace on Linux.)
- Why can't a mutex be given from an ISR?
