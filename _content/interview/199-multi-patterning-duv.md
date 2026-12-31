---
title: What is multi-patterning, and how did chipmakers print small features with DUV?
slug: multi-patterning-duv
topic: Semiconductors & chipmaking
level: Senior
description: Multi-patterning explained - why 193 nm immersion DUV can't print sub-40 nm pitches in one exposure, litho-etch-litho-etch (LELE) double patterning, self-aligned double and quadruple patterning (SADP, SAQP), cost and overlay challenges, how EUV reduced the number of steps, and why it is used for 7 nm-class chips made without EUV.
answer: Deep ultraviolet (DUV) immersion scanners use 193 nm light and can print lines down to roughly a 76-80 nm pitch in one exposure. To make smaller features, fabs split a dense pattern across multiple exposures or use spacer tricks. Litho-etch-litho-etch prints half the lines, etches, then prints the other half in between. Self-aligned double or quadruple patterning deposits thin spacers on the sides of printed lines and uses them as the final pattern, halving or quartering the pitch. It works, but adds many steps, cost and alignment risk - which is why EUV was adopted.
field_note:
---

## Techniques

| Technique | How | Pitch reduction |
|---|---|---|
| LELE (litho-etch-litho-etch) | Two separate exposures and etches, interleaved | 2x |
| LELELE | Three exposures | 3x |
| SADP (self-aligned double patterning) | Print mandrels, deposit spacers on sidewalls, remove mandrels | 2x |
| SAQP (quadruple) | Repeat the spacer process | 4x |

## Trade-offs

- **Cost**: each extra exposure, deposition and etch adds time and expense.
- **Overlay**: separate exposures must align within a few nanometres.
- **Design rules**: layouts must be split ("coloured") into masks; some shapes become impossible.
- **Cycle time**: more steps mean longer manufacturing time.

## EUV vs multi-patterned DUV

| | DUV multi-patterning | EUV single exposure |
|---|---|---|
| Masks for critical layers | Several per layer | One |
| Process steps | Many | Fewer |
| Tool cost | Lower per tool | Much higher per tool |

TSMC's first-generation 7 nm used DUV multi-patterning; 7 nm+ and 5 nm introduced EUV for critical layers. Even with EUV, the tightest layers at 3 nm and 2 nm still use some EUV multi-patterning, which High-NA aims to reduce.

## Where it still matters

- Fabs without access to EUV tools have produced 7 nm-class chips using DUV multi-patterning, at higher cost and lower yield.
- Memory makers use SAQP extensively for DRAM and NAND.

## Common mistakes

- Thinking EUV eliminated all multi-patterning.
- Assuming small features are impossible without EUV; they're possible but expensive.

## Follow-up questions

- [How does EUV lithography work?](/interview/euv-lithography-asml/)
- [What is High-NA EUV?](/interview/high-na-euv/)
- [3nm vs 5nm](/interview/process-nodes-3nm-5nm/)
