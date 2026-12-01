---
tags:
  - btd6/tower
  - btd6/tower/military
category: "Military"
cost: 600
cost_hard: 650
range: 30
damage: 2
pierce: 25
cooldown: 2
camo: false
cant_damage:
  - Black
path_1:
  - Bigger Blast
  - Bloon Buster
  - Shell Shock
  - The Big One
  - The Biggest One
path_2:
  - Faster Reload
  - Rapid Reload
  - Heavy Shells
  - Artillery Battery
  - Pop and Awe
path_3:
  - Increased Accuracy
  - Burny Stuff
  - Signal Flare
  - Shattering Shells
  - Blooncineration
paragon: ""
---

# Mortar Monkey

[[Bloons TD 6]] › [[Towers]] · **Military** · game data v57.4

> [!summary] At a glance
> *Launches an exploding mortar shell to a fixed location anywhere on the screen.*
> **Cost** **$600** · E $510 · H $650 · I $720 ([[Costs and XP|difficulty prices]])
> **Placed on** land · **Range** 30 · **Damage** 2 · **Pierce** 25 · **Cooldown** 2s · **Camo** ✗ · **Can't damage** Black ([[Damage and Immunities|types]])

%% col-start %%
%% col-break:50,b:blue-soft,sb:1,bc:blue %%
**Base stats** (0-0-0)
- **Tower** range 30
- **Attack** camo ✗ · range ∞ · attack Through Walls yes
  - **Weapon** cooldown 2s
    - **RandomTargetSpread** spread 18
    - **Projectile** max pierce 1 · pierce 1
      - **Lifetime** lasts 0.5s
      - **Splits into** fraction 1
        - **Projectile (Explosion)** pierce 25
          - **Damage** damage 2 · max damage ∞ · can't damage Black
          - **Lifetime** lasts 0.05s
          - **ChipMapBasedObject** chip Tag ChipCaveMonkey
%% col-break:50,b:green-soft,sb:1,bc:green %%
**Upgrades** (Medium price, cumulative incl. tower)
- **Path 1** Bigger Blast $300 → Bloon Buster $500 → Shell Shock $825 → The Big One $7,000 → The Biggest One $36,000
  total for 500: $45,225
- **Path 2** Faster Reload $400 → Rapid Reload $500 → Heavy Shells $900 → Artillery Battery $6,500 → Pop and Awe $38,000
  total for 050: $46,900
- **Path 3** Increased Accuracy $200 → Burny Stuff $400 → Signal Flare $1,100 → Shattering Shells $9,500 → Blooncineration $40,000
  total for 005: $51,800
%% col-end %%

Stats below are each tier on its own path (crosspaths change them further; the game shows those). Values: range in game units, cooldown in seconds between attacks, speed in units/s. Read [[Reading Stat Blocks]] for the terms.

## Path 1

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 1 · Bigger Blast**
**$300** · E $255 · H $325 · I $360
Total $900 · XP to unlock 180
*Bigger shells deliver a bigger blast radius.*
%% col-break:68 %%
**Changes** (100)
- **Attack › Weapon › Projectile › Splits into › Projectile (Explosion)**: pierce 25 → pierce 45
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 2 · Bloon Buster**
**$500** · E $425 · H $540 · I $600
Total $1,400 · XP to unlock 600
*Smash through 3 layers of Bloons at once!*
%% col-break:68 %%
**Changes** (200)
- **Attack › Weapon › Projectile › Splits into › Projectile (Explosion) › Damage**: damage 2 → damage 3
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 3 · Shell Shock**
**$825** · E $700 · H $890 · I $990
Total $2,225 · XP to unlock 2,500
*Blast shockwave stuns Bloons at impact, pops bloons in a wider area, and increases Burny Stuff damage.*
%% col-break:68 %%
**Changes** (300)
- new **Attack › Weapon › Projectile › Splits into (NormalExplosion)**: fraction 1
- new **Attack › Weapon › Projectile › Splits into (NormalExplosion) › Projectile (Explosion)**: pierce 45
- new **Attack › Weapon › Projectile › Splits into (NormalExplosion) › Projectile (Explosion) › Damage**: damage 3 · max damage ∞ · can't damage Black
- new **Attack › Weapon › Projectile › Splits into (NormalExplosion) › Projectile (Explosion) › Lifetime**: lasts 0.05s
- new **Attack › Weapon › Projectile › Splits into (NormalExplosion) › Projectile (Explosion) › ChipMapBasedObject**: chip Tag ChipCaveMonkey
- new **Attack › Weapon › Projectile › Splits into (StunExplosion)**: fraction 1
- new **Attack › Weapon › Projectile › Splits into (StunExplosion) › Projectile (Stun)**: pierce 45
- new **Attack › Weapon › Projectile › Splits into (StunExplosion) › Projectile (Stun) › FilterOutTag**: tag Moabs
- new **Attack › Weapon › Projectile › Splits into (StunExplosion) › Projectile (Stun) › Slow**: layers ∞ · lasts 0.5s
- new **Attack › Weapon › Projectile › Splits into (StunExplosion) › Projectile (Stun) › Filter › FilterOutTag**: tag Moabs
- new **Attack › Weapon › Projectile › Splits into (StunExplosion) › Projectile (Stun) › Lifetime**: lasts 0.05s
- new **Attack › Weapon › Projectile › Splits into (StunExplosion) › Projectile (Stun) › SlowModifierForTag**: tag Black · slow Id Stun:Shockwave · prevent Mutation yes
- new **Attack › Weapon › Projectile › Splits into (StunExplosion) › Projectile (Stun) › SlowModifierForTag (Zebra)**: tag Zebra · slow Id Stun:Shockwave · prevent Mutation yes
- new **Attack › Weapon › Projectile › Splits into (Shockwave)**: fraction 1
- new **Attack › Weapon › Projectile › Splits into (Shockwave) › Projectile (Shockwave)**: pierce 45
- new **Attack › Weapon › Projectile › Splits into (Shockwave) › Projectile (Shockwave) › FilterOutTag**: tag Ddt
- new **Attack › Weapon › Projectile › Splits into (Shockwave) › Projectile (Shockwave) › Filter › FilterOutTag**: tag Ddt
- new **Attack › Weapon › Projectile › Splits into (Shockwave) › Projectile (Shockwave) › Lifetime**: lasts 0.05s
- new **Attack › Weapon › Projectile › Splits into (Shockwave) › Projectile (Shockwave) › DamageInRingRadius**: damage 1 · can't damage Black · inner Ring Radius 0.5
- removed **Attack › Weapon › Projectile › Splits into**
- removed **Attack › Weapon › Projectile › Splits into › Projectile (Explosion)**
- removed **Attack › Weapon › Projectile › Splits into › Projectile (Explosion) › Damage**
- removed **Attack › Weapon › Projectile › Splits into › Projectile (Explosion) › Lifetime**
- removed **Attack › Weapon › Projectile › Splits into › Projectile (Explosion) › ChipMapBasedObject**

