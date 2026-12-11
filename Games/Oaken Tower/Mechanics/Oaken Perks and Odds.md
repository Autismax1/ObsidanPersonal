---
tags:
  - oaken/perks
---
# Oaken Perks and Odds

[[Oaken Tower]] › Run › Perks and Odds · related: [[Oaken Shop Rolls]], [[Oaken Family Weighting]] · all perks with pictures: [[Oaken Perks]]

> [!summary] At a glance
> - **No perk raises the drop chance of an item, a weapon or a rarity directly.** The rarity table only reads your level, and the weighting only reads the items you own.
> - Perks change the odds in three indirect ways:
>   1. **Starting items** count as owned types, so they push [[Oaken Family Weighting]] towards their families from level 2.
>   2. **Shop size**: Stock gives `8` slots instead of `7`, so more rolls per shop.
>   3. **Luck**: Lucky adds luck, which only affects [[Oaken Lucky Rerolls]].

^glance

## Perks with an effect on odds
| Perk | Effect on odds |
|---|---|
| Lucky | `+2%` luck on day 3 and day 8 → lucky reroll chance only |
| Stock | `8` shop slots → one more roll per shop, same odds per slot |
| Gathering | `3` encounter options instead of `2` ([[Oaken Encounters]]) |
| Treasure | chests hold `4` items instead of `3` |
| One Trick | day 6 and 9: discover an item of your **most owned type** (separate from the shop) |
| Scorch, Toxic, Strike, Darkness, Hex, Melee, Artillery, Archmage, Sugar Rush | start with an item of that family → it counts for [[Oaken Family Weighting]] from level 2 |
| Mass Production | day 3: first 3 shops show `7` copies of one item |
| Flash Sale | prices only |
| Random | picks one of the other perks |

- Slot perks (Burn, Poison, Multicast …) change stats, not what shows up.
- None of the perks touch the `level` stat or the item pools in the code (`scr_initPerk`).

## Raising a family's chance yourself
- Hold `4` units of the type you want (a starred item counts `3`). See [[Oaken Family Weighting#What this means]].
- Level up to change rarity odds. See [[Oaken Shop Rolls#Rarity per level]].

> [!info] Source
> `scr_initPerk`, `obj_itemSpawner`, `obj_reroll`. Perk texts from `locales/en.json`. Checked in the code only. See [[About Oaken Tower]].
