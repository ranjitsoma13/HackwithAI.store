---
title: What will this C code print? Integer promotion and signed/unsigned pitfalls
slug: integer-promotion-pitfalls
topic: Embedded C
level: Mid
description: C integer promotion traps that show up in embedded interviews - uint8_t arithmetic, bitwise NOT on small types, signed vs unsigned comparisons, shift overflow and uint16_t multiplication.
answer: Before arithmetic, C promotes types narrower than int (char, short, uint8_t, uint16_t) to int, then applies the usual arithmetic conversions. That is why ~x on a uint8_t is not 8 bits wide, why -1 < 1u is false, and why multiplying two uint16_t values can overflow a signed int.
field_note:
---

These snippets assume a typical platform where `int` is 32 bits. Interviewers love them because they look trivial.

## 1. Bitwise NOT on a small type

```c
uint8_t x = 0x0F;
if (~x == 0xF0) puts("equal"); else puts("not equal");
```

**Prints "not equal".** `x` is promoted to `int` before `~`, so `~x` is `0xFFFFFFF0`. Fix: `(uint8_t)~x == 0xF0`.

## 2. Small types don't wrap where you expect

```c
uint8_t a = 200, b = 100;
if (a + b > 255) puts("overflow?");
uint8_t c = a + b;
```

**Prints "overflow?"**: `a + b` is the `int` 300. Only the assignment to `c` truncates, giving 44. Checksums and ring-buffer index math depend on exactly where truncation happens.

## 3. Signed vs unsigned comparison

```c
int i = -1;
unsigned int u = 1;
if (i < u) puts("less"); else puts("greater or equal");
```

**Prints "greater or equal".** `i` is converted to `unsigned int`, becoming `0xFFFFFFFF`. The same bug appears as `for (int i = 0; i < len - 1; i++)` with `size_t len = 0`: `len - 1` wraps to a huge number.

## 4. Multiplying two uint16_t values

```c
uint16_t a = 65535, b = 65535;
uint32_t r = a * b;
```

**Undefined behavior.** Both operands promote to signed `int`, and 4,294,836,225 overflows it. Fix: `(uint32_t)a * b`.

## 5. Shifting into the sign bit

```c
uint32_t mask = 1 << 31;      /* undefined: 1 is a signed int */
uint32_t ok   = 1u << 31;     /* fine */
uint64_t big  = 1u << 40;     /* still wrong: shift >= width of unsigned int */
uint64_t good = 1ull << 40;
```

## 6. char signedness

```c
char c = 0xFF;
if (c == 0xFF) puts("match");
```

**Implementation-defined.** On x86 `char` is signed, so `c` is -1 and the comparison is false. On ARM Linux `char` is unsigned and it matches. Use `uint8_t` for bytes.

## How to protect yourself

- Use fixed-width unsigned types for registers and byte data.
- Cast to the wide type **before** the arithmetic, not after.
- Compile with `-Wall -Wextra -Wconversion -Wsign-compare`, and use a sanitizer (`-fsanitize=undefined`) in unit tests.
- Follow MISRA C's essential type rules, which exist largely because of these traps.

## Follow-up questions

- What are the "usual arithmetic conversions"?
- Is unsigned overflow undefined? (No, it wraps modulo 2^N. Signed overflow is undefined.)
- Why might the compiler delete an overflow check like `if (x + 1 < x)` on a signed `x`?