> [!abstract]- Full stats at 300
> - **Tower** range 30
> - **Attack** camo ✗ · range ∞ · attack Through Walls yes
>   - **Weapon** cooldown 2s
>     - **RandomTargetSpread** spread 18
>     - **Projectile** max pierce 1 · pierce 1
>       - **Lifetime** lasts 0.5s
>       - **Splits into (NormalExplosion)** fraction 1
>         - **Projectile (Explosion)** pierce 45
>           - **Damage** damage 3 · max damage ∞ · can't damage Black
>           - **Lifetime** lasts 0.05s
>           - **ChipMapBasedObject** chip Tag ChipCaveMonkey
>       - **Splits into (StunExplosion)** fraction 1
>         - **Projectile (Stun)** pierce 45
>           - **FilterOutTag** tag Moabs
>           - **Slow** layers ∞ · lasts 0.5s
>             - **FilterOutTag** tag Moabs
>           - **Lifetime** lasts 0.05s
>           - **SlowModifierForTag** tag Black · slow Id Stun:Shockwave · prevent Mutation yes
>           - **SlowModifierForTag (Zebra)** tag Zebra · slow Id Stun:Shockwave · prevent Mutation yes
>       - **Splits into (Shockwave)** fraction 1
>         - **Projectile (Shockwave)** pierce 45
>           - **FilterOutTag** tag Ddt
>             - **FilterOutTag** tag Ddt
>           - **Lifetime** lasts 0.05s
>           - **DamageInRingRadius** damage 1 · can't damage Black · inner Ring Radius 0.5
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 4 · The Big One**
**$7,000** · E $5,950 · H $7,560 · I $8,400
Total $9,225 · XP to unlock 15,000
*Devastating explosions pop 10 layers. Increases Burny Stuff damage further.*
%% col-break:68 %%
**Changes** (400)
- **Attack › Weapon › Projectile › Splits into (NormalExplosion) › Projectile (Explosion)**: pierce 45 → pierce 85
- **Attack › Weapon › Projectile › Splits into (NormalExplosion) › Projectile (Explosion) › Damage**: damage 3 → damage 10
- **Attack › Weapon › Projectile › Splits into (StunExplosion) › Projectile (Stun)**: pierce 45 → pierce 85
- **Attack › Weapon › Projectile › Splits into (StunExplosion) › Projectile (Stun) › Slow**: lasts 0.5s → lasts 0.75s
- **Attack › Weapon › Projectile › Splits into (Shockwave) › Projectile (Shockwave)**: pierce 45 → pierce 85
- **Attack › Weapon › Projectile › Splits into (Shockwave) › Projectile (Shockwave) › DamageInRingRadius**: damage 1 → damage 2 · ~~can't damage Black~~
- new **Attack › Weapon › Projectile › Splits into (Shockwave) › Projectile (Shockwave) › Bonus damage (Ceramic)**: +2 damage vs Ceramic
- removed **Attack › Weapon › Projectile › Splits into (Shockwave) › Projectile (Shockwave) › FilterOutTag**
- removed **Attack › Weapon › Projectile › Splits into (Shockwave) › Projectile (Shockwave) › Filter › FilterOutTag**

