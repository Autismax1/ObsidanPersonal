---
tags:
  - brotato/weapon
  - brotato/weapon/melee
  - brotato/base-game
type: Melee
classes:
  - Ethereal
  - Legendary
lowest_tier: 4
damage_lowest_tier: 150
cooldown_lowest_tier: 0.72
dlc: Base game
---

# Scythe

[[Brotato]] › [[Weapons]] · **Melee** · Base game

> [!info] Weapon
> **Classes** [[Weapon Classes#Ethereal|Ethereal]], [[Weapon Classes#Legendary|Legendary]] · **Tiers** 4–4 · shop odds: [[Weapon Rolls]] · [[Meca|mechanizable]] unless cursed or mutant

## Tier 4
Cursed: worst `+10%` → best `+110%` roll, see [[Curse#Curse strength]]. Each effect rolls on its own.
Meca: worst `+3%` → `+108%` damage after 8 mechanizes, and it keeps growing after that, see [[Meca#Meca power]]. A weapon is cursed **or** meca, never both.

%% col-start %%
%% col-break:33,b:blue-soft,sb:1,bc:blue %%
### Stats per tier
**Tier 4** · price 285
Damage **150**
max: cursed **315** · meca **312**
Scaling 100% Melee damage, 100% Lifesteal
Cooldown 0.72s
Crit 3% ×2
Range 250
Extra Lifesteal 100%
Knockback 2
Accuracy 100%
Other Sweep

**Effects**
**Lose hp per second (+3)**
**On hit (+3)**
%% col-break:33,b:pink-soft,sb:1,bc:pink %%
### Cursed
**Tier 4**
Damage `165 → 315`
Scaling 110% → 210% Melee damage, 110% → 210% Lifesteal
Crit ×2 → ×2.4
Curse stat `+13 → 24`
Lifesteal 110% → 210%

**Effects**
**weapon · Lifesteal** `110% → 210%`
**Lose hp per second (+3) · value** `2 → 1`
**On hit (+3) · value** `4 → 7`
%% col-break:33,b:orange-soft,sb:1,bc:orange %%
### Meca
**Tier 4**
Damage `155 → 312`
Scaling 103% → 208% Melee damage, 103% → 208% Lifesteal
Crit ×2 → ×3.4
Lifesteal 103% → 208%
%% col-end %%

Cursed also adds the curse stat above. Meca adds +1 evolution and one picked stat per rank instead.

## How it works
- **Lose 3 HP per second** while you own a Scythe (`3` per Scythe). It ignores armor and dodge and doesn't give iframes.
- **On hit `+3%` Damage** (until the wave ends) counts every time you take damage, and the self-damage counts too: you gain `+3%` Damage every second, `+180%` over a 60-second wave, more with several Scythes.
- The bonus resets at wave start and end.
- An [[Ammosaurus]] copying the Scythe doesn't make you lose HP and doesn't give the on-hit bonus: both are effects of owning the weapon. Checked in the code only (`player.gd` `take_damage`, `_on_LoseHealthTimer_timeout`).
- **Never on [[Wounded]]:** its first HP-loss tick kills Wounded. More on-hit synergies: [[Self-damage triggers on-hit effects every second]].
