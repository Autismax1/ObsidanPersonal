---
tags:
  - brotato/tip
  - brotato/tip/evolution
topic: evolution
applies_to:
  - mutation
  - Tumor
verified: code
impact: build
added: 2026-11-30
---
# Small effects copy at full value

[[Brotato]] › [[Tips]]

> [!tip]
> Tumor copies round **up**. An effect worth `+1` copies as `+1` at any evolution, so at low evolution small effects lose the least and big effects the most.

## Why
- A copy is `ceil(value × scale)`, with scale `0.1` to `1.0` from evolution ([[Mutation#Copy strength]], `dlc_2_data.gd` `_scale_copied_effect`).
- Share of the source value kept:

| Source value | \|evo\| 5 | \|evo\| 10 | \|evo\| 26 | \|evo\| 52 | \|evo\| 130 |
|---|---|---|---|---|---|
| 1 | 100% | 100% | 100% | 100% | 100% |
| 2 | 50% | 50% | 100% | 100% | 100% |
| 3 | 33% | 67% | 67% | 100% | 100% |
| 5 | 40% | 40% | 60% | 80% | 100% |
| 15 | 33% | 40% | 53% | 73% | 100% |

- Effects with a "per X" condition (e.g. `+1` stat per X materials) copy the `+1` unchanged, at any evolution.

## Good with
- [[Mutation runs - only buy useful items]]: items with many small positive effects give more full-value copies
- Early mutation, before evolution is high: [[Early mutation for Nightmare]]

## Bad with
- Hoping for big effects at low evolution: `+15` copies as `+5` at evolution 5