> [!abstract]- Full stats at 400
> - **Tower** range 30
> - **Attack** camo ✗ · range ∞ · attack Through Walls yes
>   - **Weapon** cooldown 2s
>     - **RandomTargetSpread** spread 18
>     - **Projectile** max pierce 1 · pierce 1
>       - **Lifetime** lasts 0.5s
>       - **Splits into (NormalExplosion)** fraction 1
>         - **Projectile (Explosion)** pierce 85
>           - **Damage** damage 10 · max damage ∞ · can't damage Black
>           - **Lifetime** lasts 0.05s
>           - **ChipMapBasedObject** chip Tag ChipCaveMonkey
>       - **Splits into (StunExplosion)** fraction 1
>         - **Projectile (Stun)** pierce 85
>           - **FilterOutTag** tag Moabs
>           - **Slow** layers ∞ · lasts 0.75s
>             - **FilterOutTag** tag Moabs
>           - **Lifetime** lasts 0.05s
>           - **SlowModifierForTag** tag Black · slow Id Stun:Shockwave · prevent Mutation yes
>           - **SlowModifierForTag (Zebra)** tag Zebra · slow Id Stun:Shockwave · prevent Mutation yes
>       - **Splits into (Shockwave)** fraction 1
>         - **Projectile (Shockwave)** pierce 85
>           - **Lifetime** lasts 0.05s
>           - **DamageInRingRadius** damage 2 · inner Ring Radius 0.5
>           - **Bonus damage (Ceramic)** +2 damage vs Ceramic
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 5 · The Biggest One**
**$36,000** · E $30,600 · H $38,880 · I $43,200
Total $45,225 · XP to unlock 29,000
*Blasts deeply through Bloons and layers over a huge area, plus powerful Burny Stuff damage.*
%% col-break:68 %%
**Changes** (500)
- **Attack › Weapon › Projectile › Splits into (NormalExplosion) › Projectile (Explosion)**: pierce 85 → pierce 200
- **Attack › Weapon › Projectile › Splits into (NormalExplosion) › Projectile (Explosion) › Damage**: damage 10 → damage 25
- new **Attack › Weapon › Projectile › Splits into (NormalExplosion) › Projectile (Explosion) › Bonus damage (Ceramic,Moabs)**: +30 damage vs Ceramic,Moabs
- **Attack › Weapon › Projectile › Splits into (StunExplosion) › Projectile (Stun)**: pierce 85 → pierce 200
- new **Attack › Weapon › Projectile › Splits into (StunExplosion) › Projectile (Stun) › SlowModifierForTag (moabStun)**: tag Moab · slow Id Stun:Shockwave · slow Multiplier 1 · lifespan Override 0.4
- new **Attack › Weapon › Projectile › Splits into (StunExplosion) › Projectile (Stun) › SlowModifierForTag (bfbStun)**: tag Bfb · slow Id Stun:Shockwave · slow Multiplier 1 · lifespan Override 0.2
- new **Attack › Weapon › Projectile › Splits into (StunExplosion) › Projectile (Stun) › SlowModifierForTag (ddtStun)**: tag Ddt · slow Id Stun:Shockwave · slow Multiplier 1 · lifespan Override 0.2
- new **Attack › Weapon › Projectile › Splits into (StunExplosion) › Projectile (Stun) › SlowModifierForTag (zomgStun)**: tag Zomg · slow Id Stun:Shockwave · slow Multiplier 1 · lifespan Override 0.1
- **Attack › Weapon › Projectile › Splits into (Shockwave) › Projectile (Shockwave)**: pierce 85 → pierce 200
- **Attack › Weapon › Projectile › Splits into (Shockwave) › Projectile (Shockwave) › Bonus damage (Ceramic)**: +2 damage vs Ceramic → +20 damage vs Ceramic
- removed **Attack › Weapon › Projectile › Splits into (StunExplosion) › Projectile (Stun) › FilterOutTag**
- removed **Attack › Weapon › Projectile › Splits into (StunExplosion) › Projectile (Stun) › Filter › FilterOutTag**

> [!abstract]- Full stats at 500
> - **Tower** range 30
> - **Attack** camo ✗ · range ∞ · attack Through Walls yes
>   - **Weapon** cooldown 2s
>     - **RandomTargetSpread** spread 18
>     - **Projectile** max pierce 1 · pierce 1
>       - **Lifetime** lasts 0.5s
>       - **Splits into (NormalExplosion)** fraction 1
>         - **Projectile (Explosion)** pierce 200
>           - **Damage** damage 25 · max damage ∞ · can't damage Black
>           - **Lifetime** lasts 0.05s
>           - **Bonus damage (Ceramic,Moabs)** +30 damage vs Ceramic,Moabs
>           - **ChipMapBasedObject** chip Tag ChipCaveMonkey
>       - **Splits into (StunExplosion)** fraction 1
>         - **Projectile (Stun)** pierce 200
>           - **Slow** layers ∞ · lasts 0.75s
>           - **Lifetime** lasts 0.05s
>           - **SlowModifierForTag** tag Black · slow Id Stun:Shockwave · prevent Mutation yes
>           - **SlowModifierForTag (Zebra)** tag Zebra · slow Id Stun:Shockwave · prevent Mutation yes
>           - **SlowModifierForTag (moabStun)** tag Moab · slow Id Stun:Shockwave · slow Multiplier 1 · lifespan Override 0.4
>           - **SlowModifierForTag (bfbStun)** tag Bfb · slow Id Stun:Shockwave · slow Multiplier 1 · lifespan Override 0.2
>           - **SlowModifierForTag (ddtStun)** tag Ddt · slow Id Stun:Shockwave · slow Multiplier 1 · lifespan Override 0.2
>           - **SlowModifierForTag (zomgStun)** tag Zomg · slow Id Stun:Shockwave · slow Multiplier 1 · lifespan Override 0.1
>       - **Splits into (Shockwave)** fraction 1
>         - **Projectile (Shockwave)** pierce 200
>           - **Lifetime** lasts 0.05s
>           - **DamageInRingRadius** damage 2 · inner Ring Radius 0.5
>           - **Bonus damage (Ceramic)** +20 damage vs Ceramic
%% col-end %%

