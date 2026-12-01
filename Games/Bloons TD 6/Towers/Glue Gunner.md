---
tags:
  - btd6/tower
  - btd6/tower/primary
category: "Primary"
cost: 225
cost_hard: 245
range: 46
cooldown: 1
camo: false
cant_damage: []
path_1:
  - Glue Soak
  - Corrosive Glue
  - Bloon Dissolver
  - Bloon Liquefier
  - The Bloon Solver
path_2:
  - Bigger Globs
  - Glue Splatter
  - Glue Hose
  - Glue Strike
  - Glue Storm
path_3:
  - Stickier Glue
  - Stronger Glue
  - MOAB Glue
  - Relentless Glue
  - Super Glue
paragon: ""
---

# Glue Gunner

[[Bloons TD 6]] › [[Towers]] · **Primary** · game data v57.4

> [!summary] At a glance
> *Shoots a blob of sticky glue that slows Bloons down by 50%.*
> **Cost** **$225** · E $190 · H $245 · I $270 ([[Costs and XP|difficulty prices]])
> **Placed on** land · **Range** 46 · **Damage** — · **Pierce** — · **Cooldown** 1s · **Camo** ✗

%% col-start %%
%% col-break:50,b:blue-soft,sb:1,bc:blue %%
**Base stats** (0-0-0)
- **Tower** range 46
- **Attack** camo ✗
  - **Weapon** cooldown 1s
    - **Projectile** pierce 1
      - **FilterOutTag (Projectile)** tag Moabs
      - **FilterGlueLevel** glue Level 1
      - **FilterOutTag (Projectile) #2** tag Boss
      - **Travel** speed 300 · lasts 0.43s
      - **Slow** layers 3 · glue Level 1 · count Glue Achievement yes · lasts 11s · multiplier 0.5
        - **FilterOutTag (Projectile)** tag Moabs
        - **FilterGlueLevel** glue Level 1
        - **FilterOutTag (Projectile) #2** tag Boss
      - **SlowModifierForTag** tag Moabs · slow Id Glue · slow Multiplier 1 · reset To Unmodified yes
    - **FilterOutTag (Attack)** tag Moabs
    - **FilterGlueLevel** glue Level 1
    - **FilterOutTag (Attack) #2** tag Boss
%% col-break:50,b:green-soft,sb:1,bc:green %%
**Upgrades** (Medium price, cumulative incl. tower)
- **Path 1** Glue Soak $200 → Corrosive Glue $300 → Bloon Dissolver $2,000 → Bloon Liquefier $5,000 → The Bloon Solver $22,500
  total for 500: $30,225
- **Path 2** Bigger Globs $100 → Glue Splatter $650 → Glue Hose $1,950 → Glue Strike $4,500 → Glue Storm $16,000
  total for 050: $23,425
- **Path 3** Stickier Glue $280 → Stronger Glue $400 → MOAB Glue $3,600 → Relentless Glue $4,000 → Super Glue $24,000
  total for 005: $32,505
%% col-end %%

Stats below are each tier on its own path (crosspaths change them further; the game shows those). Values: range in game units, cooldown in seconds between attacks, speed in units/s. Read [[Reading Stat Blocks]] for the terms.

## Path 1

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 1 · Glue Soak**
**$200** · E $170 · H $215 · I $240
Total $425 · XP to unlock 150
*Glue soaks through all layers of Bloon.*
%% col-break:68 %%
**Changes** (100)
- **Attack › Weapon › Projectile › Slow**: layers 3 → layers ∞
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 2 · Corrosive Glue**
**$300** · E $255 · H $325 · I $360
Total $725 · XP to unlock 550
*Glued Bloons pop one layer every few seconds.*
%% col-break:68 %%
**Changes** (200)
- **Attack › Weapon › Projectile › FilterGlueLevel**: glue Level 1 → glue Level 2
- **Attack › Weapon › Projectile › Slow**: glue Level 1 → glue Level 2
- new **Attack › Weapon › Projectile › Applies to bloon**: layers ∞ · lasts 11s · glue Level 2
- new **Attack › Weapon › Projectile › Applies to bloon › Damage over time**: damage 1 · pops all types · every 2
- **Attack › Weapon › Projectile › Filter › FilterGlueLevel**: glue Level 1 → glue Level 2
- **Attack › Filter › FilterGlueLevel**: glue Level 1 → glue Level 2
- removed **Attack › Weapon › Projectile › FilterOutTag (Projectile)**
- removed **Attack › Weapon › Projectile › FilterOutTag (Projectile) #2**
- removed **Attack › Weapon › Projectile › Filter › FilterOutTag (Projectile)**
- removed **Attack › Weapon › Projectile › Filter › FilterOutTag (Projectile) #2**
- removed **Attack › Filter › FilterOutTag (Attack)**
- removed **Attack › Filter › FilterOutTag (Attack) #2**
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 3 · Bloon Dissolver**
**$2,000** · E $1,700 · H $2,160 · I $2,400
Total $2,725 · XP to unlock 2,500
*Can glue one additional Bloon per shot and solvents melt two layers every second.*
%% col-break:68 %%
**Changes** (300)
- **Attack › Weapon**: cooldown 1s → cooldown 0.5s
- **Attack › Weapon › Projectile**: pierce 1 → pierce 2
- **Attack › Weapon › Projectile › FilterGlueLevel**: glue Level 2 → glue Level 3
- **Attack › Weapon › Projectile › Slow**: glue Level 2 → glue Level 3
- **Attack › Weapon › Projectile › Applies to bloon**: glue Level 2 → glue Level 3
- **Attack › Weapon › Projectile › Applies to bloon › Damage over time**: every 2 → every 0.5
- new **Attack › Weapon › Projectile › Applies to bloon › Damage over time › Bonus damage (Ceramic)**: +2 damage vs Ceramic
- **Attack › Weapon › Projectile › Filter › FilterGlueLevel**: glue Level 2 → glue Level 3
- **Attack › Filter › FilterGlueLevel**: glue Level 2 → glue Level 3

