---
tags:
  - brotato/tip
  - brotato/tip/shopping
topic: shopping
applies_to:
  - weapons
  - recycling
  - Recycling Machine
  - Entrepreneur
verified: tested
impact: core
added: 2026-11-25
---
# Weapon price from recycle value

[[Brotato]] › [[Tips]]

> [!tip]
> A weapon's current shop price is **4 × its recycle value, plus 0 to 3**. Look at the recycle value of a copy you own (same weapon, same tier) to know what it costs in the shop right now.

## Why
- Recycling pays `25%` of the weapon's current price, rounded down ([[Prices and Rerolls#Recycling]]): `recycle = int(price × 0.25)`. The dropped `.25`, `.5` or `.75` makes the shop price `4 × recycle` to `4 × recycle + 3`. It's exact only when the price divides by 4, e.g. price `103` shows recycle `25` (`4 × 25 = 100`).
- Both values grow with the wave and your items price %, so the rule holds all run.
- Use it before rerolling: you know whether you can afford the weapon if the reroll offers it.

## With recycling gains
Recycling pays `25% + recycling gains`, capped at `100%` of the price (`item_service.gd` `get_recycling_value`). Shop price = recycle value ÷ that share, rounded down by up to the spread.

| Recycling gains | Source | Shop price ≈ recycle × | Spread |
|---|---|---|---|
| `0%` | – | `4` | `+0 to 3` |
| `25%` | [[Entrepreneur]] | `2` | `+0 to 1` |
| `35%` | [[Recycling Machine]] | `1.67` | `+0 to 1` |
| `60%` | both | `1.18` | `+0 to 1` |
| `74%` | cursed Recycling Machine, best roll | `1.01` | `+0 to 1` |
| `75%`+ | e.g. cursed Recycling Machine + Entrepreneur | `1` | exact: recycling returns the full price |

- Recycling gains also lower the dismantle price ([[Prices and Rerolls#Dismantle (Primal Dread)]]).

## Good with
- Weapons you already own
- Items, if a mod that lets you recycle items is installed and working

## Bad with
- Recycling gains % ([[Entrepreneur]], [[Recycling Machine]]): the ×4 no longer fits, see the table below.
- Locked shop items: they keep the price of the wave they appeared in, so they cost less than this ([[Curse#Why low curses show up late]]).
- Endless mode: past the last wave, the recycle value ignores your items price % and the endless price factor `×(1 + f/5)`. Shop price is then about `4 × (1 + f/5) ×` recycle value: `×4.9` at wave 30, `×9` at wave 40, `×23` at wave 50 ([[Endless]]).