## Path 2

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 1 · Faster Reload**
**$400** · E $340 · H $430 · I $480
Total $1,000 · XP to unlock 150
*Increases the attack speed of the Mortar.*
%% col-break:68 %%
**Changes** (010)
- **Attack › Weapon**: cooldown 2s → cooldown 1.5s
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 2 · Rapid Reload**
**$500** · E $425 · H $540 · I $600
Total $1,500 · XP to unlock 600
*Even faster reload.*
%% col-break:68 %%
**Changes** (020)
- **Attack › Weapon**: cooldown 1.5s → cooldown 1.08s
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 3 · Heavy Shells**
**$900** · E $765 · H $970 · I $1,080
Total $2,400 · XP to unlock 2,300
*Heavy shells do extra damage to Ceramic, Lead, Fortified, MOABs, and stunned Bloons. Attacks faster and can also pop Black Bloons.*
%% col-break:68 %%
**Changes** (030)
- **Attack › Weapon**: cooldown 1.08s → cooldown 0.81s
- **Attack › Weapon › Projectile › Splits into › Projectile (Explosion) › Damage**: ~~can't damage Black~~
- new **Attack › Weapon › Projectile › Splits into › Projectile (Explosion) › Bonus damage (Ceramic)**: +3 damage vs Ceramic · must Include All Tags yes
- new **Attack › Weapon › Projectile › Splits into › Projectile (Explosion) › Bonus damage (Moabs)**: +1 damage vs Moabs
- new **Attack › Weapon › Projectile › Splits into › Projectile (Explosion) › DamageModifierForBloonState**: bloon State Stun · bloon States Stun · damage Multiplier 1 · damage Additive 2 · must Be Modified yes
- new **Attack › Weapon › Projectile › Splits into › Projectile (Explosion) › Bonus damage (Lead,Ddt)**: +1 damage vs Lead,Ddt
- new **Attack › Weapon › Projectile › Splits into › Projectile (Explosion) › Bonus damage (Fortified)**: +1 damage vs Fortified

> [!abstract]- Full stats at 030
> - **Tower** range 30
> - **Attack** camo ✗ · range ∞ · attack Through Walls yes
>   - **Weapon** cooldown 0.81s
>     - **RandomTargetSpread** spread 18
>     - **Projectile** max pierce 1 · pierce 1
>       - **Lifetime** lasts 0.5s
>       - **Splits into** fraction 1
>         - **Projectile (Explosion)** pierce 25
>           - **Damage** damage 2 · max damage ∞
>           - **Lifetime** lasts 0.05s
>           - **Bonus damage (Ceramic)** +3 damage vs Ceramic · must Include All Tags yes
>           - **Bonus damage (Moabs)** +1 damage vs Moabs
>           - **ChipMapBasedObject** chip Tag ChipCaveMonkey
>           - **DamageModifierForBloonState** bloon State Stun · bloon States Stun · damage Multiplier 1 · damage Additive 2 · must Be Modified yes
>           - **Bonus damage (Lead,Ddt)** +1 damage vs Lead,Ddt
>           - **Bonus damage (Fortified)** +1 damage vs Fortified
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 4 · Artillery Battery**
**$6,500** · E $5,525 · H $7,020 · I $7,800
Total $8,900 · XP to unlock 12,500
*Bombardment Ability: Unleashes a rapid fire attack in a slightly wider area. Upgrades to 3 barrels for incredibly fast attacks.*
%% col-break:68 %%
**Changes** (040)
- new **RemoveMutatorOnUpgrade**: first Path -1 · second Path 5 · third Path -1 · paths -1, 5, -1
- **Attack › Weapon**: cooldown 0.81s → cooldown 0.27s
- new **Ability (Bombardment)**: cooldown 60s
- new **Ability (Bombardment) › Attack speed boost**: multiplier 0.25 · lasts 8s · projectile Radius Scale Bonus 0.15 · dont Remove Mutator On Destroy yes

