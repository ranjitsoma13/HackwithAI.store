---
slug: quantization-int8-fp8-fp4
hook: What is model quantization?
points:
- Store model numbers in 8 or 4 bits instead of 16
- A scale per group of values maps the small codes back to real numbers
- Weight-only 4-bit saves memory; FP8 and FP4 also speed up the math
- 8-bit is nearly lossless, but always test 4-bit on real tasks
say_points:
- Store the model's numbers in 8 or 4 bits, instead of 16
- A scale for each group of values maps the small codes back to real numbers
- Weight-only 4-bit saves memory. F P 8 and F P 4 also speed up the math
- 8-bit is nearly lossless. But always test 4-bit on real tasks
visual: table 1
say_visual: The common formats. 16-bit is the baseline. Int 8 and F P 8 use 8 bits. Int 4 and F P 4 use just 4.
formula: real ≈ scale × (code − zero_point)
formula_note: 70B model: ~140 GB in FP16 → ~35 GB in 4-bit
say_formula: Real value equals scale, times code minus zero point. A 70 billion parameter model drops from about 140 gigabytes to 35.
---
Script for the short video made by _tools/make_video.py. See kv-cache.md for the field guide.
