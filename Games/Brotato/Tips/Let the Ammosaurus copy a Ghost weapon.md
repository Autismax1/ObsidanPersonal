---
tags:
  - brotato/tip
  - brotato/tip/stats
topic: stats
applies_to:
  - Ammosaurus
  - Ghost weapons
verified: code
impact: niche
added: 2026-11-30
---
# Let the Ammosaurus copy a Ghost weapon

[[Brotato]] › [[Tips]]

> [!tip]
> When the [[Ammosaurus]] copies a [[Ghost Axe]], [[Ghost Flint]] or [[Ghost Scepter]], every 20 kills **by the Ammosaurus** give **you** the weapon's `+1` stat, on top of your own Ghost weapon's gains.

## Why
- The Ammosaurus copies your best weapon as a real weapon with all its effects (`ammosaurus.gd` `_equip`). The copy counts its own kills and adds the stat to its owner (`weapon.gd`).
- Best weapon = highest tier, then highest DPS. The Ghost weapon has to be your highest-tier weapon for the Ammosaurus to copy it.
- Counters reset every wave, for your weapons and the copy alike.
- What the extra stat does for the pet: pets use your % Damage and crit chance, so Ghost Axe gains also make the Ammosaurus stronger. Attack speed never changes pets ([[Structures and Pets]]), and Max HP only helps you.
- The copy doesn't count for the [[Weapon Classes#Ethereal|Ethereal]] set bonus, and its kills don't advance your own weapons' counters.

## Good with
- [[Dino Egg]]: hatches into the Ammosaurus
- Tier IV Ghost weapons, so the copy stays on them

## Bad with
- Higher-tier non-Ghost weapons: the Ammosaurus copies those instead
- [[Scythe]] as the best weapon: the copy gets none of the Scythe's own-HP-loss bonus, both effects only work for you