> [!abstract]- Full stats at 300
> - **Tower** range 46
> - **Attack** camo ✗
>   - **Weapon** cooldown 0.5s
>     - **Projectile** pierce 2
>       - **FilterGlueLevel** glue Level 3
>       - **Travel** speed 300 · lasts 0.43s
>       - **Slow** layers ∞ · glue Level 3 · count Glue Achievement yes · lasts 11s · multiplier 0.5
>       - **Applies to bloon** layers ∞ · lasts 11s · glue Level 3
>         - **Damage over time** damage 1 · pops all types · every 0.5
>           - **Bonus damage (Ceramic)** +2 damage vs Ceramic
>         - **FilterGlueLevel** glue Level 3
>       - **SlowModifierForTag** tag Moabs · slow Id Glue · slow Multiplier 1 · reset To Unmodified yes
>     - **FilterGlueLevel** glue Level 3
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 4 · Bloon Liquefier**
**$5,000** · E $4,250 · H $5,400 · I $6,000
Total $7,725 · XP to unlock 9,000
*Applies liquefying compounds that do 10 pops every second, and drops powerful acid onto the track after destroying a Bloon.*
%% col-break:68 %%
**Changes** (400)
- **Attack › Weapon › Projectile › FilterGlueLevel**: glue Level 3 → glue Level 4
- **Attack › Weapon › Projectile › Slow**: glue Level 3 → glue Level 4
- new **Attack › Weapon › Projectile › Applies to bloon (GlueDot)**: layers ∞ · lasts 11s · glue Level 4
- new **Attack › Weapon › Projectile › Applies to bloon (GlueDot) › Damage over time**: damage 1 · pops all types · every 0.1
- new **Attack › Weapon › Projectile › Applies to bloon (GlueDot) › Damage over time › Bonus damage (Ceramic)**: +2 damage vs Ceramic
- **Attack › Weapon › Projectile › Filter › FilterGlueLevel**: glue Level 3 → glue Level 4
- new **Attack › Weapon › Projectile › Applies to bloon (GlueLinger)**: layers ∞ · lasts 11s · cascade Mutators yes · dont Copy yes
- new **Attack › Weapon › Projectile › Applies to bloon (GlueLinger) › EmitOnDestroy › Projectile (Linger)**: pierce 3 · check Collision Interval 0.3333
- new **Attack › Weapon › Projectile › Applies to bloon (GlueLinger) › EmitOnDestroy › Projectile (Linger) › FilterOutTag**: tag Boss
- new **Attack › Weapon › Projectile › Applies to bloon (GlueLinger) › EmitOnDestroy › Projectile (Linger) › Lifetime**: use Round Time yes · lasts 7.7s
- new **Attack › Weapon › Projectile › Applies to bloon (GlueLinger) › EmitOnDestroy › Projectile (Linger) › Filter › FilterOutTag**: tag Boss
- new **Attack › Weapon › Projectile › Applies to bloon (GlueLinger) › EmitOnDestroy › Projectile (Linger) › Damage**: damage 4
- **Attack › Filter › FilterGlueLevel**: glue Level 3 → glue Level 4
- removed **Attack › Weapon › Projectile › Applies to bloon**
- removed **Attack › Weapon › Projectile › Applies to bloon › Damage over time**
- removed **Attack › Weapon › Projectile › Applies to bloon › Damage over time › Bonus damage (Ceramic)**

> [!abstract]- Full stats at 400
> - **Tower** range 46
> - **Attack** camo ✗
>   - **Weapon** cooldown 0.5s
>     - **Projectile** pierce 2
>       - **FilterGlueLevel** glue Level 4
>       - **Travel** speed 300 · lasts 0.43s
>       - **Slow** layers ∞ · glue Level 4 · count Glue Achievement yes · lasts 11s · multiplier 0.5
>       - **Applies to bloon (GlueDot)** layers ∞ · lasts 11s · glue Level 4
>         - **Damage over time** damage 1 · pops all types · every 0.1
>           - **Bonus damage (Ceramic)** +2 damage vs Ceramic
>         - **FilterGlueLevel** glue Level 4
>       - **SlowModifierForTag** tag Moabs · slow Id Glue · slow Multiplier 1 · reset To Unmodified yes
>       - **Applies to bloon (GlueLinger)** layers ∞ · lasts 11s · cascade Mutators yes · dont Copy yes
>           - **Projectile (Linger)** pierce 3 · check Collision Interval 0.3333
>             - **FilterOutTag** tag Boss
>             - **Lifetime** use Round Time yes · lasts 7.7s
>               - **FilterOutTag** tag Boss
>             - **Damage** damage 4
>     - **FilterGlueLevel** glue Level 4
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 5 · The Bloon Solver**
**$22,500** · E $19,125 · H $24,300 · I $27,000
Total $30,225 · XP to unlock 37,500
*Bloons a problem? Here's the solution.*
%% col-break:68 %%
**Changes** (500)
- **Attack › Weapon**: cooldown 0.5s → cooldown 0.25s
- new **Attack › Weapon › Emission**: spread 10° · count 2
- **Attack › Weapon › Projectile**: max pierce 1 · pierce 2 → pierce 4
- **Attack › Weapon › Projectile › FilterGlueLevel**: glue Level 4 → glue Level 6
- **Attack › Weapon › Projectile › Slow**: glue Level 4 → glue Level 6 · remove Mutator If Not Matching yes
- **Attack › Weapon › Projectile › Applies to bloon (GlueDot)**: glue Level 4 → glue Level 6
- **Attack › Weapon › Projectile › Applies to bloon (GlueDot) › Damage over time › Bonus damage (Ceramic)**: +2 damage vs Ceramic → +8 damage vs Ceramic
- new **Attack › Weapon › Projectile › Applies to bloon (GlueDot) › Damage over time › Bonus damage (Moabs)**: +4 damage vs Moabs
- **Attack › Weapon › Projectile › Filter › FilterGlueLevel**: glue Level 4 → glue Level 6
- new **Attack › Weapon › Projectile › On hit**: pass On Collided With yes
- new **Attack › Weapon › Projectile › On hit › Projectile (Splat)**: pierce 4
- new **Attack › Weapon › Projectile › On hit › Projectile (Splat) › FilterGlueLevel**: glue Level 6
- new **Attack › Weapon › Projectile › On hit › Projectile (Splat) › Slow**: layers ∞ · glue Level 6 · remove Mutator If Not Matching yes · count Glue Achievement yes · lasts 11s · multiplier 0.5
- new **Attack › Weapon › Projectile › On hit › Projectile (Splat) › Filter › FilterGlueLevel**: glue Level 6
- new **Attack › Weapon › Projectile › On hit › Projectile (Splat) › Applies to bloon (GlueDot)**: layers ∞ · lasts 11s · glue Level 6
- new **Attack › Weapon › Projectile › On hit › Projectile (Splat) › Applies to bloon (GlueDot) › Damage over time**: damage 1 · pops all types · every 0.1
- new **Attack › Weapon › Projectile › On hit › Projectile (Splat) › Applies to bloon (GlueDot) › Damage over time › Bonus damage (Ceramic)**: +8 damage vs Ceramic
- new **Attack › Weapon › Projectile › On hit › Projectile (Splat) › Applies to bloon (GlueDot) › Damage over time › Bonus damage (Moabs)**: +4 damage vs Moabs
- new **Attack › Weapon › Projectile › On hit › Projectile (Splat) › Bonus damage (Ceramic, Moabs)**: +1 damage vs Ceramic, Moabs
- new **Attack › Weapon › Projectile › On hit › Projectile (Splat) › SlowModifierForTag**: tag Moabs · slow Id Glue · slow Multiplier 1 · reset To Unmodified yes
- new **Attack › Weapon › Projectile › On hit › Projectile (Splat) › RemoveMutatorsFromBloon**: mutator Id List SuperGlue, LiquifierDot, DissolverDot, CorrosiveDot
- new **Attack › Weapon › Projectile › On hit › Projectile (Splat) › Applies to bloon (GlueLinger)**: layers ∞ · lasts 11s · cascade Mutators yes · dont Copy yes
- new **Attack › Weapon › Projectile › On hit › Projectile (Splat) › Applies to bloon (GlueLinger) › EmitOnDestroy › Projectile (Linger)**: pierce 3 · check Collision Interval 0.3333
- new **Attack › Weapon › Projectile › On hit › Projectile (Splat) › Applies to bloon (GlueLinger) › EmitOnDestroy › Projectile (Linger) › FilterOutTag**: tag Boss
- new **Attack › Weapon › Projectile › On hit › Projectile (Splat) › Applies to bloon (GlueLinger) › EmitOnDestroy › Projectile (Linger) › Lifetime**: use Round Time yes · lasts 7.7s
- new **Attack › Weapon › Projectile › On hit › Projectile (Splat) › Applies to bloon (GlueLinger) › EmitOnDestroy › Projectile (Linger) › Filter › FilterOutTag**: tag Boss
- new **Attack › Weapon › Projectile › On hit › Projectile (Splat) › Applies to bloon (GlueLinger) › EmitOnDestroy › Projectile (Linger) › Damage**: damage 15
- new **Attack › Weapon › Projectile › RemoveMutatorsFromBloon**: mutator Id List SuperGlue, LiquifierDot, DissolverDot, CorrosiveDot
- **Attack › Weapon › Projectile › Applies to bloon (GlueLinger) › EmitOnDestroy › Projectile (Linger) › Damage**: damage 4 → damage 15
- **Attack › Filter › FilterGlueLevel**: glue Level 4 → glue Level 6

