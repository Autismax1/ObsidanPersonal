---
tags:
  - brotato/item
  - brotato/item/tier-3
  - brotato/dlc/primal-dread
tier: 3
price: 90
max: none
item_tags:
  - Pet
dlc: Primal Dread
in_shop: false
---

# Ammosaurus

[[Brotato]] › [[Items]] · **Tier 3** · Primal Dread

> [!info] Not in the shop
> Not sold in the shop or crates. Created by another effect, so it only gets cursed through special effects.

## Effects
| Effect | [[Mutation#Step 3: remove or copy\|Mutation]] ([[Mutation#Copy strength\|copies scaled down]]) |
|---|---|
| Pet: Ammosaurus | copied *(only from scale 0.7, about −58 evolution)* |

## How it works
- **Copies your best weapon:** the highest tier, and among those the highest DPS. Without weapons it uses a tier 1 SMG.
- Moves at **half speed** while holding a ranged weapon.
- A cursed Ammosaurus also curses the weapon copy (at least its own curse level).
- **The copy is a real weapon with the original's effects** (`ammosaurus.gd` `_equip`). Kill effects work with their own counter and give the stat to you: copying a [[Ghost Axe]], [[Ghost Flint]] or [[Ghost Scepter]] adds `+1` % Damage, Attack speed or Max HP every 20 kills **by the Ammosaurus**, on top of your own weapon's count. Its kills don't count toward your weapons' counters.
- The copy doesn't count for weapon class bonuses (e.g. [[Weapon Classes#Ethereal|Ethereal]] dodge).

> [!note] Pet stats
> Pets get your % Damage and Crit chance, but **not your Attack speed** (Improved Tools doesn't help either): their attack cooldowns never change. See [[Structures and Pets]].
