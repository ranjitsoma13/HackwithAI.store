---
slug: kv-cache
hook: What is the KV cache?
points:
- Every new token looks back at the keys and values of all earlier tokens
- Recomputing them each step is wasteful, so they're stored in GPU memory
- Cheap compute per token, but memory grows with context × layers × users
- At 128K context, one request can need ~40 GB of KV cache
visual: table 1
formula: KV per token = 2 × layers × kv_heads × head_dim × bytes
formula_note: 80 layers · 8 KV heads · FP16 → ~320 KB per token
say_formula: Per token, it's 2, times layers, times KV heads, times head size, times bytes. About 320 kilobytes.
---
Script for the short video made by _tools/make_video.py. Points should be one line each,
short enough to read in about 4 seconds. "visual: table N" shows the Nth table from the
question page; "visual: code N" shows the Nth code block.
Optional say_hook / say_points / say_visual / say_formula / say_end change what the voiceover
says without changing the text on screen.