> [!abstract]- Full stats at 500
> - **Tower** range 46
> - **Attack** camo ✗
>   - **Weapon** cooldown 0.25s
>     - **Emission** spread 10° · count 2
>     - **Projectile** max pierce 1 · pierce 4
>       - **FilterGlueLevel** glue Level 6
>       - **Travel** speed 300 · lasts 0.43s
>       - **Slow** layers ∞ · glue Level 6 · remove Mutator If Not Matching yes · count Glue Achievement yes · lasts 11s · multiplier 0.5
>       - **Applies to bloon (GlueDot)** layers ∞ · lasts 11s · glue Level 6
>         - **Damage over time** damage 1 · pops all types · every 0.1
>           - **Bonus damage (Ceramic)** +8 damage vs Ceramic
>           - **Bonus damage (Moabs)** +4 damage vs Moabs
>         - **FilterGlueLevel** glue Level 6
>       - **On hit** pass On Collided With yes
>         - **Projectile (Splat)** pierce 4
>           - **FilterGlueLevel** glue Level 6
>           - **Slow** layers ∞ · glue Level 6 · remove Mutator If Not Matching yes · count Glue Achievement yes · lasts 11s · multiplier 0.5
>             - **FilterGlueLevel** glue Level 6
>           - **Applies to bloon (GlueDot)** layers ∞ · lasts 11s · glue Level 6
>             - **Damage over time** damage 1 · pops all types · every 0.1
>               - **Bonus damage (Ceramic)** +8 damage vs Ceramic
>               - **Bonus damage (Moabs)** +4 damage vs Moabs
>           - **Bonus damage (Ceramic, Moabs)** +1 damage vs Ceramic, Moabs
>           - **SlowModifierForTag** tag Moabs · slow Id Glue · slow Multiplier 1 · reset To Unmodified yes
>           - **RemoveMutatorsFromBloon** mutator Id List SuperGlue, LiquifierDot, DissolverDot, CorrosiveDot
>           - **Applies to bloon (GlueLinger)** layers ∞ · lasts 11s · cascade Mutators yes · dont Copy yes
>               - **Projectile (Linger)** pierce 3 · check Collision Interval 0.3333
>                 - **FilterOutTag** tag Boss
>                 - **Lifetime** use Round Time yes · lasts 7.7s
>                   - **FilterOutTag** tag Boss
>                 - **Damage** damage 15
>       - **SlowModifierForTag** tag Moabs · slow Id Glue · slow Multiplier 1 · reset To Unmodified yes
>       - **RemoveMutatorsFromBloon** mutator Id List SuperGlue, LiquifierDot, DissolverDot, CorrosiveDot
>       - **Applies to bloon (GlueLinger)** layers ∞ · lasts 11s · cascade Mutators yes · dont Copy yes
>           - **Projectile (Linger)** pierce 3 · check Collision Interval 0.3333
>             - **FilterOutTag** tag Boss
>             - **Lifetime** use Round Time yes · lasts 7.7s
>               - **FilterOutTag** tag Boss
>             - **Damage** damage 15
>     - **FilterGlueLevel** glue Level 6
%% col-end %%

## Path 2

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 1 · Bigger Globs**
**$100** · E $85 · H $110 · I $120
Total $325 · XP to unlock 120
*Can coat 2 Bloons per shot.*
%% col-break:68 %%
**Changes** (010)
- **Attack › Weapon › Projectile**: pierce 1 → pierce 2
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 2 · Glue Splatter**
**$650** · E $555 · H $700 · I $780
Total $975 · XP to unlock 900
*Splatters glue across up to 5 Bloons per shot.*
%% col-break:68 %%
**Changes** (020)
- **Attack › Weapon › Projectile**: max pierce 1 · pierce 2 → pierce 4
- new **Attack › Weapon › Projectile › On hit**: pass On Collided With yes
- new **Attack › Weapon › Projectile › On hit › Projectile (Splat)**: pierce 4
- new **Attack › Weapon › Projectile › On hit › Projectile (Splat) › FilterOutTag (Splat)**: tag Moabs
- new **Attack › Weapon › Projectile › On hit › Projectile (Splat) › FilterGlueLevel**: glue Level 1
- new **Attack › Weapon › Projectile › On hit › Projectile (Splat) › FilterOutTag (Splat) #2**: tag Boss
- new **Attack › Weapon › Projectile › On hit › Projectile (Splat) › Slow**: layers 3 · glue Level 1 · count Glue Achievement yes · lasts 11s · multiplier 0.5
- new **Attack › Weapon › Projectile › On hit › Projectile (Splat) › Lifetime**: lasts 0.1s
- new **Attack › Weapon › Projectile › On hit › Projectile (Splat) › Filter › FilterOutTag (Splat)**: tag Moabs
- new **Attack › Weapon › Projectile › On hit › Projectile (Splat) › Filter › FilterGlueLevel**: glue Level 1
- new **Attack › Weapon › Projectile › On hit › Projectile (Splat) › Filter › FilterOutTag (Splat) #2**: tag Boss
- new **Attack › Weapon › Projectile › On hit › Projectile (Splat) › SlowModifierForTag**: tag Moabs · slow Id Glue · slow Multiplier 1 · reset To Unmodified yes
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 3 · Glue Hose**
**$1,950** · E $1,660 · H $2,105 · I $2,340
Total $2,925 · XP to unlock 2,500
*Shoots glue 3x as fast and in a wider area!*
%% col-break:68 %%
**Changes** (030)
- **Tower**: range 46 → range 58
- **Attack › Weapon**: cooldown 1s → cooldown 0.34s