> [!abstract]- Full stats at 040
> - **Tower** range 30
> - **RemoveMutatorOnUpgrade** first Path -1 · second Path 5 · third Path -1 · paths -1, 5, -1
> - **Attack** camo ✗ · range ∞ · attack Through Walls yes
>   - **Weapon** cooldown 0.27s
>     - **RandomTargetSpread** spread 18
>     - **Projectile** max pierce 1 · pierce 1
>       - **Lifetime** lasts 0.5s
>       - **Splits into** fraction 1
>         - **Projectile (Explosion)** pierce 25
>           - **Damage** damage 2 · max damage ∞
>           - **Lifetime** lasts 0.05s
>           - **Bonus damage (Ceramic)** +3 damage vs Ceramic · must Include All Tags yes
>           - **Bonus damage (Moabs)** +1 damage vs Moabs
>           - **ChipMapBasedObject** chip Tag ChipCaveMonkey
>           - **DamageModifierForBloonState** bloon State Stun · bloon States Stun · damage Multiplier 1 · damage Additive 2 · must Be Modified yes
>           - **Bonus damage (Lead,Ddt)** +1 damage vs Lead,Ddt
>           - **Bonus damage (Fortified)** +1 damage vs Fortified
> - **Ability (Bombardment)** cooldown 60s
>   - **Attack speed boost** multiplier 0.25 · lasts 8s · projectile Radius Scale Bonus 0.15 · dont Remove Mutator On Destroy yes
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 5 · Pop and Awe**
**$38,000** · E $32,300 · H $41,040 · I $45,600
Total $46,900 · XP to unlock 32,000
*Pop and Awe has permanent rapid attack speed. Pop and Awe Ability: rains explosions over the whole screen, damaging Bloons and stunning them periodically.*
%% col-break:68 %%
**Changes** (050)
- new **RemoveMutatorOnUpgrade #2**: first Path -1 · second Path 5 · third Path -1 · paths -1, 5, -1
- **Attack › Weapon**: cooldown 0.27s → cooldown 0.0675s
- **Attack › Weapon › Projectile › Splits into › Projectile (Explosion) › DamageModifierForBloonState**: damage Additive 2 → damage Additive 8
- new **Ability (Pop And Awe)**: cooldown 60s
- new **Ability (Pop And Awe) › Activates attack › Attack**: camo ✗ · range ∞ · attack Through Walls yes
- new **Ability (Pop And Awe) › Activates attack › Attack › Weapon**: cooldown 99999s
- new **Ability (Pop And Awe) › Activates attack › Attack › Weapon › Projectile**: pierce ∞
- new **Ability (Pop And Awe) › Activates attack › Attack › Weapon › Projectile › Slow**: layers ∞ · lasts 1s
- new **Ability (Pop And Awe) › Activates attack › Attack › Weapon › Projectile › Damage**: damage 20
- new **Ability (Pop And Awe) › Activates attack › Attack › Weapon › Projectile › Lifetime**: rounds ∞ · use Round Time yes · lasts 8s
- new **Ability (Pop And Awe) › Activates attack › Attack › Weapon › Projectile › ClearHitBloons**: every 1
- new **DamageModifierSupport**: is Global yes
- new **DamageModifierSupport › FilterInBaseTowerId**: base Ids MortarMonkey
- new **DamageModifierSupport › FilterInTowerTiers**: path1 Max Tier 2 · path2 Min Tier 4 · path2 Max Tier ∞ · path3 Max Tier 2
- new **DamageModifierSupport › Bonus damage**: +1 damage vs Bad
- removed **Ability (Bombardment)**
- removed **Ability (Bombardment) › Attack speed boost**

> [!abstract]- Full stats at 050
> - **Tower** range 30
> - **RemoveMutatorOnUpgrade** first Path -1 · second Path 5 · third Path -1 · paths -1, 5, -1
> - **RemoveMutatorOnUpgrade #2** first Path -1 · second Path 5 · third Path -1 · paths -1, 5, -1
> - **Attack** camo ✗ · range ∞ · attack Through Walls yes
>   - **Weapon** cooldown 0.0675s
>     - **RandomTargetSpread** spread 18
>     - **Projectile** max pierce 1 · pierce 1
>       - **Lifetime** lasts 0.5s
>       - **Splits into** fraction 1
>         - **Projectile (Explosion)** pierce 25
>           - **Damage** damage 2 · max damage ∞
>           - **Lifetime** lasts 0.05s
>           - **Bonus damage (Ceramic)** +3 damage vs Ceramic · must Include All Tags yes
>           - **Bonus damage (Moabs)** +1 damage vs Moabs
>           - **ChipMapBasedObject** chip Tag ChipCaveMonkey
>           - **DamageModifierForBloonState** bloon State Stun · bloon States Stun · damage Multiplier 1 · damage Additive 8 · must Be Modified yes
>           - **Bonus damage (Lead,Ddt)** +1 damage vs Lead,Ddt
>           - **Bonus damage (Fortified)** +1 damage vs Fortified
> - **Ability (Pop And Awe)** cooldown 60s
>     - **Attack** camo ✗ · range ∞ · attack Through Walls yes
>       - **Weapon** cooldown 99999s
>         - **Projectile** pierce ∞
>           - **Slow** layers ∞ · lasts 1s
>           - **Damage** damage 20
>           - **Lifetime** rounds ∞ · use Round Time yes · lasts 8s
>           - **ClearHitBloons** every 1
> - **DamageModifierSupport** is Global yes
>   - **FilterInBaseTowerId** base Ids MortarMonkey
>   - **FilterInTowerTiers** path1 Max Tier 2 · path2 Min Tier 4 · path2 Max Tier ∞ · path3 Max Tier 2
>   - **Bonus damage** +1 damage vs Bad
%% col-end %%

