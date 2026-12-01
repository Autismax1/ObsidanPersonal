---
tags:
  - btd6/tower
  - btd6/tower/primary
category: "Primary"
cost: 375
cost_hard: 405
range: 40
damage: 1
pierce: 22
cooldown: 1.5
camo: false
cant_damage:
  - Black
path_1:
  - Bigger Bombs
  - Heavy Bombs
  - Really Big Bombs
  - Bloon Impact
  - Bloon Crush
path_2:
  - Faster Reload
  - Missile Launcher
  - MOAB Mauler
  - MOAB Assassin
  - MOAB Eliminator
path_3:
  - Extra Range
  - Frag Bombs
  - Cluster Bombs
  - Recursive Cluster
  - Bomb Blitz
paragon: "Ballistic Obliteration Missile Bunker"
---

# Bomb Shooter

[[Bloons TD 6]] › [[Towers]] · **Primary** · game data v57.4

> [!summary] At a glance
> *Launches a powerful bomb at the Bloons. Slow rate of fire but affects a radius around the explosion.*
> **Cost** **$375** · E $320 · H $405 · I $450 ([[Costs and XP|difficulty prices]])
> **Placed on** land · **Range** 40 · **Damage** 1 · **Pierce** 22 · **Cooldown** 1.5s · **Camo** ✗ · **Can't damage** Black ([[Damage and Immunities|types]])

%% col-start %%
%% col-break:50,b:blue-soft,sb:1,bc:blue %%
**Base stats** (0-0-0)
- **Tower** range 40
- **Attack** camo ✗
  - **Weapon** cooldown 1.5s
    - **Projectile** max pierce 1 · pierce 1
      - **Travel** speed 180 · lasts 0.6s
        - **Projectile (Explosion)** pierce 22 · can Collision Be Blocked By Map Los yes
          - **Damage** damage 1 · can't damage Black
          - **Lifetime** rounds 1 · lasts 0.1s
%% col-break:50,b:green-soft,sb:1,bc:green %%
**Upgrades** (Medium price, cumulative incl. tower)
- **Path 1** Bigger Bombs $250 → Heavy Bombs $650 → Really Big Bombs $1,100 → Bloon Impact $2,800 → Bloon Crush $55,000
  total for 500: $60,175
- **Path 2** Faster Reload $250 → Missile Launcher $400 → MOAB Mauler $1,000 → MOAB Assassin $3,450 → MOAB Eliminator $26,000
  total for 050: $31,475
- **Path 3** Extra Range $200 → Frag Bombs $300 → Cluster Bombs $700 → Recursive Cluster $2,500 → Bomb Blitz $30,000
  total for 005: $34,075