> [!abstract]- Full stats at 030
> - **Tower** range 58
> - **Attack** camo ✗
>   - **Weapon** cooldown 0.34s
>     - **Projectile** max pierce 1 · pierce 4
>       - **FilterOutTag (Projectile)** tag Moabs
>       - **FilterGlueLevel** glue Level 1
>       - **FilterOutTag (Projectile) #2** tag Boss
>       - **Travel** speed 300 · lasts 0.43s
>       - **Slow** layers 3 · glue Level 1 · count Glue Achievement yes · lasts 11s · multiplier 0.5
>       - **On hit** pass On Collided With yes
>         - **Projectile (Splat)** pierce 4
>           - **FilterOutTag (Splat)** tag Moabs
>           - **FilterGlueLevel** glue Level 1
>           - **FilterOutTag (Splat) #2** tag Boss
>           - **Slow** layers 3 · glue Level 1 · count Glue Achievement yes · lasts 11s · multiplier 0.5
>           - **Lifetime** lasts 0.1s
>             - **FilterOutTag (Splat)** tag Moabs
>             - **FilterGlueLevel** glue Level 1
>             - **FilterOutTag (Splat) #2** tag Boss
>           - **SlowModifierForTag** tag Moabs · slow Id Glue · slow Multiplier 1 · reset To Unmodified yes
>       - **SlowModifierForTag** tag Moabs · slow Id Glue · slow Multiplier 1 · reset To Unmodified yes
>         - **FilterOutTag (Projectile)** tag Moabs
>         - **FilterGlueLevel** glue Level 1
>         - **FilterOutTag (Projectile) #2** tag Boss
>     - **FilterOutTag (Attack)** tag Moabs
>     - **FilterGlueLevel** glue Level 1
>     - **FilterOutTag (Attack) #2** tag Boss
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 4 · Glue Strike**
**$4,500** · E $3,825 · H $4,860 · I $5,400
Total $7,425 · XP to unlock 8,500
*Glue Strike Ability: Glues all Bloons on screen, removing Lead immunity, and causing them to take more damage from all sources while it lasts.*
%% col-break:68 %%
**Changes** (040)
- new **Ability (Glue Strike)**: cooldown 40s
- new **Ability (Glue Strike) › Activates attack**: lasts 0.05s
- new **Ability (Glue Strike) › Activates attack › Attack**: camo ✓ · range 9999
- new **Ability (Glue Strike) › Activates attack › Attack › Weapon**: cooldown 2s
- new **Ability (Glue Strike) › Activates attack › Attack › Weapon › Projectile**: pierce ∞
- new **Ability (Glue Strike) › Activates attack › Attack › Weapon › Projectile › Slow**: layers 5 · glue Level 1 · cascade Mutators yes · count Glue Achievement yes · lasts 11s · multiplier 0.5
- new **Ability (Glue Strike) › Activates attack › Attack › Weapon › Projectile › Lifetime**: lasts 0.05s
- new **Ability (Glue Strike) › Activates attack › Attack › Weapon › Projectile › SlowModifierForTag**: tag Moabs · slow Id Glue · slow Multiplier 1 · reset To Unmodified yes
- new **Ability (Glue Strike) › Activates attack › Attack › Weapon › Projectile › AddBonusDamagePerHitToBloon**: lasts 11s · per Hit Damage Addition 2 · cascade Mutators yes
- new **Ability (Glue Strike) › Activates attack › Attack › Weapon › Projectile › RemoveDamageTypeModifier**: lasts 11s · layers 6 · bloon Properties To Remove 17