## Path 3

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 1 · Increased Accuracy**
**$200** · E $170 · H $215 · I $240
Total $800 · XP to unlock 140
*Makes the shots more accurate, enough to hit Camo Bloons!*
%% col-break:68 %%
**Changes** (001)
- **Attack**: camo ✗ → camo ✓
- **Attack › Weapon › RandomTargetSpread**: spread 18 → spread 8
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 2 · Burny Stuff**
**$400** · E $340 · H $430 · I $480
Total $1,200 · XP to unlock 650
*Damaged Bloons are set ablaze momentarily with each hit.*
%% col-break:68 %%
**Changes** (002)
- new **Attack › Weapon › Projectile › Splits into › Projectile (Explosion) › Applies to bloon**: layers ∞ · lasts 3.85s · apply Only If Damaged yes
- new **Attack › Weapon › Projectile › Splits into › Projectile (Explosion) › Applies to bloon › FilterOutTag (Filters)**: tag Ddt · disable When Support Mutator IDs MibMutator, Striker:Level9BlackBuff, HitBlack, TakeAim
- new **Attack › Weapon › Projectile › Splits into › Projectile (Explosion) › Applies to bloon › FilterOutTag (Filters) #2**: tag Black · disable When Support Mutator IDs MibMutator, Striker:Level9BlackBuff, HitBlack, TakeAim
- new **Attack › Weapon › Projectile › Splits into › Projectile (Explosion) › Applies to bloon › FilterOutTag (Filters) #3**: tag Zebra · disable When Support Mutator IDs MibMutator, Striker:Level9BlackBuff, HitBlack, TakeAim
- new **Attack › Weapon › Projectile › Splits into › Projectile (Explosion) › Applies to bloon › Damage over time**: damage 1 · can't damage Purple · every 1.25 · is Fire Based yes
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 3 · Signal Flare**
**$1,100** · E $935 · H $1,190 · I $1,320
Total $2,300 · XP to unlock 2,200
*Camo Bloons popped by flares lose their camouflage permanently.*
%% col-break:68 %%
**Changes** (003)
- new **Attack › Weapon › Projectile › Splits into (CamoRemoval)**: fraction 1
- new **Attack › Weapon › Projectile › Splits into (CamoRemoval) › Projectile (CamoRemoval)**: pierce 50
- new **Attack › Weapon › Projectile › Splits into (CamoRemoval) › Projectile (CamoRemoval) › Lifetime**: lasts 0.05s
- new **Attack › Weapon › Projectile › Splits into (CamoRemoval) › Projectile (CamoRemoval) › RemoveBloonModifiers**: cleanse Camo yes
- new **Attack › Weapon › Projectile › Splits into › Projectile (Explosion) › RemoveBloonModifiers**: cleanse Only If Damaged yes · bloon Tag Exclude List Ddt

> [!abstract]- Full stats at 003
> - **Tower** range 30
> - **Attack** camo ✓ · range ∞ · attack Through Walls yes
>   - **Weapon** cooldown 2s
>     - **RandomTargetSpread** spread 8
>     - **Projectile** max pierce 1 · pierce 1
>       - **Lifetime** lasts 0.5s
>       - **Splits into (CamoRemoval)** fraction 1
>         - **Projectile (CamoRemoval)** pierce 50
>           - **Lifetime** lasts 0.05s
>           - **RemoveBloonModifiers** cleanse Camo yes
>       - **Splits into** fraction 1
>         - **Projectile (Explosion)** pierce 25
>           - **Applies to bloon** layers ∞ · lasts 3.85s · apply Only If Damaged yes
>             - **FilterOutTag (Filters)** tag Ddt · disable When Support Mutator IDs MibMutator, Striker:Level9BlackBuff, HitBlack, TakeAim
>             - **FilterOutTag (Filters) #2** tag Black · disable When Support Mutator IDs MibMutator, Striker:Level9BlackBuff, HitBlack, TakeAim
>             - **FilterOutTag (Filters) #3** tag Zebra · disable When Support Mutator IDs MibMutator, Striker:Level9BlackBuff, HitBlack, TakeAim
>             - **Damage over time** damage 1 · can't damage Purple · every 1.25 · is Fire Based yes
>           - **Damage** damage 2 · max damage ∞ · can't damage Black
>           - **Lifetime** lasts 0.05s
>           - **RemoveBloonModifiers** cleanse Only If Damaged yes · bloon Tag Exclude List Ddt
>           - **ChipMapBasedObject** chip Tag ChipCaveMonkey
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 4 · Shattering Shells**
**$9,500** · E $8,075 · H $10,260 · I $11,400
Total $11,800 · XP to unlock 12,000
*Shattering shells strip special Bloon properties off all but the biggest bloons. Burny stuff melts through 5 layers with each shot and burns MOAB-class Bloons for extra damage.*
%% col-break:68 %%
**Changes** (004)
- new **Attack › Weapon › Projectile › Splits into (StripExplosion)**: fraction 1
- new **Attack › Weapon › Projectile › Splits into (StripExplosion) › Projectile (StripExplosion)**: pierce 25
- new **Attack › Weapon › Projectile › Splits into (StripExplosion) › Projectile (StripExplosion) › RemoveBloonModifiers**: cleanse Regen yes · cleanse Fortified yes · cleanse Only If Damaged yes · bloon Tag Exclude List Zomg, Bad, Ddt
- new **Attack › Weapon › Projectile › Splits into (StripExplosion) › Projectile (StripExplosion) › Lifetime**: lasts 0.05s
- **Attack › Weapon › Projectile › Splits into (CamoRemoval) › Projectile (CamoRemoval) › RemoveBloonModifiers**: cleanse Regen yes
- **Attack › Weapon › Projectile › Splits into › Projectile (Explosion) › Applies to bloon › Damage over time**: damage 1 → damage 5
- **Attack › Weapon › Projectile › Splits into › Projectile (Explosion) › RemoveBloonModifiers**: cleanse Fortified yes · bloon Tag Exclude List Ddt → bloon Tag Exclude List Zomg, Bad, Ddt
- new **Attack › Weapon › Projectile › Splits into #2**: fraction 1
- new **Attack › Weapon › Projectile › Splits into #2 › Projectile (MoabBurn)**: pierce 25
- new **Attack › Weapon › Projectile › Splits into #2 › Projectile (MoabBurn) › FilterWithTag**: moab Tag yes · tag Moabs · has Moab Tag yes
- new **Attack › Weapon › Projectile › Splits into #2 › Projectile (MoabBurn) › Applies to bloon**: layers ∞ · lasts 3.85s · apply Only If Damaged yes
- new **Attack › Weapon › Projectile › Splits into #2 › Projectile (MoabBurn) › Applies to bloon › Damage over time**: damage 20 · every 1.25
- new **Attack › Weapon › Projectile › Splits into #2 › Projectile (MoabBurn) › Lifetime**: lasts 0.05s
- new **Attack › Weapon › Projectile › Splits into #2 › Projectile (MoabBurn) › Filter › FilterWithTag**: moab Tag yes · tag Moabs · has Moab Tag yes

