---
tags:
  - oaken/items
---
# Oaken Stars and Merging

[[Oaken Tower]] › Items › Stars and Merging · related: [[Oaken Items]], [[Oaken Family Weighting]], [[Oaken Potions]]

> [!summary] At a glance
> - Items have **0★ to 3★** (the `triple` value). Each star **doubles** the item's stats and price: `×1 → ×2 → ×4 → ×8` of the base value.
> - **3** copies of the same 0★ item merge into a 1★. **2** copies of the same 1★ item merge into a 2★.
> - Two 2★ items **only** merge into a 3★ with the **Merge** perk (once per run, from day 7). Otherwise a 3★ comes from **Crownforge Brew**.
> - Bonuses already on the copies (vials, buffs) are **kept**: they are added on top of the doubled base.
> - A merge spawns a **Triple Chest**: Rare at level 1–2, Epic at level 3–4, Legendary at level 5+.

^glance

%% col-start %%
%% col-break:50,b:blue-soft,sb:1,bc:blue %%
**Doubles per star**
Damage, Crit, Poison, Burn, Shield, Bleed, Heal, Multicast, Shock, Slow, Price
%% col-break:50,b:secondary,sb:1,bc:gray %%
**Not scaled**
Cooldown (lowest of the copies), Charges and Lifesteal (highest of the copies), Iron (highest), Wax (sum), Haste (not touched by a merge)
%% col-end %%

## Formula
`Orig` is the value from the item's Create event (the base value shown in each item note). When copies merge into star `n`:

```
bonus(copy)  = stat(copy) − Orig · 2^star(copy)
stat(new)    = Orig · 2^n + Σ bonus(copy)          (same for price)
cooldown     = min(cooldown of the copies)
charges      = max(charges of the copies)          (iron and lifesteal too)
wax          = Σ wax of the copies
types        = types added by essences (extraTypes) are carried over
```

Example: three 0★ [[Oaken Air Blast|Air Blasts]] (`30` damage, `45` price), one with a Damage Vial (`+3`):
`damage = 30 · 2 + 3 = 63`, `price = 45 · 2 = 90`.

| Stars | Base stats | How to get it |
|---|---|---|
| 0★ | `×1` | bought or found |
| 1★ | `×2` | 3 × 0★ of the same item, or Starlight Potion on a 0★ |
| 2★ | `×4` | 2 × 1★ of the same item |
| 3★ | `×8` | Crownforge Brew on a 2★, or 2 × 2★ with the Merge perk |

## Rules for a merge
- Only copies of the **same item** (same object), with the **same star** and on the **same team** count.
- The merged item ends up in the slot of one of the copies; the other copies are removed.
- The effect text changes with the star: each item note lists all four (`text` = 0★, `tripleText` = 1★, `quadText` = 2★, `pentaText` = 3★). Holding Shift in the tooltip previews them.
- **Merge perk** (perk 21): "two 2-Star items combine into a 3-Star item. Only works once and from day 7+". The code checks the perk, that it hasn't been used (`one_triple`) and `day ≥ 7`; after a 3★ merge it is marked as used.

## Potions that add stars
| Potion | Needs | Stats | Price |
|---|---|---|---|
| Starlight Potion | a 0★ item | `+Orig` each (→ `×2`) | `×2` |
| Crownforge Brew | a 2★ item | `+4·Orig` each (→ `×8`) | `×2` |

- After a Starlight Potion the game runs the merge check again, so the new 1★ can merge right away with another 1★.
- Crownforge Brew has extras for three items: Goblet (`goldLeft 15`, `incomeLeft 4`), Brass Knife and Moon Knife (gain XP).
- Both also come from [[Oaken Lucky Rerolls]]: Crownforge Brew is roll 18 (forced on `3%` of lucky rolls from day 12), Starlight Potion is roll 27.

## Triple Chest
`scr_merge` spawns `obj_tripleChest` when it is called with its reward argument (Starlight Potion does; other callers not checked) and sets the chest's rarity from your level at that moment:

| Level | Chest |
|---|---|
| 1–2 | Rare |
| 3–4 | Epic |
| 5+ | Legendary |

## Family weighting
- For [[Oaken Family Weighting]] an item at **1★ or more** counts `3` units per type, a 0★ item `1`. A 2★ or 3★ item still counts `3`.

## Duos
- `scr_gainTripleStats` (used only when syncing a partner's items in Duos) gives `+Orig` at 1★, sets `Orig·3` at 2★ and adds `7·Orig` at 3★. That is a different curve from solo (`×4` at 2★). Not checked in a run.

> [!info] Source
> `scr_merge`, `obj_starlightPotion` Mouse 56, `obj_crownforgeBrew` Mouse 56, `setOriginalValues` (in `obj_itemParent` Create), `obj_itemParent` Draw GUI (text per star), `__owned_type_units_from_inventory`, `scr_gainTripleStats`. Decompiled with Ghidra 12.2 through REA. Checked in the code only. See [[About Oaken Tower]].