> [!abstract]- Full stats at 040
> - **Tower** range 58
> - **Attack** camo ✗
>   - **Weapon** cooldown 0.34s
>     - **Projectile** max pierce 1 · pierce 4
>       - **FilterOutTag (Projectile)** tag Moabs
>       - **FilterGlueLevel** glue Level 1
>       - **FilterOutTag (Projectile) #2** tag Boss
>       - **Travel** speed 300 · lasts 0.43s
>       - **Slow** layers 3 · glue Level 1 · count Glue Achievement yes · lasts 11s · multiplier 0.5
>       - **On hit** pass On Collided With yes
>         - **Projectile (Splat)** pierce 4
>           - **FilterOutTag (Splat)** tag Moabs
>           - **FilterGlueLevel** glue Level 1
>           - **FilterOutTag (Splat) #2** tag Boss
>           - **Slow** layers 3 · glue Level 1 · count Glue Achievement yes · lasts 11s · multiplier 0.5
>           - **Lifetime** lasts 0.1s
>             - **FilterOutTag (Splat)** tag Moabs
>             - **FilterGlueLevel** glue Level 1
>             - **FilterOutTag (Splat) #2** tag Boss
>           - **SlowModifierForTag** tag Moabs · slow Id Glue · slow Multiplier 1 · reset To Unmodified yes
>       - **SlowModifierForTag** tag Moabs · slow Id Glue · slow Multiplier 1 · reset To Unmodified yes
>         - **FilterOutTag (Projectile)** tag Moabs
>         - **FilterGlueLevel** glue Level 1
>         - **FilterOutTag (Projectile) #2** tag Boss
>     - **FilterOutTag (Attack)** tag Moabs
>     - **FilterGlueLevel** glue Level 1
>     - **FilterOutTag (Attack) #2** tag Boss
> - **Ability (Glue Strike)** cooldown 40s
>   - **Activates attack** lasts 0.05s
>     - **Attack** camo ✓ · range 9999
>       - **Weapon** cooldown 2s
>         - **Projectile** pierce ∞
>           - **Slow** layers 5 · glue Level 1 · cascade Mutators yes · count Glue Achievement yes · lasts 11s · multiplier 0.5
>           - **Lifetime** lasts 0.05s
>           - **SlowModifierForTag** tag Moabs · slow Id Glue · slow Multiplier 1 · reset To Unmodified yes
>           - **AddBonusDamagePerHitToBloon** lasts 11s · per Hit Damage Addition 2 · cascade Mutators yes
>           - **RemoveDamageTypeModifier** lasts 11s · layers 6 · bloon Properties To Remove 17
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 5 · Glue Storm**
**$16,000** · E $13,600 · H $17,280 · I $19,200
Total $23,425 · XP to unlock 25,000
*Glue Storm Ability: Pelts the whole screen with glue for 20 seconds.*
%% col-break:68 %%
**Changes** (050)
- new **Ability (Glue Storm)**: cooldown 40s
- new **Ability (Glue Storm) › Activates attack**: lasts 20s
- new **Ability (Glue Storm) › Activates attack › Attack**: camo ✓ · range 9999
- new **Ability (Glue Storm) › Activates attack › Attack › Weapon**: cooldown 1s
- new **Ability (Glue Storm) › Activates attack › Attack › Weapon › Projectile**: pierce ∞
- new **Ability (Glue Storm) › Activates attack › Attack › Weapon › Projectile › Slow**: layers 5 · glue Level 1 · cascade Mutators yes · count Glue Achievement yes · lasts 11s · multiplier 0.5
- new **Ability (Glue Storm) › Activates attack › Attack › Weapon › Projectile › Lifetime**: lasts 0.05s
- new **Ability (Glue Storm) › Activates attack › Attack › Weapon › Projectile › SlowModifierForTag**: tag Moabs · slow Id Glue · slow Multiplier 1 · reset To Unmodified yes
- new **Ability (Glue Storm) › Activates attack › Attack › Weapon › Projectile › AddBonusDamagePerHitToBloon**: lasts 11s · per Hit Damage Addition 2 · cascade Mutators yes
- new **Ability (Glue Storm) › Activates attack › Attack › Weapon › Projectile › RemoveDamageTypeModifier**: lasts 11s · layers 6 · bloon Properties To Remove 17
- removed **Ability (Glue Strike)**
- removed **Ability (Glue Strike) › Activates attack**
- removed **Ability (Glue Strike) › Activates attack › Attack**
- removed **Ability (Glue Strike) › Activates attack › Attack › Weapon**
- removed **Ability (Glue Strike) › Activates attack › Attack › Weapon › Projectile**
- removed **Ability (Glue Strike) › Activates attack › Attack › Weapon › Projectile › Slow**
- removed **Ability (Glue Strike) › Activates attack › Attack › Weapon › Projectile › Lifetime**
- removed **Ability (Glue Strike) › Activates attack › Attack › Weapon › Projectile › SlowModifierForTag**
- removed **Ability (Glue Strike) › Activates attack › Attack › Weapon › Projectile › AddBonusDamagePerHitToBloon**
- removed **Ability (Glue Strike) › Activates attack › Attack › Weapon › Projectile › RemoveDamageTypeModifier**

> [!abstract]- Full stats at 050
> - **Tower** range 58
> - **Attack** camo ✗
>   - **Weapon** cooldown 0.34s
>     - **Projectile** max pierce 1 · pierce 4
>       - **FilterOutTag (Projectile)** tag Moabs
>       - **FilterGlueLevel** glue Level 1
>       - **FilterOutTag (Projectile) #2** tag Boss
>       - **Travel** speed 300 · lasts 0.43s
>       - **Slow** layers 3 · glue Level 1 · count Glue Achievement yes · lasts 11s · multiplier 0.5
>       - **On hit** pass On Collided With yes
>         - **Projectile (Splat)** pierce 4
>           - **FilterOutTag (Splat)** tag Moabs
>           - **FilterGlueLevel** glue Level 1
>           - **FilterOutTag (Splat) #2** tag Boss
>           - **Slow** layers 3 · glue Level 1 · count Glue Achievement yes · lasts 11s · multiplier 0.5
>           - **Lifetime** lasts 0.1s
>             - **FilterOutTag (Splat)** tag Moabs
>             - **FilterGlueLevel** glue Level 1
>             - **FilterOutTag (Splat) #2** tag Boss
>           - **SlowModifierForTag** tag Moabs · slow Id Glue · slow Multiplier 1 · reset To Unmodified yes
>       - **SlowModifierForTag** tag Moabs · slow Id Glue · slow Multiplier 1 · reset To Unmodified yes
>         - **FilterOutTag (Projectile)** tag Moabs
>         - **FilterGlueLevel** glue Level 1
>         - **FilterOutTag (Projectile) #2** tag Boss
>     - **FilterOutTag (Attack)** tag Moabs
>     - **FilterGlueLevel** glue Level 1
>     - **FilterOutTag (Attack) #2** tag Boss
> - **Ability (Glue Storm)** cooldown 40s
>   - **Activates attack** lasts 20s
>     - **Attack** camo ✓ · range 9999
>       - **Weapon** cooldown 1s
>         - **Projectile** pierce ∞
>           - **Slow** layers 5 · glue Level 1 · cascade Mutators yes · count Glue Achievement yes · lasts 11s · multiplier 0.5
>           - **Lifetime** lasts 0.05s
>           - **SlowModifierForTag** tag Moabs · slow Id Glue · slow Multiplier 1 · reset To Unmodified yes
>           - **AddBonusDamagePerHitToBloon** lasts 11s · per Hit Damage Addition 2 · cascade Mutators yes
>           - **RemoveDamageTypeModifier** lasts 11s · layers 6 · bloon Properties To Remove 17
%% col-end %%