> [!abstract]- Full stats at 004
> - **Tower** range 30
> - **Attack** camo ✓ · range ∞ · attack Through Walls yes
>   - **Weapon** cooldown 2s
>     - **RandomTargetSpread** spread 8
>     - **Projectile** max pierce 1 · pierce 1
>       - **Lifetime** lasts 0.5s
>       - **Splits into (StripExplosion)** fraction 1
>         - **Projectile (StripExplosion)** pierce 25
>           - **RemoveBloonModifiers** cleanse Regen yes · cleanse Fortified yes · cleanse Only If Damaged yes · bloon Tag Exclude List Zomg, Bad, Ddt
>           - **Lifetime** lasts 0.05s
>       - **Splits into (CamoRemoval)** fraction 1
>         - **Projectile (CamoRemoval)** pierce 50
>           - **Lifetime** lasts 0.05s
>           - **RemoveBloonModifiers** cleanse Regen yes · cleanse Camo yes
>       - **Splits into** fraction 1
>         - **Projectile (Explosion)** pierce 25
>           - **Applies to bloon** layers ∞ · lasts 3.85s · apply Only If Damaged yes
>             - **FilterOutTag (Filters)** tag Ddt · disable When Support Mutator IDs MibMutator, Striker:Level9BlackBuff, HitBlack, TakeAim
>             - **FilterOutTag (Filters) #2** tag Black · disable When Support Mutator IDs MibMutator, Striker:Level9BlackBuff, HitBlack, TakeAim
>             - **FilterOutTag (Filters) #3** tag Zebra · disable When Support Mutator IDs MibMutator, Striker:Level9BlackBuff, HitBlack, TakeAim
>             - **Damage over time** damage 5 · can't damage Purple · every 1.25 · is Fire Based yes
>           - **Damage** damage 2 · max damage ∞ · can't damage Black
>           - **Lifetime** lasts 0.05s
>           - **RemoveBloonModifiers** cleanse Fortified yes · cleanse Only If Damaged yes · bloon Tag Exclude List Zomg, Bad, Ddt
>           - **ChipMapBasedObject** chip Tag ChipCaveMonkey
>       - **Splits into #2** fraction 1
>         - **Projectile (MoabBurn)** pierce 25
>           - **FilterWithTag** moab Tag yes · tag Moabs · has Moab Tag yes
>           - **Applies to bloon** layers ∞ · lasts 3.85s · apply Only If Damaged yes
>             - **Damage over time** damage 20 · every 1.25
>           - **Lifetime** lasts 0.05s
>             - **FilterWithTag** moab Tag yes · tag Moabs · has Moab Tag yes
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 5 · Blooncineration**
**$40,000** · E $34,000 · H $43,200 · I $48,000
Total $51,800 · XP to unlock 35,000
*Superhot burny stuff that incinerates MOAB-Class Bloons with ease.*
%% col-break:68 %%
**Changes** (005)
- **Attack › Weapon › Projectile › Splits into (StripExplosion) › Projectile (StripExplosion) › RemoveBloonModifiers**: bloon Tag Exclude List Zomg, Bad, Ddt → bloon Tag Exclude List Zomg, Bad
- **Attack › Weapon › Projectile › Splits into › Projectile (Explosion) › Damage**: ~~can't damage Black~~
- new **Attack › Weapon › Projectile › Splits into (NormalBurn)**: fraction 1
- new **Attack › Weapon › Projectile › Splits into (NormalBurn) › Projectile (NormalBurn)**: pierce 25
- new **Attack › Weapon › Projectile › Splits into (NormalBurn) › Projectile (NormalBurn) › FilterOutTag**: tag Moabs
- new **Attack › Weapon › Projectile › Splits into (NormalBurn) › Projectile (NormalBurn) › Applies to bloon**: layers ∞ · lasts 3.85s · apply Only If Damaged yes
- new **Attack › Weapon › Projectile › Splits into (NormalBurn) › Projectile (NormalBurn) › Applies to bloon › Damage over time**: damage 5 · every 0.75
- new **Attack › Weapon › Projectile › Splits into (NormalBurn) › Projectile (NormalBurn) › Lifetime**: lasts 0.05s
- new **Attack › Weapon › Projectile › Splits into (NormalBurn) › Projectile (NormalBurn) › Filter › FilterOutTag**: tag Moabs
- new **Attack › Weapon › Projectile › Splits into (MoabBurn)**: fraction 1
- new **Attack › Weapon › Projectile › Splits into (MoabBurn) › Projectile (MoabBurn)**: pierce 25
- new **Attack › Weapon › Projectile › Splits into (MoabBurn) › Projectile (MoabBurn) › FilterWithTag**: moab Tag yes · tag Moabs · has Moab Tag yes
- new **Attack › Weapon › Projectile › Splits into (MoabBurn) › Projectile (MoabBurn) › Applies to bloon**: layers ∞ · lasts 3.85s · apply Only If Damaged yes
- new **Attack › Weapon › Projectile › Splits into (MoabBurn) › Projectile (MoabBurn) › Applies to bloon › Damage over time**: damage 100 · every 0.75
- new **Attack › Weapon › Projectile › Splits into (MoabBurn) › Projectile (MoabBurn) › Lifetime**: lasts 0.05s
- new **Attack › Weapon › Projectile › Splits into (MoabBurn) › Projectile (MoabBurn) › Filter › FilterWithTag**: moab Tag yes · tag Moabs · has Moab Tag yes
- new **Attack › Weapon › Projectile › Splits into (WallOfFire)**: fraction 1
- new **Attack › Weapon › Projectile › Splits into (WallOfFire) › Projectile (WallOfFire)**: pierce 20
- new **Attack › Weapon › Projectile › Splits into (WallOfFire) › Projectile (WallOfFire) › Lifetime**: lasts 4.5s
- new **Attack › Weapon › Projectile › Splits into (WallOfFire) › Projectile (WallOfFire) › Damage**: damage 1 · can't damage Purple
- new **Attack › Weapon › Projectile › Splits into (WallOfFire) › Projectile (WallOfFire) › RefreshPierce**: every 0.1
- new **Attack › Weapon › Projectile › Splits into (WallOfFire) › Projectile (WallOfFire) › ClearHitBloons**: every 0.1
- removed **Attack › Weapon › Projectile › Splits into › Projectile (Explosion) › Applies to bloon**
- removed **Attack › Weapon › Projectile › Splits into › Projectile (Explosion) › Applies to bloon › FilterOutTag (Filters)**
- removed **Attack › Weapon › Projectile › Splits into › Projectile (Explosion) › Applies to bloon › FilterOutTag (Filters) #2**
- removed **Attack › Weapon › Projectile › Splits into › Projectile (Explosion) › Applies to bloon › FilterOutTag (Filters) #3**
- removed **Attack › Weapon › Projectile › Splits into › Projectile (Explosion) › Applies to bloon › Damage over time**
- removed **Attack › Weapon › Projectile › Splits into #2**
- removed **Attack › Weapon › Projectile › Splits into #2 › Projectile (MoabBurn)**
- removed **Attack › Weapon › Projectile › Splits into #2 › Projectile (MoabBurn) › FilterWithTag**
- removed **Attack › Weapon › Projectile › Splits into #2 › Projectile (MoabBurn) › Applies to bloon**
- removed **Attack › Weapon › Projectile › Splits into #2 › Projectile (MoabBurn) › Applies to bloon › Damage over time**
- removed **Attack › Weapon › Projectile › Splits into #2 › Projectile (MoabBurn) › Lifetime**
- removed **Attack › Weapon › Projectile › Splits into #2 › Projectile (MoabBurn) › Filter › FilterWithTag**

