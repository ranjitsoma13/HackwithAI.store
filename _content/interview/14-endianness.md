---
title: What is endianness, and how do you write endian-safe code?
slug: endianness
topic: Embedded C
level: Junior
description: Big-endian vs little-endian explained for embedded engineers - detecting byte order, portable byte packing with shifts, htonl, cpu_to_le32 and sparse annotations.
answer: Endianness is the order in which a CPU stores the bytes of a multi-byte value. Little-endian puts the least significant byte first, big-endian the most significant. Write portable code by building values from bytes with shifts, or by converting at the boundary with htonl() or cpu_to_le32(), never by casting a byte buffer to an integer pointer.
field_note:
---

## The definition, with a picture

The 32-bit value `0x12345678` stored at address `0x100`:

| Address | 0x100 | 0x101 | 0x102 | 0x103 |
|---|---|---|---|---|
| Little-endian (x86, most ARM, RISC-V) | 78 | 56 | 34 | 12 |
| Big-endian (network order, some PowerPC, MIPS, older ARM BE) | 12 | 34 | 56 | 78 |

## Where it bites

- **Network protocols** are big-endian ("network byte order").
- **PCI/PCIe registers and descriptors** are little-endian.
- **Sensors on I2C/SPI** often send MSB first.
- **File formats** pick one (PNG big, BMP little).

## Detecting at runtime (and why you rarely should)

```c
static int is_little_endian(void)
{
        const uint16_t x = 1;
        return *(const uint8_t *)&x == 1;
}
```

It works, but endian-portable code shouldn't need to know. Do the conversion in a way that is correct on both.

## The portable way: shifts

```c
uint32_t get_be32(const uint8_t *p)
{
        return ((uint32_t)p[0] << 24) | ((uint32_t)p[1] << 16) |
               ((uint32_t)p[2] << 8)  |  (uint32_t)p[3];
}

void put_le16(uint8_t *p, uint16_t v)
{
        p[0] = v & 0xff;
        p[1] = v >> 8;
}
```

This works on any CPU, has no alignment problems, and compilers turn it into a single load plus byte-swap instruction where possible. Note the casts to `uint32_t` **before** shifting: `p[0] << 24` is done in `int` and is undefined if bit 7 of `p[0]` is set.

## Library helpers

- POSIX: `htonl()`, `ntohl()`, `htons()`, `ntohs()`.
- `<endian.h>`: `htobe32()`, `le32toh()`.
- Linux kernel: `cpu_to_le32()`, `le32_to_cpu()`, `get_unaligned_be32()`, plus typed `__le32` / `__be32` fields that the **sparse** checker uses to catch missing conversions:

```c
struct desc {
        __le64 addr;
        __le32 len;
};
d->len = cpu_to_le32(len);    /* sparse warns if you assign a plain u32 */
```

## Common mistakes

- `uint32_t v = *(uint32_t *)buf;` — wrong byte order on one platform and a possible alignment fault on another.
- Using a union of `uint32_t` and `uint8_t[4]` to swap bytes: it works, but it is still CPU-dependent.
- Converting twice, or forgetting the conversion in only one direction.

## Follow-up questions

- What is bit order, and does endianness affect bitfields? (Bitfield layout is implementation-defined; don't use bitfields for hardware registers.)
- How would you handle a device that is big-endian on a little-endian SoC? (`ioread32be()`, or a `regmap` configured for big-endian.)