## Path 3

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 1 · Stickier Glue**
**$280** · E $240 · H $300 · I $335
Total $505 · XP to unlock 130
*Makes glue effect last much longer.*
%% col-break:68 %%
**Changes** (001)
- **Attack › Weapon › Projectile › Slow**: lasts 11s → lasts 18s
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 2 · Stronger Glue**
**$400** · E $340 · H $430 · I $480
Total $905 · XP to unlock 600
*Slows down Bloons even more.*
%% col-break:68 %%
**Changes** (002)
- **Attack › Weapon › Projectile › Slow**: multiplier 0.5 → multiplier 0.25
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 3 · MOAB Glue**
**$3,600** · E $3,060 · H $3,890 · I $4,320
Total $4,505 · XP to unlock 2,500
*Improved glue formula allows it to stick to MOAB-Class Bloons.*
%% col-break:68 %%
**Changes** (003)
- **Attack › Weapon › Projectile › FilterGlueLevel**: glue Level 1 → glue Level 5
- new **Attack › Weapon › Projectile › FilterOutTag**: tag Boss
- **Attack › Weapon › Projectile › Slow**: glue Level 1 → glue Level 5
- **Attack › Weapon › Projectile › Filter › FilterGlueLevel**: glue Level 1 → glue Level 5
- new **Attack › Weapon › Projectile › Filter › FilterOutTag**: tag Boss
- new **Attack › Weapon › Projectile › SlowModifierForTag (SlowModifierTag)**: tag Moabs · slow Id Glue · slow Multiplier 2.5 · lifespan Override 6.75
- new **Attack › Weapon › Projectile › SlowModifierForTag (SlowModifierTagBad)**: tag Bad · slow Id Glue · slow Multiplier 1.6 · reset To Unmodified yes
- new **Attack › Weapon › Projectile › AddBehaviorModifierForTag**: tag Moabs · mutator Multiplier 0.375
- **Attack › Weapon › Projectile › SlowModifierForTag**: tag Miniboss
- **Attack › Filter › FilterGlueLevel**: glue Level 1 → glue Level 5
- new **Attack › Filter › FilterOutTag**: tag Boss
- removed **Attack › Weapon › Projectile › FilterOutTag (Projectile)**
- removed **Attack › Weapon › Projectile › FilterOutTag (Projectile) #2**
- removed **Attack › Weapon › Projectile › Filter › FilterOutTag (Projectile)**
- removed **Attack › Weapon › Projectile › Filter › FilterOutTag (Projectile) #2**
- removed **Attack › Filter › FilterOutTag (Attack)**
- removed **Attack › Filter › FilterOutTag (Attack) #2**

> [!abstract]- Full stats at 003
> - **Tower** range 46
> - **Attack** camo ✗
>   - **Weapon** cooldown 1s
>     - **Projectile** pierce 1
>       - **FilterGlueLevel** glue Level 5
>       - **FilterOutTag** tag Boss
>       - **Travel** speed 300 · lasts 0.43s
>       - **Slow** layers 3 · glue Level 5 · count Glue Achievement yes · lasts 18s · multiplier 0.25
>         - **FilterGlueLevel** glue Level 5
>         - **FilterOutTag** tag Boss
>       - **SlowModifierForTag (SlowModifierTag)** tag Moabs · slow Id Glue · slow Multiplier 2.5 · lifespan Override 6.75
>       - **SlowModifierForTag (SlowModifierTagBad)** tag Bad · slow Id Glue · slow Multiplier 1.6 · reset To Unmodified yes
>       - **AddBehaviorModifierForTag** tag Moabs · mutator Multiplier 0.375
>       - **SlowModifierForTag** tag Miniboss · slow Id Glue · slow Multiplier 1 · reset To Unmodified yes
>     - **FilterGlueLevel** glue Level 5
>     - **FilterOutTag** tag Boss
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 4 · Relentless Glue**
**$4,000** · E $3,400 · H $4,320 · I $4,800
Total $8,505 · XP to unlock 8,000
*When a glued Bloon is popped, nearby Bloons are stunned.*
%% col-break:68 %%
**Changes** (004)
- **Attack › Weapon › Projectile › FilterGlueLevel**: glue Level 5 → glue Level 7
- new **Attack › Weapon › Projectile › FilterOutTag (Projectile)**: tag Bad
- new **Attack › Weapon › Projectile › FilterOutTag (Projectile) #2**: tag Boss
- **Attack › Weapon › Projectile › Slow**: glue Level 5 → glue Level 7
- **Attack › Weapon › Projectile › Filter › FilterGlueLevel**: glue Level 5 → glue Level 7
- new **Attack › Weapon › Projectile › Filter › FilterOutTag (Projectile)**: tag Bad
- new **Attack › Weapon › Projectile › Filter › FilterOutTag (Projectile) #2**: tag Boss
- **Attack › Weapon › Projectile › SlowModifierForTag (SlowModifierTag)**: lifespan Override 6.75 → lifespan Override 9
- new **Attack › Weapon › Projectile › Applies to bloon (DegradeSplat)**: layers 3 · lasts 18s
- new **Attack › Weapon › Projectile › Applies to bloon (DegradeSplat) › EmitOnPop**: pierce Override -1
- new **Attack › Weapon › Projectile › Applies to bloon (DegradeSplat) › EmitOnPop › Projectile (SplatOnPop)**: pierce 6
- new **Attack › Weapon › Projectile › Applies to bloon (DegradeSplat) › EmitOnPop › Projectile (SplatOnPop) › FilterOutTag (SplatOnPop)**: tag Bfb
- new **Attack › Weapon › Projectile › Applies to bloon (DegradeSplat) › EmitOnPop › Projectile (SplatOnPop) › FilterOutTag (SplatOnPop) #2**: tag Zomg
- new **Attack › Weapon › Projectile › Applies to bloon (DegradeSplat) › EmitOnPop › Projectile (SplatOnPop) › FilterOutTag (SplatOnPop) #3**: tag Boss
- new **Attack › Weapon › Projectile › Applies to bloon (DegradeSplat) › EmitOnPop › Projectile (SplatOnPop) › Slow**: layers ∞ · lasts 1s
- new **Attack › Weapon › Projectile › Applies to bloon (DegradeSplat) › EmitOnPop › Projectile (SplatOnPop) › Lifetime**: lasts 0.1s
- new **Attack › Weapon › Projectile › Applies to bloon (DegradeSplat) › EmitOnPop › Projectile (SplatOnPop) › Filter › FilterOutTag (SplatOnPop)**: tag Bfb
- new **Attack › Weapon › Projectile › Applies to bloon (DegradeSplat) › EmitOnPop › Projectile (SplatOnPop) › Filter › FilterOutTag (SplatOnPop) #2**: tag Zomg
- new **Attack › Weapon › Projectile › Applies to bloon (DegradeSplat) › EmitOnPop › Projectile (SplatOnPop) › Filter › FilterOutTag (SplatOnPop) #3**: tag Boss
- new **Attack › Weapon › Projectile › Applies to bloon (DegradeSplat) › EmitOnPop › Projectile (SplatOnPop) › SlowModifierForTag (moabStun)**: tag Moab · slow Id Stun:Weak · slow Multiplier 1 · lifespan Override 0.25
- new **Attack › Weapon › Projectile › Applies to bloon (DegradeSplat) › EmitOnPop › Projectile (SplatOnPop) › SlowModifierForTag (ddtStun)**: tag Ddt · slow Id Stun:Weak · slow Multiplier 1 · lifespan Override 0.2
- new **Attack › Weapon › Projectile › Applies to bloon (DegradeSplat) › EmitOnPop › Projectile (SplatOnPop) › AddBehaviorModifierForTag**: tag Moabs · mutator Multiplier 0.5
- new **Attack › Weapon › Projectile › Applies to bloon (DegradeSplat) › EmitOnPop › Projectile (SplatOnPop) › SlowModifierForTag**: tag Miniboss · slow Id Glue · reset To Unmodified yes
- new **Attack › Weapon › Projectile › Applies to bloon (DegradeSplatEffect)**: layers 3 · lasts 18s
- new **Attack › Weapon › Projectile › AddBehaviorModifierForTag #2**: tag Moabs · mutator Multiplier 0.375
- new **Attack › Weapon › Projectile › AddBehaviorModifierForTag #3**: tag Moabs · mutator Multiplier 0.375
- new **Attack › Weapon › Projectile › AddBehaviorModifierForTag #4**: tag Moabs · mutator Multiplier 0.375
- **Attack › Filter › FilterGlueLevel**: glue Level 5 → glue Level 7
- new **Attack › Filter › FilterOutTag (Attack)**: tag Bad
- new **Attack › Filter › FilterOutTag (Attack) #2**: tag Boss
- removed **Attack › Weapon › Projectile › FilterOutTag**
- removed **Attack › Weapon › Projectile › Filter › FilterOutTag**
- removed **Attack › Filter › FilterOutTag**

