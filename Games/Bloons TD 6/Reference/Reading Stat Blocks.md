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
- **Changes** lists only what differs from the tier before on the same path: `old → new`, `new` for added parts, ~~struck~~ for removed values.
- **Full stats** (collapsed) show the whole tower at that tier.

Stats are for one tier on its own path. Crosspaths (e.g. 2-0-4) change values further; the in-game upgrade screen shows those.
%% col-end %%
