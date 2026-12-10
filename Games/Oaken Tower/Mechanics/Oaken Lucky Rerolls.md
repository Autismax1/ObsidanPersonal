---
tags:
  - oaken/shop
---
# Oaken Lucky Rerolls

[[Oaken Tower]] › Shop › Lucky Rerolls · related: [[Oaken Shop Rolls]]

> [!summary] At a glance
> - Each reroll is **lucky** if `irandom(99) < luck`, so `luck` is a straight percent chance.
> - Guaranteed lucky rerolls (Bishop, King Midas) make the next rerolls lucky. One is used up on every reroll while you have them, even when the luck roll already hit.
> - Luck changes **only** lucky rerolls. It never changes item rarity or [[Oaken Family Weighting]].

^glance

## Luck sources
- Lucky perk: `+2%` on day 3 and day 8 ([[Oaken Perks and Odds]]).
- Carmen: `+15%`. King Midas "Lucky Blessing": `+10%` and `3` guaranteed lucky rerolls. Bishop "Benediction": `3` guaranteed lucky rerolls. See [[Oaken Encounters]].
- Potions and items with luck in their name (Luck Tonic, Liquid Luck, Lucky Clover) also add luck. Their values were not read.

## Which lucky roll you get
After a lucky reroll, one more roll `r = irandom(99)` picks a group, and one roll is taken from that shuffled group:

| r | Group | Rolls (number = `lucky_rolls.rollN` text) |
|---|---|---|
| `0–24` (25%) | rare group | 8 Forged Blade · 12 treasure vault · 14 Phantom Brew · 15 cursed item · 18 Crownforge Brew · 20 "You've been good this year" · 22 Potion of Appearence · 25 Carmen's Shop |
| `25–59` (35%) | middle group | 3 only legendary · 4 only orbs · 6 three free items · 7 only potions · 9 only spellbooks · 10 tailored build · 11 only amulets · 16 only essences · 27 Starlight Potion · 34 Pandora's Box · 35 Card Shop |
| `60–99` (40%) | common group | 1 all on sale · 2 only items you own · 5 one random item · 13 Mirror Elixir · 17 Chronomancer's shop · 19 Trick or treat · 21 Mimic Rod · 23 Charged Shop · 24 Electric Shop · 29 +1 Multicast · 30 +5 Burn · 31 +5 Poison · 32 +25 Heal · 33 +2 Bleed |

Overrides, checked in this order after the group pick:
- **Before day 8**: the group is ignored and the roll comes from a fixed early list instead (rolls 1, 2, 4, 5, 6, 7, 12, 13, 14, 16, 17, 18, 19, 21, 22, 23, 24, 27, 29, 30, 31, 32, 33, 34, 35). No legendary-only shop (3), no Forged Blade (8), no tailored build (10), no amulet shop (11), no cursed item (15), no Carmen's Shop (25).
- **Day 12+**: `3%` chance to force roll 18 (Crownforge Brew).
- Every lucky reroll: `1` in `1000` becomes roll 100 ("The Shopkeeper tries to scam you").
- Dragon's Hoard (roll 28) is not in any group; it comes from Drakk'Zar's "Dragon's Hoard" choice.

> [!info] Source
> `obj_reroll` User Event 0. Checked in the code only. See [[About Oaken Tower]].