> [!abstract]- Full stats at 004
> - **Tower** range 46
> - **Attack** camo ✗
>   - **Weapon** cooldown 1s
>     - **Projectile** pierce 1
>       - **FilterGlueLevel** glue Level 7
>       - **FilterOutTag (Projectile)** tag Bad
>       - **FilterOutTag (Projectile) #2** tag Boss
>       - **Travel** speed 300 · lasts 0.43s
>       - **Slow** layers 3 · glue Level 7 · count Glue Achievement yes · lasts 18s · multiplier 0.25
>         - **FilterGlueLevel** glue Level 7
>         - **FilterOutTag (Projectile)** tag Bad
>         - **FilterOutTag (Projectile) #2** tag Boss
>       - **SlowModifierForTag (SlowModifierTag)** tag Moabs · slow Id Glue · slow Multiplier 2.5 · lifespan Override 9
>       - **SlowModifierForTag (SlowModifierTagBad)** tag Bad · slow Id Glue · slow Multiplier 1.6 · reset To Unmodified yes
>       - **Applies to bloon (DegradeSplat)** layers 3 · lasts 18s
>         - **EmitOnPop** pierce Override -1
>           - **Projectile (SplatOnPop)** pierce 6
>             - **FilterOutTag (SplatOnPop)** tag Bfb
>             - **FilterOutTag (SplatOnPop) #2** tag Zomg
>             - **FilterOutTag (SplatOnPop) #3** tag Boss
>             - **Slow** layers ∞ · lasts 1s
>             - **Lifetime** lasts 0.1s
>               - **FilterOutTag (SplatOnPop)** tag Bfb
>               - **FilterOutTag (SplatOnPop) #2** tag Zomg
>               - **FilterOutTag (SplatOnPop) #3** tag Boss
>             - **SlowModifierForTag (moabStun)** tag Moab · slow Id Stun:Weak · slow Multiplier 1 · lifespan Override 0.25
>             - **SlowModifierForTag (ddtStun)** tag Ddt · slow Id Stun:Weak · slow Multiplier 1 · lifespan Override 0.2
>             - **AddBehaviorModifierForTag** tag Moabs · mutator Multiplier 0.5
>             - **SlowModifierForTag** tag Miniboss · slow Id Glue · reset To Unmodified yes
>       - **Applies to bloon (DegradeSplatEffect)** layers 3 · lasts 18s
>       - **AddBehaviorModifierForTag** tag Moabs · mutator Multiplier 0.375
>       - **AddBehaviorModifierForTag #2** tag Moabs · mutator Multiplier 0.375
>       - **AddBehaviorModifierForTag #3** tag Moabs · mutator Multiplier 0.375
>       - **AddBehaviorModifierForTag #4** tag Moabs · mutator Multiplier 0.375
>       - **SlowModifierForTag** tag Miniboss · slow Id Glue · slow Multiplier 1 · reset To Unmodified yes
>     - **FilterGlueLevel** glue Level 7
>     - **FilterOutTag (Attack)** tag Bad
>     - **FilterOutTag (Attack) #2** tag Boss
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 5 · Super Glue**
**$24,000** · E $20,400 · H $25,920 · I $28,800
Total $32,505 · XP to unlock 30,000
*Glue so strong it temporarily immobilizes all affected Bloons!*
%% col-break:68 %%
**Changes** (005)
- **Attack › Weapon › Projectile**: pierce 1 → pierce 6
- **Attack › Weapon › Projectile › FilterGlueLevel**: glue Level 7 → glue Level 8
- **Attack › Weapon › Projectile › Slow**: remove Mutator If Not Matching yes
- **Attack › Weapon › Projectile › Filter › FilterGlueLevel**: glue Level 7 → glue Level 8
- **Attack › Weapon › Projectile › SlowModifierForTag (SlowModifierTag)**: lifespan Override 9 → lifespan Override 13.5
- new **Attack › Weapon › Projectile › SlowForBloon (NonMoabs)**: layers 3 · cascade Mutators yes · count Glue Achievement yes · lasts 18s · chance 7 · bloon Tag Moabs · bloon Tags Moabs · excluding yes
- new **Attack › Weapon › Projectile › SlowForBloon (Moab)**: layers 3 · cascade Mutators yes · count Glue Achievement yes · lasts 5s · chance 7 · bloon Id Moab,Ddt · bloon Ids Moab, Ddt
- new **Attack › Weapon › Projectile › SlowForBloon (Bfb)**: layers 3 · cascade Mutators yes · count Glue Achievement yes · lasts 2s · multiplier 0.05 · chance 7 · bloon Id Bfb · bloon Ids Bfb
- new **Attack › Weapon › Projectile › SlowForBloon (Zomg)**: layers 3 · cascade Mutators yes · count Glue Achievement yes · lasts 1s · multiplier 0.1 · chance 7 · bloon Id Zomg · bloon Ids Zomg
- new **Attack › Weapon › Projectile › RemoveMutatorsFromBloon**: mutator Id List SolverDot, LiquifierDot, DissolverDot
- new **Attack › Weapon › Projectile › Applies to bloon (DamageOnHitTOMoabAddBehavior)**: layers 1 · lasts 0.95s
- new **Attack › Weapon › Projectile › Applies to bloon (DamageOnHitTOMoabAddBehavior) › FilterWithTag**: moab Tag yes · tag Moabs · has Moab Tag yes
- new **Attack › Weapon › Projectile › Applies to bloon (DamageOnHitTOMoabAddBehavior) › Damage over time**: damage 30 · pops all types · every 1 · trigger Immediate yes
- **Attack › Weapon › Projectile › Applies to bloon (DegradeSplat) › EmitOnPop › Projectile (SplatOnPop)**: pierce 6 → pierce 11
- new **Attack › Weapon › Projectile › Applies to bloon (DegradeSplat) › EmitOnPop › Projectile (SplatOnPop) › FilterOutTag**: tag Boss
- new **Attack › Weapon › Projectile › Applies to bloon (DegradeSplat) › EmitOnPop › Projectile (SplatOnPop) › Filter › FilterOutTag**: tag Boss
- new **Attack › Weapon › Projectile › Applies to bloon (DegradeSplat) › EmitOnPop › Projectile (SplatOnPop) › AddBehaviorModifierForTag #2**: tag Moabs · mutator Multiplier 0.5
- new **Attack › Weapon › Projectile › Applies to bloon (DegradeSplat) › EmitOnPop › Projectile (SplatOnPop) › AddBehaviorModifierForTag #3**: tag Moabs · mutator Multiplier 0.5
- new **Attack › Weapon › Projectile › Damage**: damage 1 · max damage 1 · pops all types · ignore Damage Multipliers yes
- **Attack › Filter › FilterGlueLevel**: glue Level 7 → glue Level 9
- removed **Attack › Weapon › Projectile › FilterOutTag (Projectile)**
- removed **Attack › Weapon › Projectile › FilterOutTag (Projectile) #2**
- removed **Attack › Weapon › Projectile › Filter › FilterOutTag (Projectile)**
- removed **Attack › Weapon › Projectile › Filter › FilterOutTag (Projectile) #2**
- removed **Attack › Weapon › Projectile › Applies to bloon (DegradeSplat) › EmitOnPop › Projectile (SplatOnPop) › FilterOutTag (SplatOnPop)**
- removed **Attack › Weapon › Projectile › Applies to bloon (DegradeSplat) › EmitOnPop › Projectile (SplatOnPop) › FilterOutTag (SplatOnPop) #2**
- removed **Attack › Weapon › Projectile › Applies to bloon (DegradeSplat) › EmitOnPop › Projectile (SplatOnPop) › FilterOutTag (SplatOnPop) #3**
- removed **Attack › Weapon › Projectile › Applies to bloon (DegradeSplat) › EmitOnPop › Projectile (SplatOnPop) › Filter › FilterOutTag (SplatOnPop)**
- removed **Attack › Weapon › Projectile › Applies to bloon (DegradeSplat) › EmitOnPop › Projectile (SplatOnPop) › Filter › FilterOutTag (SplatOnPop) #2**
- removed **Attack › Weapon › Projectile › Applies to bloon (DegradeSplat) › EmitOnPop › Projectile (SplatOnPop) › Filter › FilterOutTag (SplatOnPop) #3**
- removed **Attack › Weapon › Projectile › Applies to bloon (DegradeSplat) › EmitOnPop › Projectile (SplatOnPop) › SlowModifierForTag (moabStun)**
- removed **Attack › Weapon › Projectile › Applies to bloon (DegradeSplat) › EmitOnPop › Projectile (SplatOnPop) › SlowModifierForTag (ddtStun)**
- removed **Attack › Weapon › Projectile › AddBehaviorModifierForTag #4**
- removed **Attack › Filter › FilterOutTag (Attack)**
- removed **Attack › Filter › FilterOutTag (Attack) #2**