> [!abstract]- Full stats at 005
> - **Tower** range 30
> - **Attack** camo ✓ · range ∞ · attack Through Walls yes
>   - **Weapon** cooldown 2s
>     - **RandomTargetSpread** spread 8
>     - **Projectile** max pierce 1 · pierce 1
>       - **Lifetime** lasts 0.5s
>       - **Splits into (StripExplosion)** fraction 1
>         - **Projectile (StripExplosion)** pierce 25
>           - **RemoveBloonModifiers** cleanse Regen yes · cleanse Fortified yes · cleanse Only If Damaged yes · bloon Tag Exclude List Zomg, Bad
>           - **Lifetime** lasts 0.05s
>       - **Splits into (CamoRemoval)** fraction 1
>         - **Projectile (CamoRemoval)** pierce 50
>           - **Lifetime** lasts 0.05s
>           - **RemoveBloonModifiers** cleanse Regen yes · cleanse Camo yes
>       - **Splits into** fraction 1
>         - **Projectile (Explosion)** pierce 25
>           - **Damage** damage 2 · max damage ∞
>           - **Lifetime** lasts 0.05s
>           - **RemoveBloonModifiers** cleanse Fortified yes · cleanse Only If Damaged yes · bloon Tag Exclude List Zomg, Bad, Ddt
>           - **ChipMapBasedObject** chip Tag ChipCaveMonkey
>       - **Splits into (NormalBurn)** fraction 1
>         - **Projectile (NormalBurn)** pierce 25
>           - **FilterOutTag** tag Moabs
>           - **Applies to bloon** layers ∞ · lasts 3.85s · apply Only If Damaged yes
>             - **Damage over time** damage 5 · every 0.75
>           - **Lifetime** lasts 0.05s
>             - **FilterOutTag** tag Moabs
>       - **Splits into (MoabBurn)** fraction 1
>         - **Projectile (MoabBurn)** pierce 25
>           - **FilterWithTag** moab Tag yes · tag Moabs · has Moab Tag yes
>           - **Applies to bloon** layers ∞ · lasts 3.85s · apply Only If Damaged yes
>             - **Damage over time** damage 100 · every 0.75
>           - **Lifetime** lasts 0.05s
>             - **FilterWithTag** moab Tag yes · tag Moabs · has Moab Tag yes
>       - **Splits into (WallOfFire)** fraction 1
>         - **Projectile (WallOfFire)** pierce 20
>           - **Lifetime** lasts 4.5s
>           - **Damage** damage 1 · can't damage Purple
>           - **RefreshPierce** every 0.1
>           - **ClearHitBloons** every 0.1
%% col-end %%