- **Paragon** [[#Paragon|Ballistic Obliteration Missile Bunker]] $650,000
%% col-end %%

Stats below are each tier on its own path (crosspaths change them further; the game shows those). Values: range in game units, cooldown in seconds between attacks, speed in units/s. Read [[Reading Stat Blocks]] for the terms.

## Path 1

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 1 · Bigger Bombs**
**$250** · E $215 · H $270 · I $300
Total $625 · XP to unlock 200
*Shoots larger bombs, they have a larger blast area and more popping power.*
%% col-break:68 %%
**Changes** (100)
- **Attack › Weapon › Projectile › On hit › Projectile (Explosion)**: pierce 22 → pierce 28
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 2 · Heavy Bombs**
**$650** · E $555 · H $700 · I $780
Total $1,275 · XP to unlock 1,000
*Heavy duty bombs can smash through 2 layers of Bloon at once and pop more Bloons.*
%% col-break:68 %%
**Changes** (200)
- **Attack › Weapon › Projectile › On hit › Projectile (Explosion)**: pierce 28 → pierce 38
- **Attack › Weapon › Projectile › On hit › Projectile (Explosion) › Damage**: damage 1 → damage 2
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 3 · Really Big Bombs**
**$1,100** · E $935 · H $1,190 · I $1,320
Total $2,375 · XP to unlock 3,000
*Huge bombs deal greater damage in a large area and knock Bloons back along the path.*
%% col-break:68 %%
**Changes** (300)
- **Attack › Weapon › Projectile › On hit › Projectile (Explosion)**: pierce 38 → pierce 80
- **Attack › Weapon › Projectile › On hit › Projectile (Explosion) › Damage**: damage 2 → damage 4
- new **Attack › Weapon › Projectile › On hit › Projectile (Explosion) › PushBack**: push Amount 20 · only If Damaged yes

> [!abstract]- Full stats at 300
> - **Tower** range 40
> - **Attack** camo ✗
>   - **Weapon** cooldown 1.5s
>     - **Projectile** max pierce 1 · pierce 1
>       - **Travel** speed 180 · lasts 0.6s
>         - **Projectile (Explosion)** pierce 80 · can Collision Be Blocked By Map Los yes
>           - **Damage** damage 4 · can't damage Black
>           - **Lifetime** rounds 1 · lasts 0.1s
>           - **PushBack** push Amount 20 · only If Damaged yes
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 4 · Bloon Impact**
**$2,800** · E $2,380 · H $3,025 · I $3,360
Total $5,175 · XP to unlock 10,000
*Explosions become so violent Bloons are stunned for a short time when they are hit. Range is increased and frags are even more effective.*
%% col-break:68 %%
**Changes** (400)
- **Tower**: range 40 → range 43
- new **Attack › Weapon › Projectile › On hit › Projectile (Explosion) › FilterBloonIfDamageType**: if Cant Hit Bloon Properties 2
- new **Attack › Weapon › Projectile › On hit › Projectile (Explosion) › Slow**: layers ∞ · lasts 1.4s
- new **Attack › Weapon › Projectile › On hit › Projectile (Explosion) › Filter › FilterBloonIfDamageType**: if Cant Hit Bloon Properties 2
- new **Attack › Weapon › Projectile › On hit › Projectile (Explosion) › SlowModifierForTag**: tag Moabs · slow Id Stun:Weak · slow Multiplier 1 · prevent Mutation yes

> [!abstract]- Full stats at 400
> - **Tower** range 43
> - **Attack** camo ✗
>   - **Weapon** cooldown 1.5s
>     - **Projectile** max pierce 1 · pierce 1
>       - **Travel** speed 180 · lasts 0.6s
>         - **Projectile (Explosion)** pierce 80 · can Collision Be Blocked By Map Los yes
>           - **FilterBloonIfDamageType** if Cant Hit Bloon Properties 2
>           - **Slow** layers ∞ · lasts 1.4s
>           - **Damage** damage 4 · can't damage Black
>           - **Lifetime** rounds 1 · lasts 0.1s
>             - **FilterBloonIfDamageType** if Cant Hit Bloon Properties 2
>           - **SlowModifierForTag** tag Moabs · slow Id Stun:Weak · slow Multiplier 1 · prevent Mutation yes
>           - **PushBack** push Amount 20 · only If Damaged yes
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 5 · Bloon Crush**
**$55,000** · E $46,750 · H $59,400 · I $66,000
Total $60,175 · XP to unlock 37,500
*Bloon shattering explosions do massive damage and can stun MOAB-Class Bloons.*
%% col-break:68 %%
**Changes** (500)
- **Attack › Weapon › Projectile › On hit › Projectile (Explosion) › Slow**: lasts 1.4s → lasts 2s
- **Attack › Weapon › Projectile › On hit › Projectile (Explosion) › Damage**: damage 4 → damage 24 · ~~can't damage Black~~
- **Attack › Weapon › Projectile › On hit › Projectile (Explosion) › PushBack**: multiplier MOAB 0.25 · multiplier BFB 0.25 · multiplier DDT 0.25 · multiplier ZOMG 0.25
- removed **Attack › Weapon › Projectile › On hit › Projectile (Explosion) › FilterBloonIfDamageType**
- removed **Attack › Weapon › Projectile › On hit › Projectile (Explosion) › Filter › FilterBloonIfDamageType**
- removed **Attack › Weapon › Projectile › On hit › Projectile (Explosion) › SlowModifierForTag**

> [!abstract]- Full stats at 500
> - **Tower** range 43
> - **Attack** camo ✗
>   - **Weapon** cooldown 1.5s
>     - **Projectile** max pierce 1 · pierce 1
>       - **Travel** speed 180 · lasts 0.6s
>         - **Projectile (Explosion)** pierce 80 · can Collision Be Blocked By Map Los yes
>           - **Slow** layers ∞ · lasts 2s
>           - **Damage** damage 24
>           - **Lifetime** rounds 1 · lasts 0.1s
>           - **PushBack** push Amount 20 · multiplier MOAB 0.25 · multiplier BFB 0.25 · multiplier DDT 0.25 · multiplier ZOMG 0.25 · only If Damaged yes
%% col-end %%

## Path 2

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 1 · Faster Reload**
**$250** · E $215 · H $270 · I $300
Total $625 · XP to unlock 180
*Reloads faster.*
%% col-break:68 %%
**Changes** (010)
- **Attack › Weapon**: cooldown 1.5s → cooldown 1.125s
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 2 · Missile Launcher**
**$400** · E $340 · H $430 · I $480
Total $1,025 · XP to unlock 650
*Exchanges bombs for missiles, which fire faster, fly faster, and increase range.*
%% col-break:68 %%
**Changes** (020)
- **Tower**: range 40 → range 44
- **Attack › Weapon**: cooldown 1.125s → cooldown 0.825s
- **Attack › Weapon › Projectile › Travel**: speed 180 → speed 270
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 3 · MOAB Mauler**
**$1,000** · E $850 · H $1,080 · I $1,200
Total $2,025 · XP to unlock 2,700
*MOAB Maulers do much more damage to MOAB-Class Bloons.*
%% col-break:68 %%
**Changes** (030)
- **Tower**: range 44 → range 49
- new **Attack › Weapon › Projectile › On hit › Projectile (Explosion) › Bonus damage (Moabs)**: +15 damage vs Moabs

> [!abstract]- Full stats at 030
> - **Tower** range 49
> - **Attack** camo ✗
>   - **Weapon** cooldown 0.825s
>     - **Projectile** max pierce 1 · pierce 1
>       - **Travel** speed 270 · lasts 0.6s
>         - **Projectile (Explosion)** pierce 22 · can Collision Be Blocked By Map Los yes
>           - **Damage** damage 1 · can't damage Black
>           - **Lifetime** rounds 1 · lasts 0.1s
>           - **Bonus damage (Moabs)** +15 damage vs Moabs
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 4 · MOAB Assassin**
**$3,450** · E $2,935 · H $3,725 · I $4,140
Total $5,475 · XP to unlock 10,000
*Assassinate MOAB Ability: Special missile flies out and does massive damage to MOAB class Bloons. Regular attack range and MOAB-class damage also increased.*
%% col-break:68 %%
**Changes** (040)
- **Tower**: range 49 → range 54
- **Attack › Weapon › Projectile › On hit › Projectile (Explosion) › Bonus damage (Moabs)**: +15 damage vs Moabs → +30 damage vs Moabs
- new **Ability (Assassinate MOAB)**: cooldown 30s
- new **Ability (Assassinate MOAB) › Activates attack › Attack (Boom)**: camo ✗ · range 400 · attack Through Walls yes
- new **Ability (Assassinate MOAB) › Activates attack › Attack (Boom) › Weapon**: cooldown 99999s
- new **Ability (Assassinate MOAB) › Activates attack › Attack (Boom) › Weapon › Projectile**: max pierce 1 · pierce 1
- new **Ability (Assassinate MOAB) › Activates attack › Attack (Boom) › Weapon › Projectile › FilterWithTag**: moab Tag yes · tag Moabs · has Moab Tag yes
- new **Ability (Assassinate MOAB) › Activates attack › Attack (Boom) › Weapon › Projectile › Travel**: speed 500 · lasts 1.8s
- new **Ability (Assassinate MOAB) › Activates attack › Attack (Boom) › Weapon › Projectile › On hit**: pass On Collided With yes
- new **Ability (Assassinate MOAB) › Activates attack › Attack (Boom) › Weapon › Projectile › On hit › Projectile (Explosion)**: pierce 100 · can Collision Be Blocked By Map Los yes
- new **Ability (Assassinate MOAB) › Activates attack › Attack (Boom) › Weapon › Projectile › On hit › Projectile (Explosion) › Damage**: damage 3 · can't damage Black
- new **Ability (Assassinate MOAB) › Activates attack › Attack (Boom) › Weapon › Projectile › On hit › Projectile (Explosion) › Lifetime**: lasts 0.1s
- new **Ability (Assassinate MOAB) › Activates attack › Attack (Boom) › Weapon › Projectile › On hit › Projectile (Explosion) › Bonus damage ()**: damage Multiplier 1
- new **Ability (Assassinate MOAB) › Activates attack › Attack (Boom) › Weapon › Projectile › Seeking**: distance 2000 · track New Targets yes · max Seek Angle 360 · ignore Seek Angle yes · turn Rate 360
- new **Ability (Assassinate MOAB) › Activates attack › Attack (Boom) › Weapon › Projectile › Filter › FilterWithTag**: moab Tag yes · tag Moabs · has Moab Tag yes
- new **Ability (Assassinate MOAB) › Activates attack › Attack (Boom) › Weapon › Projectile › Damage**: damage 750 · override Distribute Blocker yes · can't damage Black
- new **Ability (Assassinate MOAB) › Activates attack › Attack (Boom) › Filter › FilterBloonIfDamageType**: if Cant Hit Bloon Properties 2
- new **Ability (Assassinate MOAB) › Activates attack › Attack (Boom) › Filter › FilterBloonIfDamageType › Damage**: damage 750 · override Distribute Blocker yes · can't damage Black

> [!abstract]- Full stats at 040
> - **Tower** range 54
> - **Attack** camo ✗
>   - **Weapon** cooldown 0.825s
>     - **Projectile** max pierce 1 · pierce 1
>       - **Travel** speed 270 · lasts 0.6s
>         - **Projectile (Explosion)** pierce 22 · can Collision Be Blocked By Map Los yes
>           - **Damage** damage 1 · can't damage Black
>           - **Lifetime** rounds 1 · lasts 0.1s
>           - **Bonus damage (Moabs)** +30 damage vs Moabs
> - **Ability (Assassinate MOAB)** cooldown 30s
>     - **Attack (Boom)** camo ✗ · range 400 · attack Through Walls yes
>       - **Weapon** cooldown 99999s
>         - **Projectile** max pierce 1 · pierce 1
>           - **FilterWithTag** moab Tag yes · tag Moabs · has Moab Tag yes
>           - **Travel** speed 500 · lasts 1.8s
>           - **On hit** pass On Collided With yes
>             - **Projectile (Explosion)** pierce 100 · can Collision Be Blocked By Map Los yes
>               - **Damage** damage 3 · can't damage Black
>               - **Lifetime** lasts 0.1s
>               - **Bonus damage ()** damage Multiplier 1
>           - **Seeking** distance 2000 · track New Targets yes · max Seek Angle 360 · ignore Seek Angle yes · turn Rate 360
>             - **FilterWithTag** moab Tag yes · tag Moabs · has Moab Tag yes
>           - **Damage** damage 750 · override Distribute Blocker yes · can't damage Black
>         - **FilterBloonIfDamageType** if Cant Hit Bloon Properties 2
>           - **Damage** damage 750 · override Distribute Blocker yes · can't damage Black
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 5 · MOAB Eliminator**
**$26,000** · E $22,100 · H $28,080 · I $31,200
Total $31,475 · XP to unlock 35,000
*Massive damage to MOABs and Assassinate ability deals 6x damage with a short cooldown.*
%% col-break:68 %%
**Changes** (050)
- **Attack › Weapon › Projectile › On hit › Projectile (Explosion) › Bonus damage (Moabs)**: +30 damage vs Moabs → +99 damage vs Moabs
- new **Ability (Moab Eliminator)**: cooldown 10s
- new **Ability (Moab Eliminator) › Activates attack › Attack (Boom)**: camo ✗ · range 400 · attack Through Walls yes
- new **Ability (Moab Eliminator) › Activates attack › Attack (Boom) › Weapon**: cooldown 99999s
- new **Ability (Moab Eliminator) › Activates attack › Attack (Boom) › Weapon › Projectile**: max pierce 1 · pierce 1
- new **Ability (Moab Eliminator) › Activates attack › Attack (Boom) › Weapon › Projectile › FilterWithTag**: moab Tag yes · tag Moabs · has Moab Tag yes
- new **Ability (Moab Eliminator) › Activates attack › Attack (Boom) › Weapon › Projectile › Travel**: speed 500 · lasts 1.8s
- new **Ability (Moab Eliminator) › Activates attack › Attack (Boom) › Weapon › Projectile › On hit**: pass On Collided With yes
- new **Ability (Moab Eliminator) › Activates attack › Attack (Boom) › Weapon › Projectile › On hit › Projectile (Explosion)**: pierce 100 · can Collision Be Blocked By Map Los yes
- new **Ability (Moab Eliminator) › Activates attack › Attack (Boom) › Weapon › Projectile › On hit › Projectile (Explosion) › Damage**: damage 3 · can't damage Black
- new **Ability (Moab Eliminator) › Activates attack › Attack (Boom) › Weapon › Projectile › On hit › Projectile (Explosion) › Lifetime**: lasts 0.1s
- new **Ability (Moab Eliminator) › Activates attack › Attack (Boom) › Weapon › Projectile › On hit › Projectile (Explosion) › Bonus damage ()**: damage Multiplier 1
- new **Ability (Moab Eliminator) › Activates attack › Attack (Boom) › Weapon › Projectile › Seeking**: distance 2000 · track New Targets yes · max Seek Angle 360 · ignore Seek Angle yes · turn Rate 360
- new **Ability (Moab Eliminator) › Activates attack › Attack (Boom) › Weapon › Projectile › Filter › FilterWithTag**: moab Tag yes · tag Moabs · has Moab Tag yes
- new **Ability (Moab Eliminator) › Activates attack › Attack (Boom) › Weapon › Projectile › Damage**: damage 4500 · override Distribute Blocker yes · can't damage Black
- new **Ability (Moab Eliminator) › Activates attack › Attack (Boom) › Filter › FilterBloonIfDamageType**: if Cant Hit Bloon Properties 2
- new **Ability (Moab Eliminator) › Activates attack › Attack (Boom) › Filter › FilterBloonIfDamageType › Damage**: damage 4500 · override Distribute Blocker yes · can't damage Black
- removed **Ability (Assassinate MOAB)**
- removed **Ability (Assassinate MOAB) › Activates attack › Attack (Boom)**
- removed **Ability (Assassinate MOAB) › Activates attack › Attack (Boom) › Weapon**
- removed **Ability (Assassinate MOAB) › Activates attack › Attack (Boom) › Weapon › Projectile**
- removed **Ability (Assassinate MOAB) › Activates attack › Attack (Boom) › Weapon › Projectile › FilterWithTag**
- removed **Ability (Assassinate MOAB) › Activates attack › Attack (Boom) › Weapon › Projectile › Travel**
- removed **Ability (Assassinate MOAB) › Activates attack › Attack (Boom) › Weapon › Projectile › On hit**
- removed **Ability (Assassinate MOAB) › Activates attack › Attack (Boom) › Weapon › Projectile › On hit › Projectile (Explosion)**
- removed **Ability (Assassinate MOAB) › Activates attack › Attack (Boom) › Weapon › Projectile › On hit › Projectile (Explosion) › Damage**
- removed **Ability (Assassinate MOAB) › Activates attack › Attack (Boom) › Weapon › Projectile › On hit › Projectile (Explosion) › Lifetime**
- removed **Ability (Assassinate MOAB) › Activates attack › Attack (Boom) › Weapon › Projectile › On hit › Projectile (Explosion) › Bonus damage ()**
- removed **Ability (Assassinate MOAB) › Activates attack › Attack (Boom) › Weapon › Projectile › Seeking**
- removed **Ability (Assassinate MOAB) › Activates attack › Attack (Boom) › Weapon › Projectile › Filter › FilterWithTag**
- removed **Ability (Assassinate MOAB) › Activates attack › Attack (Boom) › Weapon › Projectile › Damage**
- removed **Ability (Assassinate MOAB) › Activates attack › Attack (Boom) › Filter › FilterBloonIfDamageType**
- removed **Ability (Assassinate MOAB) › Activates attack › Attack (Boom) › Filter › FilterBloonIfDamageType › Damage**

> [!abstract]- Full stats at 050
> - **Tower** range 54
> - **Attack** camo ✗
>   - **Weapon** cooldown 0.825s
>     - **Projectile** max pierce 1 · pierce 1
>       - **Travel** speed 270 · lasts 0.6s
>         - **Projectile (Explosion)** pierce 22 · can Collision Be Blocked By Map Los yes
>           - **Damage** damage 1 · can't damage Black
>           - **Lifetime** rounds 1 · lasts 0.1s
>           - **Bonus damage (Moabs)** +99 damage vs Moabs
> - **Ability (Moab Eliminator)** cooldown 10s
>     - **Attack (Boom)** camo ✗ · range 400 · attack Through Walls yes
>       - **Weapon** cooldown 99999s
>         - **Projectile** max pierce 1 · pierce 1
>           - **FilterWithTag** moab Tag yes · tag Moabs · has Moab Tag yes
>           - **Travel** speed 500 · lasts 1.8s
>           - **On hit** pass On Collided With yes
>             - **Projectile (Explosion)** pierce 100 · can Collision Be Blocked By Map Los yes
>               - **Damage** damage 3 · can't damage Black
>               - **Lifetime** lasts 0.1s
>               - **Bonus damage ()** damage Multiplier 1
>           - **Seeking** distance 2000 · track New Targets yes · max Seek Angle 360 · ignore Seek Angle yes · turn Rate 360
>             - **FilterWithTag** moab Tag yes · tag Moabs · has Moab Tag yes
>           - **Damage** damage 4500 · override Distribute Blocker yes · can't damage Black
>         - **FilterBloonIfDamageType** if Cant Hit Bloon Properties 2
>           - **Damage** damage 4500 · override Distribute Blocker yes · can't damage Black
%% col-end %%

## Path 3

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 1 · Extra Range**
**$200** · E $170 · H $215 · I $240
Total $575 · XP to unlock 150
*Increases attack range.*
%% col-break:68 %%
**Changes** (001)
- **Tower**: range 40 → range 52
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 2 · Frag Bombs**
**$300** · E $255 · H $325 · I $360
Total $875 · XP to unlock 600
*Explosions throw out sharp fragments that can pop more Bloons.*
%% col-break:68 %%
**Changes** (002)
- **Tower**: range 52 → range 54
- new **Attack › Weapon › Projectile › On hit (frag)**: pass On Collided With yes
- new **Attack › Weapon › Projectile › On hit (frag) › Projectile (Frag)**: pierce 2
- new **Attack › Weapon › Projectile › On hit (frag) › Projectile (Frag) › Damage**: damage 1 · can't damage Lead, Frozen
- new **Attack › Weapon › Projectile › On hit (frag) › Projectile (Frag) › Travel**: speed 300 · lasts 0.1667s
- new **Attack › Weapon › Projectile › On hit (frag) › Projectile (Frag) › CollideExtraPierceReduction**: extra Amount 1 · destroy Projectile If Pierce Not Enough yes
- new **Attack › Weapon › Projectile › On hit (frag) › Emission**: spread 360° · count 8
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 3 · Cluster Bombs**
**$700** · E $595 · H $755 · I $840
Total $1,575 · XP to unlock 2,500
*Throws out secondary bombs instead of sharp fragments every shot.*
%% col-break:68 %%
**Changes** (003)
- new **Attack › Weapon › Projectile › On hit (frag) › Projectile (Cluster)**: max pierce 1 · pierce 1
- new **Attack › Weapon › Projectile › On hit (frag) › Projectile (Cluster) › Splits into**: fraction 1
- new **Attack › Weapon › Projectile › On hit (frag) › Projectile (Cluster) › Splits into › Projectile (Explosion)**: pierce 8 · can Collision Be Blocked By Map Los yes
- new **Attack › Weapon › Projectile › On hit (frag) › Projectile (Cluster) › Splits into › Projectile (Explosion) › Damage**: damage 1 · can't damage Black
- new **Attack › Weapon › Projectile › On hit (frag) › Projectile (Cluster) › Splits into › Projectile (Explosion) › Lifetime**: rounds 1 · lasts 0.1s
- new **Attack › Weapon › Projectile › On hit (frag) › Projectile (Cluster) › RandomRangeTravelStrait**: min Range 22 · max Range 40 · speed 130
- removed **Attack › Weapon › Projectile › On hit (frag) › Projectile (Frag)**
- removed **Attack › Weapon › Projectile › On hit (frag) › Projectile (Frag) › Damage**
- removed **Attack › Weapon › Projectile › On hit (frag) › Projectile (Frag) › Travel**
- removed **Attack › Weapon › Projectile › On hit (frag) › Projectile (Frag) › CollideExtraPierceReduction**

> [!abstract]- Full stats at 003
> - **Tower** range 54
> - **Attack** camo ✗
>   - **Weapon** cooldown 1.5s
>     - **Projectile** max pierce 1 · pierce 1
>       - **Travel** speed 180 · lasts 0.6s
>         - **Projectile (Explosion)** pierce 22 · can Collision Be Blocked By Map Los yes
>           - **Damage** damage 1 · can't damage Black
>           - **Lifetime** rounds 1 · lasts 0.1s
>       - **On hit (frag)** pass On Collided With yes
>         - **Projectile (Cluster)** max pierce 1 · pierce 1
>           - **Splits into** fraction 1
>             - **Projectile (Explosion)** pierce 8 · can Collision Be Blocked By Map Los yes
>               - **Damage** damage 1 · can't damage Black
>               - **Lifetime** rounds 1 · lasts 0.1s
>           - **RandomRangeTravelStrait** min Range 22 · max Range 40 · speed 130
>         - **Emission** spread 360° · count 8
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 4 · Recursive Cluster**
**$2,500** · E $2,125 · H $2,700 · I $3,000
Total $4,075 · XP to unlock 10,000
*Every second shot the cluster bombs send out more cluster bombs for even more destruction.*
%% col-break:68 %%
**Changes** (004)
- **Attack › Weapon › Projectile › On hit › Projectile (Explosion) › Damage**: damage 1 → damage 2
- **Attack › Weapon › Projectile › On hit (frag) › Projectile (Cluster) › Splits into › Projectile (Explosion) › Damage**: damage 1 → damage 2
- new **Attack › Weapon › AlternateProjectile**: every 2
- new **Attack › Weapon › AlternateProjectile › Projectile (Recursive)**: max pierce 1 · pierce 1
- new **Attack › Weapon › AlternateProjectile › Projectile (Recursive) › Travel**: speed 180 · lasts 0.6s
- new **Attack › Weapon › AlternateProjectile › Projectile (Recursive) › Splits into**: fraction 1
- new **Attack › Weapon › AlternateProjectile › Projectile (Recursive) › Splits into › Projectile (Explosion)**: pierce 18
- new **Attack › Weapon › AlternateProjectile › Projectile (Recursive) › Splits into › Projectile (Explosion) › Damage**: damage 2 · can't damage Black
- new **Attack › Weapon › AlternateProjectile › Projectile (Recursive) › Splits into › Projectile (Explosion) › Lifetime**: rounds 1 · lasts 0.05s
- new **Attack › Weapon › AlternateProjectile › Projectile (Recursive) › Splits into (frag)**: fraction 1
- new **Attack › Weapon › AlternateProjectile › Projectile (Recursive) › Splits into (frag) › Projectile (Cluster)**: max pierce 1 · pierce 1
- new **Attack › Weapon › AlternateProjectile › Projectile (Recursive) › Splits into (frag) › Projectile (Cluster) › RandomRangeTravelStrait**: min Range 20 · max Range 30 · speed 130
- new **Attack › Weapon › AlternateProjectile › Projectile (Recursive) › Splits into (frag) › Projectile (Cluster) › Splits into (explo)**: fraction 1
- new **Attack › Weapon › AlternateProjectile › Projectile (Recursive) › Splits into (frag) › Projectile (Cluster) › Splits into (explo) › Projectile (Explosion)**: pierce 8
- new **Attack › Weapon › AlternateProjectile › Projectile (Recursive) › Splits into (frag) › Projectile (Cluster) › Splits into (explo) › Projectile (Explosion) › Damage**: damage 2 · can't damage Black
- new **Attack › Weapon › AlternateProjectile › Projectile (Recursive) › Splits into (frag) › Projectile (Cluster) › Splits into (explo) › Projectile (Explosion) › Lifetime**: rounds 1 · lasts 0.05s
- new **Attack › Weapon › AlternateProjectile › Projectile (Recursive) › Splits into (frag) › Projectile (Cluster) › Splits into (fragExploProj)**: fraction 1
- new **Attack › Weapon › AlternateProjectile › Projectile (Recursive) › Splits into (frag) › Projectile (Cluster) › Splits into (fragExploProj) › Projectile (SecondCluster)**: max pierce 1 · pierce 1
- new **Attack › Weapon › AlternateProjectile › Projectile (Recursive) › Splits into (frag) › Projectile (Cluster) › Splits into (fragExploProj) › Projectile (SecondCluster) › Lifetime**: rounds 1 · lasts 0.45s
- new **Attack › Weapon › AlternateProjectile › Projectile (Recursive) › Splits into (frag) › Projectile (Cluster) › Splits into (fragExploProj) › Projectile (SecondCluster) › Splits into**: fraction 1
- new **Attack › Weapon › AlternateProjectile › Projectile (Recursive) › Splits into (frag) › Projectile (Cluster) › Splits into (fragExploProj) › Projectile (SecondCluster) › Splits into › Projectile (Explosion)**: pierce 24
- new **Attack › Weapon › AlternateProjectile › Projectile (Recursive) › Splits into (frag) › Projectile (Cluster) › Splits into (fragExploProj) › Projectile (SecondCluster) › Splits into › Projectile (Explosion) › Damage**: damage 2 · can't damage Black
- new **Attack › Weapon › AlternateProjectile › Projectile (Recursive) › Splits into (frag) › Projectile (Cluster) › Splits into (fragExploProj) › Projectile (SecondCluster) › Splits into › Projectile (Explosion) › Lifetime**: rounds 1 · lasts 0.05s
- new **Attack › Weapon › AlternateProjectile › Projectile (Recursive) › Splits into (frag) › Emission**: spread 360° · count 8

> [!abstract]- Full stats at 004
> - **Tower** range 54
> - **Attack** camo ✗
>   - **Weapon** cooldown 1.5s
>     - **Projectile** max pierce 1 · pierce 1
>       - **Travel** speed 180 · lasts 0.6s
>         - **Projectile (Explosion)** pierce 22 · can Collision Be Blocked By Map Los yes
>           - **Damage** damage 2 · can't damage Black
>           - **Lifetime** rounds 1 · lasts 0.1s
>       - **On hit (frag)** pass On Collided With yes
>         - **Projectile (Cluster)** max pierce 1 · pierce 1
>           - **Splits into** fraction 1
>             - **Projectile (Explosion)** pierce 8 · can Collision Be Blocked By Map Los yes
>               - **Damage** damage 2 · can't damage Black
>               - **Lifetime** rounds 1 · lasts 0.1s
>           - **RandomRangeTravelStrait** min Range 22 · max Range 40 · speed 130
>         - **Emission** spread 360° · count 8
>     - **AlternateProjectile** every 2
>       - **Projectile (Recursive)** max pierce 1 · pierce 1
>         - **Travel** speed 180 · lasts 0.6s
>         - **Splits into** fraction 1
>           - **Projectile (Explosion)** pierce 18
>             - **Damage** damage 2 · can't damage Black
>             - **Lifetime** rounds 1 · lasts 0.05s
>         - **Splits into (frag)** fraction 1
>           - **Projectile (Cluster)** max pierce 1 · pierce 1
>             - **RandomRangeTravelStrait** min Range 20 · max Range 30 · speed 130
>             - **Splits into (explo)** fraction 1
>               - **Projectile (Explosion)** pierce 8
>                 - **Damage** damage 2 · can't damage Black
>                 - **Lifetime** rounds 1 · lasts 0.05s
>             - **Splits into (fragExploProj)** fraction 1
>               - **Projectile (SecondCluster)** max pierce 1 · pierce 1
>                 - **Lifetime** rounds 1 · lasts 0.45s
>                 - **Splits into** fraction 1
>                   - **Projectile (Explosion)** pierce 24
>                     - **Damage** damage 2 · can't damage Black
>                     - **Lifetime** rounds 1 · lasts 0.05s
>           - **Emission** spread 360° · count 8
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 5 · Bomb Blitz**
**$30,000** · E $25,500 · H $32,400 · I $36,000
Total $34,075 · XP to unlock 25,000
*Deals much more damage and gains the passive Bomb Storm Ability - when lives would be lost, the Bomb Storm automatically triggers, which destroys all but the biggest of Bloons.*
%% col-break:68 %%
**Changes** (005)
- **Attack › Weapon**: cooldown 1.5s → cooldown 0.9s
- new **Attack › Weapon › Projectile (Recursive)**: max pierce 1 · pierce 1
- new **Attack › Weapon › Projectile (Recursive) › Travel**: speed 180 · lasts 0.6s
- new **Attack › Weapon › Projectile (Recursive) › Splits into**: fraction 1
- new **Attack › Weapon › Projectile (Recursive) › Splits into › Projectile (Explosion)**: pierce 18
- new **Attack › Weapon › Projectile (Recursive) › Splits into › Projectile (Explosion) › Damage**: damage 5 · can't damage Black
- new **Attack › Weapon › Projectile (Recursive) › Splits into › Projectile (Explosion) › Lifetime**: rounds 1 · lasts 0.05s
- new **Attack › Weapon › Projectile (Recursive) › Splits into (frag)**: fraction 1
- new **Attack › Weapon › Projectile (Recursive) › Splits into (frag) › Projectile (Cluster)**: max pierce 1 · pierce 1
- new **Attack › Weapon › Projectile (Recursive) › Splits into (frag) › Projectile (Cluster) › RandomRangeTravelStrait**: min Range 20 · max Range 30 · speed 130
- new **Attack › Weapon › Projectile (Recursive) › Splits into (frag) › Projectile (Cluster) › Splits into (explo)**: fraction 1
- new **Attack › Weapon › Projectile (Recursive) › Splits into (frag) › Projectile (Cluster) › Splits into (explo) › Projectile (Explosion)**: pierce 8
- new **Attack › Weapon › Projectile (Recursive) › Splits into (frag) › Projectile (Cluster) › Splits into (explo) › Projectile (Explosion) › Damage**: damage 5 · can't damage Black
- new **Attack › Weapon › Projectile (Recursive) › Splits into (frag) › Projectile (Cluster) › Splits into (explo) › Projectile (Explosion) › Lifetime**: rounds 1 · lasts 0.05s
- new **Attack › Weapon › Projectile (Recursive) › Splits into (frag) › Projectile (Cluster) › Splits into (fragExploProj)**: fraction 1
- new **Attack › Weapon › Projectile (Recursive) › Splits into (frag) › Projectile (Cluster) › Splits into (fragExploProj) › Projectile (SecondCluster)**: max pierce 1 · pierce 1
- new **Attack › Weapon › Projectile (Recursive) › Splits into (frag) › Projectile (Cluster) › Splits into (fragExploProj) › Projectile (SecondCluster) › Lifetime**: rounds 1 · lasts 0.45s
- new **Attack › Weapon › Projectile (Recursive) › Splits into (frag) › Projectile (Cluster) › Splits into (fragExploProj) › Projectile (SecondCluster) › Splits into**: fraction 1
- new **Attack › Weapon › Projectile (Recursive) › Splits into (frag) › Projectile (Cluster) › Splits into (fragExploProj) › Projectile (SecondCluster) › Splits into › Projectile (Explosion)**: pierce 24
- new **Attack › Weapon › Projectile (Recursive) › Splits into (frag) › Projectile (Cluster) › Splits into (fragExploProj) › Projectile (SecondCluster) › Splits into › Projectile (Explosion) › Damage**: damage 5 · can't damage Black
- new **Attack › Weapon › Projectile (Recursive) › Splits into (frag) › Projectile (Cluster) › Splits into (fragExploProj) › Projectile (SecondCluster) › Splits into › Projectile (Explosion) › Lifetime**: rounds 1 · lasts 0.05s
- new **Attack › Weapon › Projectile (Recursive) › Splits into (frag) › Emission**: spread 360° · count 8
- new **Ability (Bomb Blitz)**: activate On Pre Leak yes · activate On Lives Lost yes · cooldown 60s
- new **Ability (Bomb Blitz) › AbilityDamageAll (DamageAllBfbUp)**: damage 2000 · inclusive yes
- new **Ability (Bomb Blitz) › AbilityDamageAll (DamageAllBelowBfb)**: damage ∞
- removed **Attack › Weapon › Projectile**
- removed **Attack › Weapon › Projectile › Travel**
- removed **Attack › Weapon › Projectile › On hit › Projectile (Explosion)**
- removed **Attack › Weapon › Projectile › On hit › Projectile (Explosion) › Damage**
- removed **Attack › Weapon › Projectile › On hit › Projectile (Explosion) › Lifetime**
- removed **Attack › Weapon › Projectile › On hit (frag)**
- removed **Attack › Weapon › Projectile › On hit (frag) › Projectile (Cluster)**
- removed **Attack › Weapon › Projectile › On hit (frag) › Projectile (Cluster) › Splits into**
- removed **Attack › Weapon › Projectile › On hit (frag) › Projectile (Cluster) › Splits into › Projectile (Explosion)**
- removed **Attack › Weapon › Projectile › On hit (frag) › Projectile (Cluster) › Splits into › Projectile (Explosion) › Damage**
- removed **Attack › Weapon › Projectile › On hit (frag) › Projectile (Cluster) › Splits into › Projectile (Explosion) › Lifetime**
- removed **Attack › Weapon › Projectile › On hit (frag) › Projectile (Cluster) › RandomRangeTravelStrait**
- removed **Attack › Weapon › Projectile › On hit (frag) › Emission**
- removed **Attack › Weapon › AlternateProjectile**
- removed **Attack › Weapon › AlternateProjectile › Projectile (Recursive)**
- removed **Attack › Weapon › AlternateProjectile › Projectile (Recursive) › Travel**
- removed **Attack › Weapon › AlternateProjectile › Projectile (Recursive) › Splits into**
- removed **Attack › Weapon › AlternateProjectile › Projectile (Recursive) › Splits into › Projectile (Explosion)**
- removed **Attack › Weapon › AlternateProjectile › Projectile (Recursive) › Splits into › Projectile (Explosion) › Damage**
- removed **Attack › Weapon › AlternateProjectile › Projectile (Recursive) › Splits into › Projectile (Explosion) › Lifetime**
- removed **Attack › Weapon › AlternateProjectile › Projectile (Recursive) › Splits into (frag)**
- removed **Attack › Weapon › AlternateProjectile › Projectile (Recursive) › Splits into (frag) › Projectile (Cluster)**
- removed **Attack › Weapon › AlternateProjectile › Projectile (Recursive) › Splits into (frag) › Projectile (Cluster) › RandomRangeTravelStrait**
- removed **Attack › Weapon › AlternateProjectile › Projectile (Recursive) › Splits into (frag) › Projectile (Cluster) › Splits into (explo)**
- removed **Attack › Weapon › AlternateProjectile › Projectile (Recursive) › Splits into (frag) › Projectile (Cluster) › Splits into (explo) › Projectile (Explosion)**
- removed **Attack › Weapon › AlternateProjectile › Projectile (Recursive) › Splits into (frag) › Projectile (Cluster) › Splits into (explo) › Projectile (Explosion) › Damage**
- removed **Attack › Weapon › AlternateProjectile › Projectile (Recursive) › Splits into (frag) › Projectile (Cluster) › Splits into (explo) › Projectile (Explosion) › Lifetime**
- removed **Attack › Weapon › AlternateProjectile › Projectile (Recursive) › Splits into (frag) › Projectile (Cluster) › Splits into (fragExploProj)**
- removed **Attack › Weapon › AlternateProjectile › Projectile (Recursive) › Splits into (frag) › Projectile (Cluster) › Splits into (fragExploProj) › Projectile (SecondCluster)**
- removed **Attack › Weapon › AlternateProjectile › Projectile (Recursive) › Splits into (frag) › Projectile (Cluster) › Splits into (fragExploProj) › Projectile (SecondCluster) › Lifetime**
- removed **Attack › Weapon › AlternateProjectile › Projectile (Recursive) › Splits into (frag) › Projectile (Cluster) › Splits into (fragExploProj) › Projectile (SecondCluster) › Splits into**
- removed **Attack › Weapon › AlternateProjectile › Projectile (Recursive) › Splits into (frag) › Projectile (Cluster) › Splits into (fragExploProj) › Projectile (SecondCluster) › Splits into › Projectile (Explosion)**
- removed **Attack › Weapon › AlternateProjectile › Projectile (Recursive) › Splits into (frag) › Projectile (Cluster) › Splits into (fragExploProj) › Projectile (SecondCluster) › Splits into › Projectile (Explosion) › Damage**
- removed **Attack › Weapon › AlternateProjectile › Projectile (Recursive) › Splits into (frag) › Projectile (Cluster) › Splits into (fragExploProj) › Projectile (SecondCluster) › Splits into › Projectile (Explosion) › Lifetime**
- removed **Attack › Weapon › AlternateProjectile › Projectile (Recursive) › Splits into (frag) › Emission**

> [!abstract]- Full stats at 005
> - **Tower** range 54
> - **Attack** camo ✗
>   - **Weapon** cooldown 0.9s
>     - **Projectile (Recursive)** max pierce 1 · pierce 1
>       - **Travel** speed 180 · lasts 0.6s
>       - **Splits into** fraction 1
>         - **Projectile (Explosion)** pierce 18
>           - **Damage** damage 5 · can't damage Black
>           - **Lifetime** rounds 1 · lasts 0.05s
>       - **Splits into (frag)** fraction 1
>         - **Projectile (Cluster)** max pierce 1 · pierce 1
>           - **RandomRangeTravelStrait** min Range 20 · max Range 30 · speed 130
>           - **Splits into (explo)** fraction 1
>             - **Projectile (Explosion)** pierce 8
>               - **Damage** damage 5 · can't damage Black
>               - **Lifetime** rounds 1 · lasts 0.05s
>           - **Splits into (fragExploProj)** fraction 1
>             - **Projectile (SecondCluster)** max pierce 1 · pierce 1
>               - **Lifetime** rounds 1 · lasts 0.45s
>               - **Splits into** fraction 1
>                 - **Projectile (Explosion)** pierce 24
>                   - **Damage** damage 5 · can't damage Black
>                   - **Lifetime** rounds 1 · lasts 0.05s
>         - **Emission** spread 360° · count 8
> - **Ability (Bomb Blitz)** activate On Pre Leak yes · activate On Lives Lost yes · cooldown 60s
>   - **AbilityDamageAll (DamageAllBfbUp)** damage 2000 · inclusive yes
>   - **AbilityDamageAll (DamageAllBelowBfb)** damage ∞
%% col-end %%

## Paragon

**Ballistic Obliteration Missile Bunker** · **$650,000** · E $552,500 · H $702,000 · I $780,000
*Cluster explosions, anti-MOAB explosions, Bloon stunning explosions, knockback explosions. BOMB has it all!*
Needs a 5xx, x5x and xx5 of this tower on the map; their worth and pops raise the paragon degree.

> [!abstract]- Full stats (degree 1)
> - **Tower** range 68
> - **ParagonAssetSwap (BombShooter-Paragon)** display Degree 4
> - **ParagonAssetSwap (BombShooter-Paragon) #2** display Degree 5
> - **ParagonAssetSwap (BombShooter-Paragon) #3** display Degree 2
> - **ParagonAssetSwap (BombShooter-Paragon) #4** display Degree 3
> - **ParagonAssetSwap (BombShooter-Paragon) #5** display Degree 4
> - **ParagonAssetSwap (BombShooter-Paragon) #6** display Degree 5
> - **ParagonAssetSwap (BombShooter-Paragon) #7** display Degree 2
> - **ParagonAssetSwap (BombShooter-Paragon) #8** display Degree 3
> - **ParagonAssetSwap (BombShooter-Paragon) #9** display Degree 4
> - **ParagonAssetSwap (BombShooter-Paragon) #10** display Degree 5
> - **ParagonAssetSwap (BombShooter-Paragon) #11** display Degree 2
> - **ParagonAssetSwap (BombShooter-Paragon) #12** display Degree 3
> - **ParagonAssetSwap (BombShooter-Paragon) #13** display Degree 4
> - **ParagonAssetSwap (BombShooter-Paragon) #14** display Degree 5
> - **Attack (ParagonAttack_ParagonAttack)** camo ✗
>   - **Weapon** cooldown 4.3s
>     - **Emission** projectile Count 1 · rotate Projectile With Tower yes · spread Projectiles Across Markers yes
>     - **Projectile (Recursive)** max pierce 1 · pierce 1
>       - **Travel** speed 150 · lasts 0.72s
>       - **Seeking** distance 2000 · track New Targets yes · max Seek Angle 360 · ignore Seek Angle yes · turn Rate 360
>       - **Splits into** fraction 1
>         - **Projectile (Explosion)** pierce 80
>           - **Damage** damage 250
>           - **Lifetime** rounds 1 · lasts 0.05s
>           - **Bonus damage (Moabs)** +2500 damage vs Moabs
>           - **Bonus damage (Boss)** +3500 damage vs Boss
>           - **Slow** layers ∞ · lasts 3s
>           - **PushBack** push Amount 20 · multiplier MOAB 1 · multiplier BFB 1 · multiplier DDT 1 · multiplier ZOMG 1
>       - **Splits into (frag)** fraction 1
>         - **Projectile (Cluster)** pierce ∞
>           - **RandomRangeTravelStrait** min Range 30 · max Range 50 · speed 80
>           - **Splits into** fraction 1
>             - **Projectile (Explosion)** pierce 8
>               - **Damage** damage 100
>               - **Lifetime** rounds 1 · lasts 0.05s
>               - **Bonus damage (Moabs)** +1000 damage vs Moabs
>               - **Bonus damage (Boss)** +1250 damage vs Boss
>               - **Slow** layers ∞ · lasts 3s
>           - **Splits into (frag)** fraction 1
>             - **Projectile (SecondCluster)** pierce ∞
>               - **RandomRangeTravelStrait** min Range 20 · max Range 40 · speed 70
>               - **Splits into** fraction 1
>                 - **Projectile (Explosion)** pierce 8
>                   - **Damage** damage 50
>                   - **Lifetime** rounds 1 · lasts 0.05s
>                   - **Bonus damage (Moabs)** +500 damage vs Moabs
>                   - **Bonus damage (Boss)** +600 damage vs Boss
>             - **Emission** spread 360° · count 8
>         - **Emission** spread 360° · count 8
> - **Ability (Bomb Blitz)** activate On Pre Leak yes · activate On Lives Lost yes · cooldown 120s
>   - **AbilityDamageAll** damage 20000 · inclusive yes
>   - **AbilityDamageAll #2** damage ∞
> - **Ability (Indomitable Surface-to-Air Ballistic Missile)** cooldown 30s
>     - **Attack** camo ✗ · range ∞ · attack Through Walls yes
>       - **Weapon** cooldown 99999s
>         - **Projectile** pierce ∞
>           - **Travel** speed 100 · lasts 9s
>           - **On expire** use Target Position yes
>             - **Projectile (ExplosionFinal)** pierce 40
>               - **Damage** damage 150000
>               - **Lifetime** lasts 0.1s
>               - **Slow** layers ∞ · lasts 5s
>           - **Seeking** distance 2000 · track New Targets yes · max Seek Angle 360 · ignore Seek Angle yes · expire On Contact Target yes · turn Rate 360
>           - **CreateProjectileOnInterval** range 16
>             - **Projectile (ExplosionPeriodic)** pierce 60
>               - **Damage** damage 500
>               - **Lifetime** lasts 0.1s
>               - **Bonus damage (Moabs)** +9500 damage vs Moabs
>               - **PushBack** push Amount 20 · multiplier MOAB 1 · multiplier BFB 1 · multiplier DDT 1 · multiplier ZOMG 1 · only If Damaged yes
>   - **AbilityReduceCooldownOnLivesLost** reduction Seconds 10 · delay Seconds 1
