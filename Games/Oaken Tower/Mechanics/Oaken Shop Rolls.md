---
tags:
  - oaken/shop
---
# Oaken Shop Rolls

[[Oaken Tower]] › Shop › Shop Rolls · related: [[Oaken Family Weighting]], [[Oaken Lucky Rerolls]]

> [!summary] At a glance
> - Every shop slot rolls `1–100` once and picks a **rarity** from your **level**.
> - Legendaries start at level `3` (`1%`). From level `7` the odds stop changing: `20 / 30 / 30 / 20`.
> - **Level 1:** the item is picked evenly from that rarity. **Level 2+:** matching item types are favoured, see [[Oaken Family Weighting]].
> - Luck does **not** change rarity. Luck only feeds [[Oaken Lucky Rerolls]].

^glance

## Rarity per level
`roll = irandom_range(1, 100)`, then common if `roll ≤ C`, rare if `roll ≤ C + R`, epic if `roll ≤ C + R + E`, else legendary.

| Level | Common | Rare | Epic | Legendary |
|---|---|---|---|---|
| 1 | 75% | 25% | 0% | 0% |
| 2 | 65% | 30% | 5% | 0% |
| 3 | 54% | 35% | 10% | 1% |
| 4 | 50% | 30% | 15% | 5% |
| 5 | 40% | 30% | 20% | 10% |
| 6 | 30% | 30% | 25% | 15% |
| 7+ | 20% | 30% | 30% | 20% |

- "Level" is the `level` stat (XP level). Anything that gives XP ([[Oaken Encounters|Elder]], training) moves you down this table.

## One slot, step by step
1. Copy and shuffle the four rarity pools (`itemsCommon`, `itemsRare`, `itemsEpic`, `itemsLegendary`).
2. Roll the rarity (table above).
3. Pick the item from that rarity's pool:
   - level `1`: `irandom(size − 1)`, every item equal.
   - level `2+`: weighted pick, see [[Oaken Family Weighting]].
4. Special swaps after the pick:
   - **Trick or Treat** ([[Oaken Encounters|Mr. Spook]]): `1` in `11` per slot becomes a candy.
   - **Presents** ([[Oaken Encounters|Nicholas]]): `1` in `14` per slot becomes a present.

## Pools
- The pools hold the items of the base (typeless) set plus the **packs** in play this run (Arcane, Crystal, Dark, Elven, Flame, Frosty, Holy, Moon, Storm, Witch, Dragon, Goblin, Fairy, Vampire). They are rebuilt by `scr_refresh_enabled_items` when packs change.
- Every item with its rarity and types: [[Oaken Items]]; which item is in which pool: [[Oaken Items#Shop pools]]. Each pack pool has `8`–`9` items; the base pool has `45` (`58` in Duos, which adds the King's items, Shards and a few more).
- An item's pack type and its pool can differ: 8 items sit in two pack pools (for example Diamond Axe in Crystal and Storm).
- Each item is in its rarity pool once, so without [[Oaken Family Weighting]] all items of a rarity are equally likely.
- Shop size: `7` slots, `8` with the Stock perk ([[Oaken Perks and Odds]]).
- Frozen items stay in their slot through rerolls. The code does not add frozen items to the weighting (only items you own count), so a Deep Freeze item is "likelier to appear" only because it stays.