> [!abstract]- Full stats at 005
> - **Tower** range 46
> - **Attack** camo ✗
>   - **Weapon** cooldown 1s
>     - **Projectile** pierce 6
>       - **FilterGlueLevel** glue Level 8
>       - **Travel** speed 300 · lasts 0.43s
>       - **Slow** layers 3 · glue Level 7 · remove Mutator If Not Matching yes · count Glue Achievement yes · lasts 18s · multiplier 0.25
>         - **FilterGlueLevel** glue Level 8
>       - **SlowModifierForTag (SlowModifierTag)** tag Moabs · slow Id Glue · slow Multiplier 2.5 · lifespan Override 13.5
>       - **SlowForBloon (NonMoabs)** layers 3 · cascade Mutators yes · count Glue Achievement yes · lasts 18s · chance 7 · bloon Tag Moabs · bloon Tags Moabs · excluding yes
>       - **SlowForBloon (Moab)** layers 3 · cascade Mutators yes · count Glue Achievement yes · lasts 5s · chance 7 · bloon Id Moab,Ddt · bloon Ids Moab, Ddt
>       - **SlowForBloon (Bfb)** layers 3 · cascade Mutators yes · count Glue Achievement yes · lasts 2s · multiplier 0.05 · chance 7 · bloon Id Bfb · bloon Ids Bfb
>       - **SlowForBloon (Zomg)** layers 3 · cascade Mutators yes · count Glue Achievement yes · lasts 1s · multiplier 0.1 · chance 7 · bloon Id Zomg · bloon Ids Zomg
>       - **RemoveMutatorsFromBloon** mutator Id List SolverDot, LiquifierDot, DissolverDot
>       - **SlowModifierForTag (SlowModifierTagBad)** tag Bad · slow Id Glue · slow Multiplier 1.6 · reset To Unmodified yes
>       - **Applies to bloon (DamageOnHitTOMoabAddBehavior)** layers 1 · lasts 0.95s
>         - **FilterWithTag** moab Tag yes · tag Moabs · has Moab Tag yes
>         - **Damage over time** damage 30 · pops all types · every 1 · trigger Immediate yes
>       - **Applies to bloon (DegradeSplat)** layers 3 · lasts 18s
>         - **EmitOnPop** pierce Override -1
>           - **Projectile (SplatOnPop)** pierce 11
>             - **FilterOutTag** tag Boss
>             - **Slow** layers ∞ · lasts 1s
>             - **Lifetime** lasts 0.1s
>               - **FilterOutTag** tag Boss
>             - **AddBehaviorModifierForTag** tag Moabs · mutator Multiplier 0.5
>             - **AddBehaviorModifierForTag #2** tag Moabs · mutator Multiplier 0.5
>             - **AddBehaviorModifierForTag #3** tag Moabs · mutator Multiplier 0.5
>             - **SlowModifierForTag** tag Miniboss · slow Id Glue · reset To Unmodified yes
>       - **Applies to bloon (DegradeSplatEffect)** layers 3 · lasts 18s
>       - **AddBehaviorModifierForTag** tag Moabs · mutator Multiplier 0.375
>       - **AddBehaviorModifierForTag #2** tag Moabs · mutator Multiplier 0.375
>       - **AddBehaviorModifierForTag #3** tag Moabs · mutator Multiplier 0.375
>       - **SlowModifierForTag** tag Miniboss · slow Id Glue · slow Multiplier 1 · reset To Unmodified yes
>       - **Damage** damage 1 · max damage 1 · pops all types · ignore Damage Multipliers yes
>     - **FilterGlueLevel** glue Level 9
%% col-end %%
