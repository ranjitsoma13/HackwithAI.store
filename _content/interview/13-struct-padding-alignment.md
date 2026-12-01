---
title: What is struct padding, and how do you control it?
slug: struct-padding-alignment
topic: Embedded C
level: Junior
description: C struct padding and alignment explained - why sizeof is bigger than you expect, how to reorder members, when to use __attribute__((packed)), and safe struct layouts for hardware and wire formats.
answer: Compilers insert padding so each member sits at an address that is a multiple of its alignment, and add trailing padding so arrays stay aligned. Reorder members from largest to smallest to save space. Use packed only for external formats, because unaligned access is slow or faults on some CPUs.
field_note:
---

## The classic question

```c
struct a {
        char  c1;     /* offset 0 */
                      /* 3 bytes padding */
        int   i;      /* offset 4 */
        char  c2;     /* offset 8 */
                      /* 3 bytes trailing padding */
};                    /* sizeof == 12 on a typical 32/64-bit ABI */

struct b {
        int   i;      /* offset 0 */
        char  c1;     /* offset 4 */
        char  c2;     /* offset 5 */
                      /* 2 bytes trailing padding */
};                    /* sizeof == 8 */
```

Trailing padding exists so that in `struct a arr[2]`, `arr[1].i` is still 4-byte aligned. The exact numbers depend on the ABI, which is a point worth saying out loud.

## Why alignment exists

Many CPUs load an aligned word in one bus access. A misaligned load may take two accesses, trap to an exception handler for fix-up, or fault outright: Cortex-M0, older ARM cores and some DSPs fault, and even CPUs that allow it don't make it atomic.

## Packed structs

```c
struct __attribute__((packed)) hdr {
        uint8_t  type;
        uint32_t len;     /* offset 1: unaligned */
};
```

Use packed for **external layouts** (protocol headers, file formats) when you can't change the format. Costs:

- The compiler emits byte-by-byte access on CPUs without unaligned support, which is slower.
- Taking a pointer to a packed member (`&h->len`) and dereferencing it elsewhere can fault, because the pointer type claims an alignment it doesn't have. GCC warns with `-Waddress-of-packed-member`.

## Safer layouts for hardware and wire formats

- Use fixed-width types (`uint32_t`, not `int` or `long`).
- Add explicit `reserved` fields so there's no hidden padding.
- Check the layout at compile time:

```c
struct regs {
        uint32_t ctrl;      /* 0x00 */
        uint32_t status;    /* 0x04 */
        uint32_t rsvd[2];   /* 0x08 */
        uint32_t data;      /* 0x10 */
};
_Static_assert(offsetof(struct regs, data) == 0x10, "layout");
_Static_assert(sizeof(struct regs) == 0x14, "size");
```

- Convert endianness explicitly. Padding is only half of portability.

## Follow-up questions

- What does `_Alignof` / `alignas` do?
- Why can `memcmp()` on two structs give false mismatches? (Padding bytes are uninitialized.)
- Is it safe to send a struct over a network with `send(&s, sizeof s)`?
