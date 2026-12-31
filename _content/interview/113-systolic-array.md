---
title: What is a systolic array, and why do AI chips use them?
slug: systolic-array
topic: AI & machine learning
level: Senior
description: Systolic arrays explained - a grid of multiply-accumulate cells that pass data to their neighbours each clock, weight-stationary vs output-stationary dataflows, why they cut memory traffic for matrix multiplication, where they appear (TPUs, Tensor Cores, NPUs), and their limits.
answer: A systolic array is a grid of simple processing elements, each doing a multiply-accumulate and passing its inputs to the next element every clock cycle, like blood pumped through the body. For matrix multiplication, each value is read from memory once and then reused by every cell it flows through, so a 128x128 array performs 16,384 multiply-accumulates per cycle while needing only one row and one column of new data per cycle. That huge data reuse is why TPUs, NPUs and other AI accelerators build their matrix engines this way.
field_note:
---

## How it works (weight-stationary example)

```
weights preloaded into the grid (one per cell)

activations ->  [w00]->[w01]->[w02]
  flow right      |       |       |
                [w10]->[w11]->[w12]      partial sums flow down
                  |       |       |
                [w20]->[w21]->[w22]
                  v       v       v
                outputs (accumulated sums)
```

Each cell multiplies the activation passing through by its stored weight, adds the partial sum coming from above, and passes both on. After the pipeline fills, one full row of outputs appears each cycle.

## Dataflows

| Dataflow | What stays in each cell | Good for |
|---|---|---|
| Weight-stationary | Weights | Reusing weights across many inputs (inference) |
| Output-stationary | Partial sums | Long dot products |
| Input-stationary | Activations | Reusing inputs across many filters |

## Why it is efficient

- Data moves only between neighbouring cells: short wires, low energy.
- Memory bandwidth needed grows with the array edge (N), while compute grows with its area (N squared).
- Control is simple: every cell does the same thing every cycle.

## Limits

- Utilisation drops when matrices are small or don't match the array size (padding wastes cells).
- Not efficient for irregular or sparse work without extra hardware.
- Pipeline fill and drain add latency for small batches.

GPU Tensor Cores are smaller matrix engines inside each SM rather than one giant array, which keeps flexibility for general workloads.

## Common mistakes

- Thinking a systolic array is a general processor; it is a fixed dataflow engine for matrix math.
- Ignoring utilisation: peak TOPS assume the array is always full.

## Follow-up questions

- [What is a Google TPU?](/interview/google-tpu-architecture/)
- [What are Tensor Cores?](/interview/tensor-cores/)
- [What is an NPU?](/interview/npu-neural-processing-unit/)
