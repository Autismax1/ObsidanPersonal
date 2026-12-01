---
tags:
  - btd6/reference
---
# Reading Stat Blocks

[[Bloons TD 6]] › Reading Stat Blocks · also: [[Damage and Immunities]]

Tower, hero and boss notes list the game's own models as nested bullets. Each bullet is one part of the tower; indented bullets belong to the one above.

%% col-start %%
%% col-break:50,b:blue-soft,sb:1,bc:blue %%
## Parts
- **Tower**: the placed monkey. `range` is the range circle you see.
- **Attack**: one way of targeting. `camo ✓/✗` says if it can target camo bloons. Its `range` is shown only when it differs from the tower's.
- **Weapon**: fires the projectiles. `cooldown` is seconds between shots (lower is faster).
- **Emission**: how many projectiles per shot (`count`) and their `spread`.
- **Projectile**: what hits bloons. `pierce` = bloons it can hit before it's used up.
- **Damage**: layers popped per hit, and what it **can't damage** ([[Damage and Immunities]]).
- **Bonus damage (Tag)**: extra damage against bloons with that tag (Moabs, Ceramic, Fortified, Lead, Camo, Boss…).
- **Travel**: projectile `speed` (units/s) and how long it `lasts` (s); speed × lifetime ≈ how far it flies.
- **Splits into / On hit / On expire**: a second projectile created when the first one hits, runs out of pierce, or expires (explosions, shrapnel, sub-projectiles).
- **Ability**: activated ability with its `cooldown` (s) and what it does.
- **Applies to bloon**: an effect stuck on the bloon, like damage over time, slow or a debuff.
%% col-break:50,b:green-soft,sb:1,bc:green %%
## Numbers
- **Range and speed** are in game units. A red bloon moves 25 units/s.
- **∞** = the game's "no limit" value (9,999,999).
- **multiplier**: the game's raw factor. For buffs (village range, Turbo attack speed) read it with the buff's description: `Attack speed boost multiplier 0.33` means cooldowns × 0.33, i.e. 3× faster.
- **lasts** in seconds; **every** is an interval in seconds unless the line says shots.
- **Changes** (tier cards and crosspath tables) list only what differs: `pierce +1 (2→3)`, `cooldown -15% (0.95→0.8075s)` (negative = faster), `new …` for added parts, `loses …` or ~~struck~~ for removed ones. Changes are compared with the tier before on the same path; crosspath cells with the same tier without the crosspath.
- **Full stats** (collapsed) show the whole tower at that tier.

**What it can pop** (towers and heroes): for Lead, Black, White, Purple and Camo, whether the base tower can, the cheapest own upgrade states (or hero level) that can, and a link to the help other towers give. Bloon notes have the reverse: **Who can pop it**, with every tower's cheapest states, heroes, towers that never can on their own, and all help effects. The full matrix is in [[Damage and Immunities#Who pops what]].

**Tower note layout:** *Stats by tier* gives the main attack of every tier in one table. *Upgrades* has one collapsed card per tier, the three paths side by side; open a card for description, prices, changes and the full stats. *Crosspaths* has the three paths side by side again, with one collapsed card per crosspath upgrade (e.g. "+ Quick Shots · x-1-0"): what it adds on top of each tier, tiers with the same effect merged (x-2 includes x-1). If the effect is the same short one on every tier, it's in the card title. **Hero notes** work the same way: *Stats by level*, then one collapsed card per level. **Boss notes**: *Stats by tier*, then cards for normal and elite tiers side by side. **Bloon notes**: variants table, then collapsed properties and behaviours.
%% col-end %%
