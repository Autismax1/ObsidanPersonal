---
tags:
  - btd6/tower
  - btd6/tower/magic
category: "Magic"
cost: 300
cost_hard: 325
range: 28
damage: 2
pierce: 3
cooldown: 1.2
camo: false
cant_damage:
  - Lead
path_1:
  - Trident Efficiency
  - Trident Swiftness
  - Abyss Dweller
  - Abyssal Warrior
  - Lord of the Abyss
path_2:
  - Sharper Prongs
  - Tidal Chill
  - Riptide Champion
  - Arctic Knight
  - Popseidon
path_3:
  - Echosense Precision
  - Echosense Network
  - Alluring Melody
  - Symphonic Resonance
  - The Final Harmonic
paragon: ""
---

# Mermonkey

[[Bloons TD 6]] › [[Towers]] · **Magic** · game data v57.4

> [!summary] At a glance
> *A magical trident throwing Monkey of the sea that calls upon the power of the depths for damage, support, or Bloon clean up. Amphibious, but thrives in water.*
> **Cost** **$300** · E $255 · H $325 · I $360 ([[Costs and XP|difficulty prices]])
> **Placed on** land, water · **Range** 28 · **Damage** 2 · **Pierce** 3 · **Cooldown** 1.2s · **Camo** ✗ · **Can't damage** Lead ([[Damage and Immunities|types]])

%% col-start %%
%% col-break:50,b:blue-soft,sb:1,bc:blue %%
**Base stats** (0-0-0)
- **Tower** range 28
- **PlacementAreaTypeRangeBuff** range Multiplier 1.35
- **Attack** camo ✗
  - **Weapon** cooldown 1.2s
    - **Projectile** pierce 2
      - **Travel** speed 200 · lasts 1s
      - **On pierce used up** pierce Interval 1 · count ∞ · minimum Time Difference In Frames 2
        - **Projectile (TridentAOE)** max pierce 3 · pierce 3 · can Collision Be Blocked By Map Los yes
          - **Damage** damage 2 · can't damage Lead
          - **Lifetime** use Round Time yes · lasts 0.05s
%% col-break:50,b:green-soft,sb:1,bc:green %%
**Upgrades** (Medium price, cumulative incl. tower)
- **Path 1** Trident Efficiency $150 → Trident Swiftness $250 → Abyss Dweller $1,800 → Abyssal Warrior $4,200 → Lord of the Abyss $23,000
  total for 500: $29,700
- **Path 2** Sharper Prongs $200 → Tidal Chill $225 → Riptide Champion $2,000 → Arctic Knight $8,000 → Popseidon $52,000
  total for 050: $62,725
- **Path 3** Echosense Precision $200 → Echosense Network $280 → Alluring Melody $2,000 → Symphonic Resonance $7,600 → The Final Harmonic $25,000
  total for 005: $35,380
%% col-end %%

Stats below are each tier on its own path (crosspaths change them further; the game shows those). Values: range in game units, cooldown in seconds between attacks, speed in units/s. Read [[Reading Stat Blocks]] for the terms.

## Path 1

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 1 · Trident Efficiency**
**$150** · E $130 · H $160 · I $180
Total $450 · XP to unlock 160
*Acclimation to local water density allows Mermonkey to attack faster with all attacks.*
%% col-break:68 %%
**Changes** (100)
- **Attack › Weapon**: cooldown 1.2s → cooldown 0.96s
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 2 · Trident Swiftness**
**$250** · E $215 · H $270 · I $300
Total $700 · XP to unlock 580
*Tridents are thrown faster and travel further.*
%% col-break:68 %%
**Changes** (200)
- **Attack › Weapon**: cooldown 0.96s → cooldown 0.66s
- **Attack › Weapon › Projectile › Travel**: speed 200 → speed 300 · lasts 1s → lasts 0.6667s
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 3 · Abyss Dweller**
**$1,800** · E $1,530 · H $1,945 · I $2,160
Total $2,500 · XP to unlock 2,800
*The Abyssal Creature awakens, angrily lashing out at Bloons with powerful tentacles and granting nearby Monkeys a small pierce increase.*
%% col-break:68 %%
**Changes** (300)
- **Attack › Weapon › Projectile › On pierce used up › Projectile (TridentAOE) › Damage**: damage 2 → damage 4
- new **Attack (AttackTentacle1)**: camo ✗
- new **Attack (AttackTentacle1) › Weapon**: cooldown 3s · start In Cooldown yes · custom Start Cooldown 0.5
- new **Attack (AttackTentacle1) › Weapon › Projectile**: pierce ∞
- new **Attack (AttackTentacle1) › Weapon › Projectile › Lifetime**: lasts 1.5s
- new **Attack (AttackTentacle1) › Weapon › Projectile › Instant**: ignore Target Z yes · dont Follow Target yes
- new **Attack (AttackTentacle1) › Weapon › Projectile › CreateProjectileOnInterval**: is Buffed By Rate yes · use Raw Weapon Rate yes · only Emit Once yes
- new **Attack (AttackTentacle1) › Weapon › Projectile › CreateProjectileOnInterval › Projectile (Explosion)**: pierce 15 · can Collision Be Blocked By Map Los yes
- new **Attack (AttackTentacle1) › Weapon › Projectile › CreateProjectileOnInterval › Projectile (Explosion) › Damage**: damage 8 · can't damage Lead
- new **Attack (AttackTentacle1) › Weapon › Projectile › CreateProjectileOnInterval › Projectile (Explosion) › Lifetime**: rounds 1 · lasts 0.1s
- new **Attack (AttackTentacle1) › Filter › FilterTargetAngle**: field Of View 45 · base Tower Rotation Offset 22.5 · ignore Tower Rotation yes
- new **Attack (AttackTentacle2)**: camo ✗
- new **Attack (AttackTentacle2) › Weapon**: cooldown 3s · start In Cooldown yes · custom Start Cooldown 0.5
- new **Attack (AttackTentacle2) › Weapon › Projectile**: pierce 2
- new **Attack (AttackTentacle2) › Weapon › Projectile › Lifetime**: lasts 1s
- new **Attack (AttackTentacle2) › Weapon › Projectile › Instant**: ignore Target Z yes · dont Follow Target yes
- new **Attack (AttackTentacle2) › Weapon › Projectile › CreateProjectileOnInterval**: is Buffed By Rate yes · use Raw Weapon Rate yes · only Emit Once yes
- new **Attack (AttackTentacle2) › Weapon › Projectile › CreateProjectileOnInterval › Projectile (Explosion)**: pierce 15 · can Collision Be Blocked By Map Los yes
- new **Attack (AttackTentacle2) › Weapon › Projectile › CreateProjectileOnInterval › Projectile (Explosion) › Damage**: damage 8 · can't damage Lead
- new **Attack (AttackTentacle2) › Weapon › Projectile › CreateProjectileOnInterval › Projectile (Explosion) › Lifetime**: rounds 1 · lasts 0.1s
- new **Attack (AttackTentacle2) › Filter › FilterTargetAngle**: field Of View 45 · base Tower Rotation Offset 67.5 · ignore Tower Rotation yes
- new **Attack (AttackTentacle3)**: camo ✗
- new **Attack (AttackTentacle3) › Weapon**: cooldown 3s · start In Cooldown yes · custom Start Cooldown 0.5
- new **Attack (AttackTentacle3) › Weapon › Projectile**: pierce 2
- new **Attack (AttackTentacle3) › Weapon › Projectile › Lifetime**: lasts 1s
- new **Attack (AttackTentacle3) › Weapon › Projectile › Instant**: ignore Target Z yes · dont Follow Target yes
- new **Attack (AttackTentacle3) › Weapon › Projectile › CreateProjectileOnInterval**: is Buffed By Rate yes · use Raw Weapon Rate yes · only Emit Once yes
- new **Attack (AttackTentacle3) › Weapon › Projectile › CreateProjectileOnInterval › Projectile (Explosion)**: pierce 15 · can Collision Be Blocked By Map Los yes
- new **Attack (AttackTentacle3) › Weapon › Projectile › CreateProjectileOnInterval › Projectile (Explosion) › Damage**: damage 8 · can't damage Lead
- new **Attack (AttackTentacle3) › Weapon › Projectile › CreateProjectileOnInterval › Projectile (Explosion) › Lifetime**: rounds 1 · lasts 0.1s
- new **Attack (AttackTentacle3) › Filter › FilterTargetAngle**: field Of View 45 · base Tower Rotation Offset 112.5 · ignore Tower Rotation yes
- new **Attack (AttackTentacle4)**: camo ✗
- new **Attack (AttackTentacle4) › Weapon**: cooldown 3s · start In Cooldown yes · custom Start Cooldown 0.5
- new **Attack (AttackTentacle4) › Weapon › Projectile**: pierce 2
- new **Attack (AttackTentacle4) › Weapon › Projectile › Lifetime**: lasts 1s
- new **Attack (AttackTentacle4) › Weapon › Projectile › Instant**: ignore Target Z yes · dont Follow Target yes
- new **Attack (AttackTentacle4) › Weapon › Projectile › CreateProjectileOnInterval**: is Buffed By Rate yes · use Raw Weapon Rate yes · only Emit Once yes
- new **Attack (AttackTentacle4) › Weapon › Projectile › CreateProjectileOnInterval › Projectile (Explosion)**: pierce 15 · can Collision Be Blocked By Map Los yes
- new **Attack (AttackTentacle4) › Weapon › Projectile › CreateProjectileOnInterval › Projectile (Explosion) › Damage**: damage 8 · can't damage Lead
- new **Attack (AttackTentacle4) › Weapon › Projectile › CreateProjectileOnInterval › Projectile (Explosion) › Lifetime**: rounds 1 · lasts 0.1s
- new **Attack (AttackTentacle4) › Filter › FilterTargetAngle**: field Of View 45 · base Tower Rotation Offset 157.5 · ignore Tower Rotation yes
- new **Attack (AttackTentacle5)**: camo ✗
- new **Attack (AttackTentacle5) › Weapon**: cooldown 3s · start In Cooldown yes · custom Start Cooldown 0.5
- new **Attack (AttackTentacle5) › Weapon › Projectile**: pierce 2
- new **Attack (AttackTentacle5) › Weapon › Projectile › Lifetime**: lasts 1s
- new **Attack (AttackTentacle5) › Weapon › Projectile › Instant**: ignore Target Z yes · dont Follow Target yes
- new **Attack (AttackTentacle5) › Weapon › Projectile › CreateProjectileOnInterval**: is Buffed By Rate yes · use Raw Weapon Rate yes · only Emit Once yes
- new **Attack (AttackTentacle5) › Weapon › Projectile › CreateProjectileOnInterval › Projectile (Explosion)**: pierce 15 · can Collision Be Blocked By Map Los yes
- new **Attack (AttackTentacle5) › Weapon › Projectile › CreateProjectileOnInterval › Projectile (Explosion) › Damage**: damage 8 · can't damage Lead
- new **Attack (AttackTentacle5) › Weapon › Projectile › CreateProjectileOnInterval › Projectile (Explosion) › Lifetime**: rounds 1 · lasts 0.1s
- new **Attack (AttackTentacle5) › Filter › FilterTargetAngle**: field Of View 45 · base Tower Rotation Offset 202.5 · ignore Tower Rotation yes
- new **Attack (AttackTentacle6)**: camo ✗
- new **Attack (AttackTentacle6) › Weapon**: cooldown 3s · start In Cooldown yes · custom Start Cooldown 0.5
- new **Attack (AttackTentacle6) › Weapon › Projectile**: pierce 2
- new **Attack (AttackTentacle6) › Weapon › Projectile › Lifetime**: lasts 1s
- new **Attack (AttackTentacle6) › Weapon › Projectile › Instant**: ignore Target Z yes · dont Follow Target yes
- new **Attack (AttackTentacle6) › Weapon › Projectile › CreateProjectileOnInterval**: is Buffed By Rate yes · use Raw Weapon Rate yes · only Emit Once yes
- new **Attack (AttackTentacle6) › Weapon › Projectile › CreateProjectileOnInterval › Projectile (Explosion)**: pierce 15 · can Collision Be Blocked By Map Los yes
- new **Attack (AttackTentacle6) › Weapon › Projectile › CreateProjectileOnInterval › Projectile (Explosion) › Damage**: damage 8 · can't damage Lead
- new **Attack (AttackTentacle6) › Weapon › Projectile › CreateProjectileOnInterval › Projectile (Explosion) › Lifetime**: rounds 1 · lasts 0.1s
- new **Attack (AttackTentacle6) › Filter › FilterTargetAngle**: field Of View 45 · base Tower Rotation Offset 247.5 · ignore Tower Rotation yes
- new **Attack (AttackTentacle7)**: camo ✗
- new **Attack (AttackTentacle7) › Weapon**: cooldown 3s · start In Cooldown yes · custom Start Cooldown 0.5
- new **Attack (AttackTentacle7) › Weapon › Projectile**: pierce 2
- new **Attack (AttackTentacle7) › Weapon › Projectile › Lifetime**: lasts 1s
- new **Attack (AttackTentacle7) › Weapon › Projectile › Instant**: ignore Target Z yes · dont Follow Target yes
- new **Attack (AttackTentacle7) › Weapon › Projectile › CreateProjectileOnInterval**: is Buffed By Rate yes · use Raw Weapon Rate yes · only Emit Once yes
- new **Attack (AttackTentacle7) › Weapon › Projectile › CreateProjectileOnInterval › Projectile (Explosion)**: pierce 15 · can Collision Be Blocked By Map Los yes
- new **Attack (AttackTentacle7) › Weapon › Projectile › CreateProjectileOnInterval › Projectile (Explosion) › Damage**: damage 8 · can't damage Lead
- new **Attack (AttackTentacle7) › Weapon › Projectile › CreateProjectileOnInterval › Projectile (Explosion) › Lifetime**: rounds 1 · lasts 0.1s
- new **Attack (AttackTentacle7) › Filter › FilterTargetAngle**: field Of View 45 · base Tower Rotation Offset 292.5 · ignore Tower Rotation yes
- new **Attack (AttackTentacle8)**: camo ✗
- new **Attack (AttackTentacle8) › Weapon**: cooldown 3s · start In Cooldown yes · custom Start Cooldown 0.5
- new **Attack (AttackTentacle8) › Weapon › Projectile**: pierce 2
- new **Attack (AttackTentacle8) › Weapon › Projectile › Lifetime**: lasts 1s
- new **Attack (AttackTentacle8) › Weapon › Projectile › Instant**: ignore Target Z yes · dont Follow Target yes
- new **Attack (AttackTentacle8) › Weapon › Projectile › CreateProjectileOnInterval**: is Buffed By Rate yes · use Raw Weapon Rate yes · only Emit Once yes
- new **Attack (AttackTentacle8) › Weapon › Projectile › CreateProjectileOnInterval › Projectile (Explosion)**: pierce 15 · can Collision Be Blocked By Map Los yes
- new **Attack (AttackTentacle8) › Weapon › Projectile › CreateProjectileOnInterval › Projectile (Explosion) › Damage**: damage 8 · can't damage Lead
- new **Attack (AttackTentacle8) › Weapon › Projectile › CreateProjectileOnInterval › Projectile (Explosion) › Lifetime**: rounds 1 · lasts 0.1s
- new **Attack (AttackTentacle8) › Filter › FilterTargetAngle**: field Of View 45 · base Tower Rotation Offset 337.5 · ignore Tower Rotation yes
- new **PiercePercentageSupport**: percent Increase 1.1

> [!abstract]- Full stats at 300
> - **Tower** range 28
> - **PlacementAreaTypeRangeBuff** range Multiplier 1.35
> - **Attack** camo ✗
>   - **Weapon** cooldown 0.66s
>     - **Projectile** pierce 2
>       - **Travel** speed 300 · lasts 0.6667s
>       - **On pierce used up** pierce Interval 1 · count ∞ · minimum Time Difference In Frames 2
>         - **Projectile (TridentAOE)** max pierce 3 · pierce 3 · can Collision Be Blocked By Map Los yes
>           - **Damage** damage 4 · can't damage Lead
>           - **Lifetime** use Round Time yes · lasts 0.05s
> - **Attack (AttackTentacle1)** camo ✗
>   - **Weapon** cooldown 3s · start In Cooldown yes · custom Start Cooldown 0.5
>     - **Projectile** pierce ∞
>       - **Lifetime** lasts 1.5s
>       - **Instant** ignore Target Z yes · dont Follow Target yes
>       - **CreateProjectileOnInterval** is Buffed By Rate yes · use Raw Weapon Rate yes · only Emit Once yes
>         - **Projectile (Explosion)** pierce 15 · can Collision Be Blocked By Map Los yes
>           - **Damage** damage 8 · can't damage Lead
>           - **Lifetime** rounds 1 · lasts 0.1s
>     - **FilterTargetAngle** field Of View 45 · base Tower Rotation Offset 22.5 · ignore Tower Rotation yes
> - **Attack (AttackTentacle2)** camo ✗
>   - **Weapon** cooldown 3s · start In Cooldown yes · custom Start Cooldown 0.5
>     - **Projectile** pierce 2
>       - **Lifetime** lasts 1s
>       - **Instant** ignore Target Z yes · dont Follow Target yes
>       - **CreateProjectileOnInterval** is Buffed By Rate yes · use Raw Weapon Rate yes · only Emit Once yes
>         - **Projectile (Explosion)** pierce 15 · can Collision Be Blocked By Map Los yes
>           - **Damage** damage 8 · can't damage Lead
>           - **Lifetime** rounds 1 · lasts 0.1s
>     - **FilterTargetAngle** field Of View 45 · base Tower Rotation Offset 67.5 · ignore Tower Rotation yes
> - **Attack (AttackTentacle3)** camo ✗
>   - **Weapon** cooldown 3s · start In Cooldown yes · custom Start Cooldown 0.5
>     - **Projectile** pierce 2
>       - **Lifetime** lasts 1s
>       - **Instant** ignore Target Z yes · dont Follow Target yes
>       - **CreateProjectileOnInterval** is Buffed By Rate yes · use Raw Weapon Rate yes · only Emit Once yes
>         - **Projectile (Explosion)** pierce 15 · can Collision Be Blocked By Map Los yes
>           - **Damage** damage 8 · can't damage Lead
>           - **Lifetime** rounds 1 · lasts 0.1s
>     - **FilterTargetAngle** field Of View 45 · base Tower Rotation Offset 112.5 · ignore Tower Rotation yes
> - **Attack (AttackTentacle4)** camo ✗
>   - **Weapon** cooldown 3s · start In Cooldown yes · custom Start Cooldown 0.5
>     - **Projectile** pierce 2
>       - **Lifetime** lasts 1s
>       - **Instant** ignore Target Z yes · dont Follow Target yes
>       - **CreateProjectileOnInterval** is Buffed By Rate yes · use Raw Weapon Rate yes · only Emit Once yes
>         - **Projectile (Explosion)** pierce 15 · can Collision Be Blocked By Map Los yes
>           - **Damage** damage 8 · can't damage Lead
>           - **Lifetime** rounds 1 · lasts 0.1s
>     - **FilterTargetAngle** field Of View 45 · base Tower Rotation Offset 157.5 · ignore Tower Rotation yes
> - **Attack (AttackTentacle5)** camo ✗
>   - **Weapon** cooldown 3s · start In Cooldown yes · custom Start Cooldown 0.5
>     - **Projectile** pierce 2
>       - **Lifetime** lasts 1s
>       - **Instant** ignore Target Z yes · dont Follow Target yes
>       - **CreateProjectileOnInterval** is Buffed By Rate yes · use Raw Weapon Rate yes · only Emit Once yes
>         - **Projectile (Explosion)** pierce 15 · can Collision Be Blocked By Map Los yes
>           - **Damage** damage 8 · can't damage Lead
>           - **Lifetime** rounds 1 · lasts 0.1s
>     - **FilterTargetAngle** field Of View 45 · base Tower Rotation Offset 202.5 · ignore Tower Rotation yes
> - **Attack (AttackTentacle6)** camo ✗
>   - **Weapon** cooldown 3s · start In Cooldown yes · custom Start Cooldown 0.5
>     - **Projectile** pierce 2
>       - **Lifetime** lasts 1s
>       - **Instant** ignore Target Z yes · dont Follow Target yes
>       - **CreateProjectileOnInterval** is Buffed By Rate yes · use Raw Weapon Rate yes · only Emit Once yes
>         - **Projectile (Explosion)** pierce 15 · can Collision Be Blocked By Map Los yes
>           - **Damage** damage 8 · can't damage Lead
>           - **Lifetime** rounds 1 · lasts 0.1s
>     - **FilterTargetAngle** field Of View 45 · base Tower Rotation Offset 247.5 · ignore Tower Rotation yes
> - **Attack (AttackTentacle7)** camo ✗
>   - **Weapon** cooldown 3s · start In Cooldown yes · custom Start Cooldown 0.5
>     - **Projectile** pierce 2
>       - **Lifetime** lasts 1s
>       - **Instant** ignore Target Z yes · dont Follow Target yes
>       - **CreateProjectileOnInterval** is Buffed By Rate yes · use Raw Weapon Rate yes · only Emit Once yes
>         - **Projectile (Explosion)** pierce 15 · can Collision Be Blocked By Map Los yes
>           - **Damage** damage 8 · can't damage Lead
>           - **Lifetime** rounds 1 · lasts 0.1s
>     - **FilterTargetAngle** field Of View 45 · base Tower Rotation Offset 292.5 · ignore Tower Rotation yes
> - **Attack (AttackTentacle8)** camo ✗
>   - **Weapon** cooldown 3s · start In Cooldown yes · custom Start Cooldown 0.5
>     - **Projectile** pierce 2
>       - **Lifetime** lasts 1s
>       - **Instant** ignore Target Z yes · dont Follow Target yes
>       - **CreateProjectileOnInterval** is Buffed By Rate yes · use Raw Weapon Rate yes · only Emit Once yes
>         - **Projectile (Explosion)** pierce 15 · can Collision Be Blocked By Map Los yes
>           - **Damage** damage 8 · can't damage Lead
>           - **Lifetime** rounds 1 · lasts 0.1s
>     - **FilterTargetAngle** field Of View 45 · base Tower Rotation Offset 337.5 · ignore Tower Rotation yes
> - **PiercePercentageSupport** percent Increase 1.1
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 4 · Abyssal Warrior**
**$4,200** · E $3,570 · H $4,535 · I $5,040
Total $6,700 · XP to unlock 11,000
*Coats tridents in a thick ink that slows Bloons. Abyssal Creature grows in power, destroying most Bloons with ease and enhancing nearby Monkeys with more pierce.*
%% col-break:68 %%
**Changes** (400)
- new **Attack › Weapon › Projectile › On pierce used up › Projectile (TridentAOE) › FilterOutTag**: tag Lead · disable When Support Mutator IDs MibMutator
- **Attack › Weapon › Projectile › On pierce used up › Projectile (TridentAOE) › Damage**: damage 4 → damage 8
- new **Attack › Weapon › Projectile › On pierce used up › Projectile (TridentAOE) › Filter › FilterOutTag**: tag Lead · disable When Support Mutator IDs MibMutator
- new **Attack › Weapon › Projectile › On pierce used up › Projectile (TridentAOE) › Slow**: layers 999 · lasts 10s · multiplier 0.6
- new **Attack › Weapon › Projectile › On pierce used up › Projectile (TridentAOE) › SlowModifierForTag (MoabSlow)**: tag Moabs · slow Id SlowInk · slow Multiplier 1.2
- new **Attack › Weapon › Projectile › On pierce used up › Projectile (TridentAOE) › SlowModifierForTag (DdtSlow)**: tag Ddt · slow Id SlowInk · slow Multiplier 1 · reset To Unmodified yes · prevent Mutation yes
- new **Attack › Weapon › Projectile › On pierce used up › Projectile (TridentAOE) › SlowModifierForTag (ZomgSlow)**: tag Zomg · slow Id SlowInk · slow Multiplier 1 · reset To Unmodified yes · prevent Mutation yes
- **Attack (AttackTentacle1) › Weapon**: cooldown 3s → cooldown 2.5s
- **Attack (AttackTentacle1) › Weapon › Projectile › CreateProjectileOnInterval › Projectile (Explosion)**: pierce 15 → pierce 25
- **Attack (AttackTentacle1) › Weapon › Projectile › CreateProjectileOnInterval › Projectile (Explosion) › Damage**: damage 8 → damage 12
- **Attack (AttackTentacle1) › Weapon › Projectile › CreateProjectileOnInterval › Projectile (Explosion) › Bonus damage (Ceramic)**: +6 damage vs Ceramic
- **Attack (AttackTentacle2) › Weapon**: cooldown 3s → cooldown 2.5s
- **Attack (AttackTentacle2) › Weapon › Projectile › CreateProjectileOnInterval › Projectile (Explosion)**: pierce 15 → pierce 25
- **Attack (AttackTentacle2) › Weapon › Projectile › CreateProjectileOnInterval › Projectile (Explosion) › Damage**: damage 8 → damage 12
- **Attack (AttackTentacle2) › Weapon › Projectile › CreateProjectileOnInterval › Projectile (Explosion) › Bonus damage (Ceramic)**: +6 damage vs Ceramic
- **Attack (AttackTentacle3) › Weapon**: cooldown 3s → cooldown 2.5s
- **Attack (AttackTentacle3) › Weapon › Projectile › CreateProjectileOnInterval › Projectile (Explosion)**: pierce 15 → pierce 25
- **Attack (AttackTentacle3) › Weapon › Projectile › CreateProjectileOnInterval › Projectile (Explosion) › Damage**: damage 8 → damage 12
- **Attack (AttackTentacle3) › Weapon › Projectile › CreateProjectileOnInterval › Projectile (Explosion) › Bonus damage (Ceramic)**: +6 damage vs Ceramic
- **Attack (AttackTentacle4) › Weapon**: cooldown 3s → cooldown 2.5s
- **Attack (AttackTentacle4) › Weapon › Projectile › CreateProjectileOnInterval › Projectile (Explosion)**: pierce 15 → pierce 25
- **Attack (AttackTentacle4) › Weapon › Projectile › CreateProjectileOnInterval › Projectile (Explosion) › Damage**: damage 8 → damage 12
- **Attack (AttackTentacle4) › Weapon › Projectile › CreateProjectileOnInterval › Projectile (Explosion) › Bonus damage (Ceramic)**: +6 damage vs Ceramic
- **Attack (AttackTentacle5) › Weapon**: cooldown 3s → cooldown 2.5s
- **Attack (AttackTentacle5) › Weapon › Projectile › CreateProjectileOnInterval › Projectile (Explosion)**: pierce 15 → pierce 25
- **Attack (AttackTentacle5) › Weapon › Projectile › CreateProjectileOnInterval › Projectile (Explosion) › Damage**: damage 8 → damage 12
- **Attack (AttackTentacle5) › Weapon › Projectile › CreateProjectileOnInterval › Projectile (Explosion) › Bonus damage (Ceramic)**: +6 damage vs Ceramic
- **Attack (AttackTentacle6) › Weapon**: cooldown 3s → cooldown 2.5s
- **Attack (AttackTentacle6) › Weapon › Projectile › CreateProjectileOnInterval › Projectile (Explosion)**: pierce 15 → pierce 25
- **Attack (AttackTentacle6) › Weapon › Projectile › CreateProjectileOnInterval › Projectile (Explosion) › Damage**: damage 8 → damage 12
- **Attack (AttackTentacle6) › Weapon › Projectile › CreateProjectileOnInterval › Projectile (Explosion) › Bonus damage (Ceramic)**: +6 damage vs Ceramic
- **Attack (AttackTentacle7) › Weapon**: cooldown 3s → cooldown 2.5s
- **Attack (AttackTentacle7) › Weapon › Projectile › CreateProjectileOnInterval › Projectile (Explosion)**: pierce 15 → pierce 25
- **Attack (AttackTentacle7) › Weapon › Projectile › CreateProjectileOnInterval › Projectile (Explosion) › Damage**: damage 8 → damage 12
- **Attack (AttackTentacle7) › Weapon › Projectile › CreateProjectileOnInterval › Projectile (Explosion) › Bonus damage (Ceramic)**: +6 damage vs Ceramic
- **Attack (AttackTentacle8) › Weapon**: cooldown 3s → cooldown 2.5s
- **Attack (AttackTentacle8) › Weapon › Projectile › CreateProjectileOnInterval › Projectile (Explosion)**: pierce 15 → pierce 25
- **Attack (AttackTentacle8) › Weapon › Projectile › CreateProjectileOnInterval › Projectile (Explosion) › Damage**: damage 8 → damage 12
- **Attack (AttackTentacle8) › Weapon › Projectile › CreateProjectileOnInterval › Projectile (Explosion) › Bonus damage (Ceramic)**: +6 damage vs Ceramic
- **PiercePercentageSupport**: percent Increase 1.1 → percent Increase 1.2

> [!abstract]- Full stats at 400
> - **Tower** range 28
> - **PlacementAreaTypeRangeBuff** range Multiplier 1.35
> - **Attack** camo ✗
>   - **Weapon** cooldown 0.66s
>     - **Projectile** pierce 2
>       - **Travel** speed 300 · lasts 0.6667s
>       - **On pierce used up** pierce Interval 1 · count ∞ · minimum Time Difference In Frames 2
>         - **Projectile (TridentAOE)** max pierce 3 · pierce 3 · can Collision Be Blocked By Map Los yes
>           - **FilterOutTag** tag Lead · disable When Support Mutator IDs MibMutator
>           - **Damage** damage 8 · can't damage Lead
>           - **Lifetime** use Round Time yes · lasts 0.05s
>             - **FilterOutTag** tag Lead · disable When Support Mutator IDs MibMutator
>           - **Slow** layers 999 · lasts 10s · multiplier 0.6
>           - **SlowModifierForTag (MoabSlow)** tag Moabs · slow Id SlowInk · slow Multiplier 1.2
>           - **SlowModifierForTag (DdtSlow)** tag Ddt · slow Id SlowInk · slow Multiplier 1 · reset To Unmodified yes · prevent Mutation yes
>           - **SlowModifierForTag (ZomgSlow)** tag Zomg · slow Id SlowInk · slow Multiplier 1 · reset To Unmodified yes · prevent Mutation yes
> - **Attack (AttackTentacle1)** camo ✗
>   - **Weapon** cooldown 2.5s · start In Cooldown yes · custom Start Cooldown 0.5
>     - **Projectile** pierce ∞
>       - **Lifetime** lasts 1.5s
>       - **Instant** ignore Target Z yes · dont Follow Target yes
>       - **CreateProjectileOnInterval** is Buffed By Rate yes · use Raw Weapon Rate yes · only Emit Once yes
>         - **Projectile (Explosion)** pierce 25 · can Collision Be Blocked By Map Los yes
>           - **Damage** damage 12 · can't damage Lead
>           - **Lifetime** rounds 1 · lasts 0.1s
>           - **Bonus damage (Ceramic)** +6 damage vs Ceramic
>     - **FilterTargetAngle** field Of View 45 · base Tower Rotation Offset 22.5 · ignore Tower Rotation yes
> - **Attack (AttackTentacle2)** camo ✗
>   - **Weapon** cooldown 2.5s · start In Cooldown yes · custom Start Cooldown 0.5
>     - **Projectile** pierce 2
>       - **Lifetime** lasts 1s
>       - **Instant** ignore Target Z yes · dont Follow Target yes
>       - **CreateProjectileOnInterval** is Buffed By Rate yes · use Raw Weapon Rate yes · only Emit Once yes
>         - **Projectile (Explosion)** pierce 25 · can Collision Be Blocked By Map Los yes
>           - **Damage** damage 12 · can't damage Lead
>           - **Lifetime** rounds 1 · lasts 0.1s
>           - **Bonus damage (Ceramic)** +6 damage vs Ceramic
>     - **FilterTargetAngle** field Of View 45 · base Tower Rotation Offset 67.5 · ignore Tower Rotation yes
> - **Attack (AttackTentacle3)** camo ✗
>   - **Weapon** cooldown 2.5s · start In Cooldown yes · custom Start Cooldown 0.5
>     - **Projectile** pierce 2
>       - **Lifetime** lasts 1s
>       - **Instant** ignore Target Z yes · dont Follow Target yes
>       - **CreateProjectileOnInterval** is Buffed By Rate yes · use Raw Weapon Rate yes · only Emit Once yes
>         - **Projectile (Explosion)** pierce 25 · can Collision Be Blocked By Map Los yes
>           - **Damage** damage 12 · can't damage Lead
>           - **Lifetime** rounds 1 · lasts 0.1s
>           - **Bonus damage (Ceramic)** +6 damage vs Ceramic
>     - **FilterTargetAngle** field Of View 45 · base Tower Rotation Offset 112.5 · ignore Tower Rotation yes
> - **Attack (AttackTentacle4)** camo ✗
>   - **Weapon** cooldown 2.5s · start In Cooldown yes · custom Start Cooldown 0.5
>     - **Projectile** pierce 2
>       - **Lifetime** lasts 1s
>       - **Instant** ignore Target Z yes · dont Follow Target yes
>       - **CreateProjectileOnInterval** is Buffed By Rate yes · use Raw Weapon Rate yes · only Emit Once yes
>         - **Projectile (Explosion)** pierce 25 · can Collision Be Blocked By Map Los yes
>           - **Damage** damage 12 · can't damage Lead
>           - **Lifetime** rounds 1 · lasts 0.1s
>           - **Bonus damage (Ceramic)** +6 damage vs Ceramic
>     - **FilterTargetAngle** field Of View 45 · base Tower Rotation Offset 157.5 · ignore Tower Rotation yes
> - **Attack (AttackTentacle5)** camo ✗
>   - **Weapon** cooldown 2.5s · start In Cooldown yes · custom Start Cooldown 0.5
>     - **Projectile** pierce 2
>       - **Lifetime** lasts 1s
>       - **Instant** ignore Target Z yes · dont Follow Target yes
>       - **CreateProjectileOnInterval** is Buffed By Rate yes · use Raw Weapon Rate yes · only Emit Once yes
>         - **Projectile (Explosion)** pierce 25 · can Collision Be Blocked By Map Los yes
>           - **Damage** damage 12 · can't damage Lead
>           - **Lifetime** rounds 1 · lasts 0.1s
>           - **Bonus damage (Ceramic)** +6 damage vs Ceramic
>     - **FilterTargetAngle** field Of View 45 · base Tower Rotation Offset 202.5 · ignore Tower Rotation yes
> - **Attack (AttackTentacle6)** camo ✗
>   - **Weapon** cooldown 2.5s · start In Cooldown yes · custom Start Cooldown 0.5
>     - **Projectile** pierce 2
>       - **Lifetime** lasts 1s
>       - **Instant** ignore Target Z yes · dont Follow Target yes
>       - **CreateProjectileOnInterval** is Buffed By Rate yes · use Raw Weapon Rate yes · only Emit Once yes
>         - **Projectile (Explosion)** pierce 25 · can Collision Be Blocked By Map Los yes
>           - **Damage** damage 12 · can't damage Lead
>           - **Lifetime** rounds 1 · lasts 0.1s
>           - **Bonus damage (Ceramic)** +6 damage vs Ceramic
>     - **FilterTargetAngle** field Of View 45 · base Tower Rotation Offset 247.5 · ignore Tower Rotation yes
> - **Attack (AttackTentacle7)** camo ✗
>   - **Weapon** cooldown 2.5s · start In Cooldown yes · custom Start Cooldown 0.5
>     - **Projectile** pierce 2
>       - **Lifetime** lasts 1s
>       - **Instant** ignore Target Z yes · dont Follow Target yes
>       - **CreateProjectileOnInterval** is Buffed By Rate yes · use Raw Weapon Rate yes · only Emit Once yes
>         - **Projectile (Explosion)** pierce 25 · can Collision Be Blocked By Map Los yes
>           - **Damage** damage 12 · can't damage Lead
>           - **Lifetime** rounds 1 · lasts 0.1s
>           - **Bonus damage (Ceramic)** +6 damage vs Ceramic
>     - **FilterTargetAngle** field Of View 45 · base Tower Rotation Offset 292.5 · ignore Tower Rotation yes
> - **Attack (AttackTentacle8)** camo ✗
>   - **Weapon** cooldown 2.5s · start In Cooldown yes · custom Start Cooldown 0.5
>     - **Projectile** pierce 2
>       - **Lifetime** lasts 1s
>       - **Instant** ignore Target Z yes · dont Follow Target yes
>       - **CreateProjectileOnInterval** is Buffed By Rate yes · use Raw Weapon Rate yes · only Emit Once yes
>         - **Projectile (Explosion)** pierce 25 · can Collision Be Blocked By Map Los yes
>           - **Damage** damage 12 · can't damage Lead
>           - **Lifetime** rounds 1 · lasts 0.1s
>           - **Bonus damage (Ceramic)** +6 damage vs Ceramic
>     - **FilterTargetAngle** field Of View 45 · base Tower Rotation Offset 337.5 · ignore Tower Rotation yes
> - **PiercePercentageSupport** percent Increase 1.2
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 5 · Lord of the Abyss**
**$23,000** · E $19,550 · H $24,840 · I $27,600
Total $29,700 · XP to unlock 68,000
*The fully unleashed wrath of the Abyssal Creature brings the power of the depths to the surface, annihilating most Bloons, and greatly enhancing the pierce of nearby Monkeys.*
%% col-break:68 %%
**Changes** (500)
- **Tower**: range 28 → range 32
- new **CreateNearbyWater**: area Height Offset 1
- **Attack › Weapon**: cooldown 0.66s → cooldown 0.33s
- **Attack › Weapon › Projectile**: pierce 2 → pierce 9
- **Attack › Weapon › Projectile › On pierce used up › Projectile (TridentAOE) › Damage**: damage 8 → damage 10
- **Attack (AttackTentacle1) › Weapon**: cooldown 2.5s → cooldown 1.5s
- **Attack (AttackTentacle1) › Weapon › Projectile › CreateProjectileOnInterval › Projectile (Explosion)**: pierce 25 → pierce 50
- **Attack (AttackTentacle1) › Weapon › Projectile › CreateProjectileOnInterval › Projectile (Explosion) › Damage**: damage 12 → damage 50
- **Attack (AttackTentacle2) › Weapon**: cooldown 2.5s → cooldown 1.5s
- **Attack (AttackTentacle2) › Weapon › Projectile**: pierce 2 → pierce 9
- **Attack (AttackTentacle2) › Weapon › Projectile › CreateProjectileOnInterval › Projectile (Explosion)**: pierce 25 → pierce 50
- **Attack (AttackTentacle2) › Weapon › Projectile › CreateProjectileOnInterval › Projectile (Explosion) › Damage**: damage 12 → damage 50
- **Attack (AttackTentacle3) › Weapon**: cooldown 2.5s → cooldown 1.5s
- **Attack (AttackTentacle3) › Weapon › Projectile**: pierce 2 → pierce 9
- **Attack (AttackTentacle3) › Weapon › Projectile › CreateProjectileOnInterval › Projectile (Explosion)**: pierce 25 → pierce 50
- **Attack (AttackTentacle3) › Weapon › Projectile › CreateProjectileOnInterval › Projectile (Explosion) › Damage**: damage 12 → damage 50
- **Attack (AttackTentacle4) › Weapon**: cooldown 2.5s → cooldown 1.5s
- **Attack (AttackTentacle4) › Weapon › Projectile**: pierce 2 → pierce 9
- **Attack (AttackTentacle4) › Weapon › Projectile › CreateProjectileOnInterval › Projectile (Explosion)**: pierce 25 → pierce 50
- **Attack (AttackTentacle4) › Weapon › Projectile › CreateProjectileOnInterval › Projectile (Explosion) › Damage**: damage 12 → damage 50
- **Attack (AttackTentacle5) › Weapon**: cooldown 2.5s → cooldown 1.5s
- **Attack (AttackTentacle5) › Weapon › Projectile**: pierce 2 → pierce 9
- **Attack (AttackTentacle5) › Weapon › Projectile › CreateProjectileOnInterval › Projectile (Explosion)**: pierce 25 → pierce 50
- **Attack (AttackTentacle5) › Weapon › Projectile › CreateProjectileOnInterval › Projectile (Explosion) › Damage**: damage 12 → damage 50
- **Attack (AttackTentacle6) › Weapon**: cooldown 2.5s → cooldown 1.5s
- **Attack (AttackTentacle6) › Weapon › Projectile**: pierce 2 → pierce 9
- **Attack (AttackTentacle6) › Weapon › Projectile › CreateProjectileOnInterval › Projectile (Explosion)**: pierce 25 → pierce 50
- **Attack (AttackTentacle6) › Weapon › Projectile › CreateProjectileOnInterval › Projectile (Explosion) › Damage**: damage 12 → damage 50
- **Attack (AttackTentacle7) › Weapon**: cooldown 2.5s → cooldown 1.5s
- **Attack (AttackTentacle7) › Weapon › Projectile**: pierce 2 → pierce 9
- **Attack (AttackTentacle7) › Weapon › Projectile › CreateProjectileOnInterval › Projectile (Explosion)**: pierce 25 → pierce 50
- **Attack (AttackTentacle7) › Weapon › Projectile › CreateProjectileOnInterval › Projectile (Explosion) › Damage**: damage 12 → damage 50
- **Attack (AttackTentacle8) › Weapon**: cooldown 2.5s → cooldown 1.5s
- **Attack (AttackTentacle8) › Weapon › Projectile**: pierce 2 → pierce 9
- **Attack (AttackTentacle8) › Weapon › Projectile › CreateProjectileOnInterval › Projectile (Explosion)**: pierce 25 → pierce 50
- **Attack (AttackTentacle8) › Weapon › Projectile › CreateProjectileOnInterval › Projectile (Explosion) › Damage**: damage 12 → damage 50
- **PiercePercentageSupport**: percent Increase 1.2 → percent Increase 1.4

> [!abstract]- Full stats at 500
> - **Tower** range 32
> - **CreateNearbyWater** area Height Offset 1
> - **PlacementAreaTypeRangeBuff** range Multiplier 1.35
> - **Attack** camo ✗
>   - **Weapon** cooldown 0.33s
>     - **Projectile** pierce 9
>       - **Travel** speed 300 · lasts 0.6667s
>       - **On pierce used up** pierce Interval 1 · count ∞ · minimum Time Difference In Frames 2
>         - **Projectile (TridentAOE)** max pierce 3 · pierce 3 · can Collision Be Blocked By Map Los yes
>           - **FilterOutTag** tag Lead · disable When Support Mutator IDs MibMutator
>           - **Damage** damage 10 · can't damage Lead
>           - **Lifetime** use Round Time yes · lasts 0.05s
>             - **FilterOutTag** tag Lead · disable When Support Mutator IDs MibMutator
>           - **Slow** layers 999 · lasts 10s · multiplier 0.6
>           - **SlowModifierForTag (MoabSlow)** tag Moabs · slow Id SlowInk · slow Multiplier 1.2
>           - **SlowModifierForTag (DdtSlow)** tag Ddt · slow Id SlowInk · slow Multiplier 1 · reset To Unmodified yes · prevent Mutation yes
>           - **SlowModifierForTag (ZomgSlow)** tag Zomg · slow Id SlowInk · slow Multiplier 1 · reset To Unmodified yes · prevent Mutation yes
> - **Attack (AttackTentacle1)** camo ✗
>   - **Weapon** cooldown 1.5s · start In Cooldown yes · custom Start Cooldown 0.5
>     - **Projectile** pierce ∞
>       - **Lifetime** lasts 1.5s
>       - **Instant** ignore Target Z yes · dont Follow Target yes
>       - **CreateProjectileOnInterval** is Buffed By Rate yes · use Raw Weapon Rate yes · only Emit Once yes
>         - **Projectile (Explosion)** pierce 50 · can Collision Be Blocked By Map Los yes
>           - **Damage** damage 50 · can't damage Lead
>           - **Lifetime** rounds 1 · lasts 0.1s
>           - **Bonus damage (Ceramic)** +6 damage vs Ceramic
>     - **FilterTargetAngle** field Of View 45 · base Tower Rotation Offset 22.5 · ignore Tower Rotation yes
> - **Attack (AttackTentacle2)** camo ✗
>   - **Weapon** cooldown 1.5s · start In Cooldown yes · custom Start Cooldown 0.5
>     - **Projectile** pierce 9
>       - **Lifetime** lasts 1s
>       - **Instant** ignore Target Z yes · dont Follow Target yes
>       - **CreateProjectileOnInterval** is Buffed By Rate yes · use Raw Weapon Rate yes · only Emit Once yes
>         - **Projectile (Explosion)** pierce 50 · can Collision Be Blocked By Map Los yes
>           - **Damage** damage 50 · can't damage Lead
>           - **Lifetime** rounds 1 · lasts 0.1s
>           - **Bonus damage (Ceramic)** +6 damage vs Ceramic
>     - **FilterTargetAngle** field Of View 45 · base Tower Rotation Offset 67.5 · ignore Tower Rotation yes
> - **Attack (AttackTentacle3)** camo ✗
>   - **Weapon** cooldown 1.5s · start In Cooldown yes · custom Start Cooldown 0.5
>     - **Projectile** pierce 9
>       - **Lifetime** lasts 1s
>       - **Instant** ignore Target Z yes · dont Follow Target yes
>       - **CreateProjectileOnInterval** is Buffed By Rate yes · use Raw Weapon Rate yes · only Emit Once yes
>         - **Projectile (Explosion)** pierce 50 · can Collision Be Blocked By Map Los yes
>           - **Damage** damage 50 · can't damage Lead
>           - **Lifetime** rounds 1 · lasts 0.1s
>           - **Bonus damage (Ceramic)** +6 damage vs Ceramic
>     - **FilterTargetAngle** field Of View 45 · base Tower Rotation Offset 112.5 · ignore Tower Rotation yes
> - **Attack (AttackTentacle4)** camo ✗
>   - **Weapon** cooldown 1.5s · start In Cooldown yes · custom Start Cooldown 0.5
>     - **Projectile** pierce 9
>       - **Lifetime** lasts 1s
>       - **Instant** ignore Target Z yes · dont Follow Target yes
>       - **CreateProjectileOnInterval** is Buffed By Rate yes · use Raw Weapon Rate yes · only Emit Once yes
>         - **Projectile (Explosion)** pierce 50 · can Collision Be Blocked By Map Los yes
>           - **Damage** damage 50 · can't damage Lead
>           - **Lifetime** rounds 1 · lasts 0.1s
>           - **Bonus damage (Ceramic)** +6 damage vs Ceramic
>     - **FilterTargetAngle** field Of View 45 · base Tower Rotation Offset 157.5 · ignore Tower Rotation yes
> - **Attack (AttackTentacle5)** camo ✗
>   - **Weapon** cooldown 1.5s · start In Cooldown yes · custom Start Cooldown 0.5
>     - **Projectile** pierce 9
>       - **Lifetime** lasts 1s
>       - **Instant** ignore Target Z yes · dont Follow Target yes
>       - **CreateProjectileOnInterval** is Buffed By Rate yes · use Raw Weapon Rate yes · only Emit Once yes
>         - **Projectile (Explosion)** pierce 50 · can Collision Be Blocked By Map Los yes
>           - **Damage** damage 50 · can't damage Lead
>           - **Lifetime** rounds 1 · lasts 0.1s
>           - **Bonus damage (Ceramic)** +6 damage vs Ceramic
>     - **FilterTargetAngle** field Of View 45 · base Tower Rotation Offset 202.5 · ignore Tower Rotation yes
> - **Attack (AttackTentacle6)** camo ✗
>   - **Weapon** cooldown 1.5s · start In Cooldown yes · custom Start Cooldown 0.5
>     - **Projectile** pierce 9
>       - **Lifetime** lasts 1s
>       - **Instant** ignore Target Z yes · dont Follow Target yes
>       - **CreateProjectileOnInterval** is Buffed By Rate yes · use Raw Weapon Rate yes · only Emit Once yes
>         - **Projectile (Explosion)** pierce 50 · can Collision Be Blocked By Map Los yes
>           - **Damage** damage 50 · can't damage Lead
>           - **Lifetime** rounds 1 · lasts 0.1s
>           - **Bonus damage (Ceramic)** +6 damage vs Ceramic
>     - **FilterTargetAngle** field Of View 45 · base Tower Rotation Offset 247.5 · ignore Tower Rotation yes
> - **Attack (AttackTentacle7)** camo ✗
>   - **Weapon** cooldown 1.5s · start In Cooldown yes · custom Start Cooldown 0.5
>     - **Projectile** pierce 9
>       - **Lifetime** lasts 1s
>       - **Instant** ignore Target Z yes · dont Follow Target yes
>       - **CreateProjectileOnInterval** is Buffed By Rate yes · use Raw Weapon Rate yes · only Emit Once yes
>         - **Projectile (Explosion)** pierce 50 · can Collision Be Blocked By Map Los yes
>           - **Damage** damage 50 · can't damage Lead
>           - **Lifetime** rounds 1 · lasts 0.1s
>           - **Bonus damage (Ceramic)** +6 damage vs Ceramic
>     - **FilterTargetAngle** field Of View 45 · base Tower Rotation Offset 292.5 · ignore Tower Rotation yes
> - **Attack (AttackTentacle8)** camo ✗
>   - **Weapon** cooldown 1.5s · start In Cooldown yes · custom Start Cooldown 0.5
>     - **Projectile** pierce 9
>       - **Lifetime** lasts 1s
>       - **Instant** ignore Target Z yes · dont Follow Target yes
>       - **CreateProjectileOnInterval** is Buffed By Rate yes · use Raw Weapon Rate yes · only Emit Once yes
>         - **Projectile (Explosion)** pierce 50 · can Collision Be Blocked By Map Los yes
>           - **Damage** damage 50 · can't damage Lead
>           - **Lifetime** rounds 1 · lasts 0.1s
>           - **Bonus damage (Ceramic)** +6 damage vs Ceramic
>     - **FilterTargetAngle** field Of View 45 · base Tower Rotation Offset 337.5 · ignore Tower Rotation yes
> - **PiercePercentageSupport** percent Increase 1.4
%% col-end %%

## Path 2

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 1 · Sharper Prongs**
**$200** · E $170 · H $215 · I $240
Total $500 · XP to unlock 150
*Can pop more Bloons with each attack.*
%% col-break:68 %%
**Changes** (010)
- **Attack › Weapon › Projectile**: pierce 2 → pierce 3
- **Attack › Weapon › Projectile › On pierce used up › Projectile (TridentAOE)**: max pierce 3 → max pierce 6 · pierce 3 → pierce 6
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 2 · Tidal Chill**
**$225** · E $190 · H $245 · I $270
Total $725 · XP to unlock 700
*Icy tridents are larger and can freeze Bloons.*
%% col-break:68 %%
**Changes** (020)
- new **Attack › Weapon › Projectile › On pierce used up › Projectile (TridentAOE) › Freeze**: layers 4 · apply After Damage yes · lasts 0.5s
- new **Attack › Weapon › Projectile › On pierce used up › Projectile (TridentAOE) › Freeze › Damage**: damage 2 · can't damage Lead
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 3 · Riptide Champion**
**$2,000** · E $1,700 · H $2,160 · I $2,400
Total $2,725 · XP to unlock 2,500
*Mermonkey draws energy from the sea. Tridents can pop Lead Bloons, grow in power as they travel, and crash with devastating force.*
%% col-break:68 %%
**Changes** (030)
- **Tower**: range 28 → range 32
- **Attack › Weapon**: cooldown 1.2s → cooldown 1.5s
- **Attack › Weapon › Projectile**: pierce 3 → pierce 25
- new **Attack › Weapon › Projectile › FilterBloonIfDamageType**: if Cant Hit Bloon Properties 4
- new **Attack › Weapon › Projectile › Damage**: damage 4 · can't damage White, Purple
- **Attack › Weapon › Projectile › Travel**: speed 200 → speed 130 · lasts 1s → lasts 1.538s
- new **Attack › Weapon › Projectile › Filter › FilterBloonIfDamageType**: if Cant Hit Bloon Properties 4
- new **Attack › Weapon › Projectile › ScaleDamageWithTime**: max damage 3 · scale Per Second 0.5 · base Damage 1
- new **Attack › Weapon › Projectile › ScaleProjectileOverTime**: base Scale 1 · max Scale 20 · scale Per Second 10 · effect Offset 15
- new **Attack › Weapon › Projectile › ScaleProjectileOverTime › Projectile (SplitProjectile)**: pierce 25
- new **Attack › Weapon › Projectile › ScaleProjectileOverTime › Projectile (SplitProjectile) › FilterBloonIfDamageType**: if Cant Hit Bloon Properties 4
- new **Attack › Weapon › Projectile › ScaleProjectileOverTime › Projectile (SplitProjectile) › Damage**: damage 4 · can't damage White, Purple
- new **Attack › Weapon › Projectile › ScaleProjectileOverTime › Projectile (SplitProjectile) › Travel**: speed 100 · lasts 2s
- new **Attack › Weapon › Projectile › ScaleProjectileOverTime › Projectile (SplitProjectile) › Filter › FilterBloonIfDamageType**: if Cant Hit Bloon Properties 4
- new **Attack › Weapon › Projectile › ScaleProjectileOverTime › Projectile (SplitProjectile) › ScaleDamageWithTime**: max damage 20
- new **Attack › Weapon › Projectile › ScaleProjectileOverTime › Projectile (SplitProjectile) › ScaleProjectileOverTime**: base Scale 20 · max Scale 20 · scale Per Second -20 · effect Offset -5
- new **Attack › Weapon › Projectile › ScaleProjectileOverTime › Projectile (SplitProjectile) › DamageModifierForBloonState**: bloon State Ice · bloon States Ice · damage Multiplier 1 · damage Additive 2 · must Be Modified yes
- new **Attack › Weapon › Projectile › ScaleProjectileOverTime › Projectile (SplitProjectile) › Freeze**: layers ∞ · apply After Damage yes · lasts 1s
- new **Attack › Weapon › Projectile › ScaleProjectileOverTime › Projectile (SplitProjectile) › Freeze › Damage**: damage 4 · can't damage White, Purple
- new **Attack › Weapon › Projectile › ScaleProjectileOverTime › Projectile (SplitProjectile) › FreezeModifierForTags**: freeze Id Ice: MermonkeyFreeze · freeze Time Multiplier 0.5
- new **Attack › Weapon › Projectile › ScaleProjectileOverTime › Emission**: spread 180° · offset 180 · use Projectile Rotation yes · count 2
- new **Attack › Weapon › Projectile › Freeze**: layers ∞ · apply After Damage yes · lasts 1s
- new **Attack › Weapon › Projectile › Freeze › Damage**: damage 4 · can't damage White, Purple
- new **Attack › Weapon › Projectile › DamageModifierForBloonState**: bloon State Ice · bloon States Ice · damage Multiplier 1 · damage Additive 2 · must Be Modified yes
- new **Attack › Weapon › Projectile › FreezeModifierForTags**: freeze Id Ice: MermonkeyFreeze · freeze Time Multiplier 0.5
- removed **Attack › Weapon › Projectile › On pierce used up**
- removed **Attack › Weapon › Projectile › On pierce used up › Projectile (TridentAOE)**
- removed **Attack › Weapon › Projectile › On pierce used up › Projectile (TridentAOE) › Damage**
- removed **Attack › Weapon › Projectile › On pierce used up › Projectile (TridentAOE) › Lifetime**
- removed **Attack › Weapon › Projectile › On pierce used up › Projectile (TridentAOE) › Freeze**
- removed **Attack › Weapon › Projectile › On pierce used up › Projectile (TridentAOE) › Freeze › Damage**

> [!abstract]- Full stats at 030
> - **Tower** range 32
> - **PlacementAreaTypeRangeBuff** range Multiplier 1.35
> - **Attack** camo ✗
>   - **Weapon** cooldown 1.5s
>     - **Projectile** pierce 25
>       - **FilterBloonIfDamageType** if Cant Hit Bloon Properties 4
>       - **Damage** damage 4 · can't damage White, Purple
>       - **Travel** speed 130 · lasts 1.538s
>         - **FilterBloonIfDamageType** if Cant Hit Bloon Properties 4
>       - **ScaleDamageWithTime** max damage 3 · scale Per Second 0.5 · base Damage 1
>       - **ScaleProjectileOverTime** base Scale 1 · max Scale 20 · scale Per Second 10 · effect Offset 15
>         - **Projectile (SplitProjectile)** pierce 25
>           - **FilterBloonIfDamageType** if Cant Hit Bloon Properties 4
>           - **Damage** damage 4 · can't damage White, Purple
>           - **Travel** speed 100 · lasts 2s
>             - **FilterBloonIfDamageType** if Cant Hit Bloon Properties 4
>           - **ScaleDamageWithTime** max damage 20
>           - **ScaleProjectileOverTime** base Scale 20 · max Scale 20 · scale Per Second -20 · effect Offset -5
>           - **DamageModifierForBloonState** bloon State Ice · bloon States Ice · damage Multiplier 1 · damage Additive 2 · must Be Modified yes
>           - **Freeze** layers ∞ · apply After Damage yes · lasts 1s
>             - **Damage** damage 4 · can't damage White, Purple
>           - **FreezeModifierForTags** freeze Id Ice: MermonkeyFreeze · freeze Time Multiplier 0.5
>         - **Emission** spread 180° · offset 180 · use Projectile Rotation yes · count 2
>       - **Freeze** layers ∞ · apply After Damage yes · lasts 1s
>         - **Damage** damage 4 · can't damage White, Purple
>       - **DamageModifierForBloonState** bloon State Ice · bloon States Ice · damage Multiplier 1 · damage Additive 2 · must Be Modified yes
>       - **FreezeModifierForTags** freeze Id Ice: MermonkeyFreeze · freeze Time Multiplier 0.5
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 4 · Arctic Knight**
**$8,000** · E $6,800 · H $8,640 · I $9,600
Total $10,725 · XP to unlock 16,000
*Tridents grow in power faster. Ice Jet ability: Launches a barrage of bouncing ice balls following target priority, or targeted point.*
%% col-break:68 %%
**Changes** (040)
- **Attack › Weapon › Projectile › Damage**: damage 4 → damage 8
- **Attack › Weapon › Projectile › ScaleDamageWithTime**: scale Per Second 0.5 → scale Per Second 0.75
- **Attack › Weapon › Projectile › ScaleProjectileOverTime › Projectile (SplitProjectile) › Damage**: damage 4 → damage 8
- **Attack › Weapon › Projectile › ScaleProjectileOverTime › Projectile (SplitProjectile) › DamageModifierForBloonState**: damage Additive 2 → damage Additive 4
- new **Attack › Weapon › Projectile › ScaleProjectileOverTime › Projectile (SplitProjectile) › Bonus damage (Moabs)**: +8 damage vs Moabs
- **Attack › Weapon › Projectile › ScaleProjectileOverTime › Projectile (SplitProjectile) › Freeze › Damage**: damage 4 → damage 8
- new **Attack › Weapon › Projectile › ScaleProjectileOverTime › Projectile (SplitProjectile) › AddHeatToBloon**: heat Amount -10
- **Attack › Weapon › Projectile › Freeze**: layers ∞ → layers 5
- **Attack › Weapon › Projectile › Freeze › Damage**: damage 4 → damage 8
- **Attack › Weapon › Projectile › DamageModifierForBloonState**: damage Additive 2 → damage Additive 4
- new **Attack › Weapon › Projectile › Bonus damage (Moabs)**: +8 damage vs Moabs
- new **Attack › Weapon › Projectile › AddHeatToBloon**: heat Amount -10
- new **Ability (MermonkyAbility)**: cooldown 45s
- new **Ability (MermonkyAbility) › MutateRemoveAllAttacksOnAbilityActivate**: lasts 3s · exclude Ability Attacks yes
- new **Ability (MermonkyAbility) › Activates attack**: lasts 3s
- new **Ability (MermonkyAbility) › Activates attack › Attack**: camo ✗ · range ∞ · attack Through Walls yes
- new **Ability (MermonkyAbility) › Activates attack › Attack › Weapon**: cooldown 0.1s
- new **Ability (MermonkyAbility) › Activates attack › Attack › Weapon › Emission**: spread 30° · count 1
- new **Ability (MermonkyAbility) › Activates attack › Attack › Weapon › Projectile**: pierce 240
- new **Ability (MermonkyAbility) › Activates attack › Attack › Weapon › Projectile › FilterBloonIfDamageType**: if Cant Hit Bloon Properties 4
- new **Ability (MermonkyAbility) › Activates attack › Attack › Weapon › Projectile › Damage**: damage 20 · can't damage White, Purple
- new **Ability (MermonkyAbility) › Activates attack › Attack › Weapon › Projectile › Travel**: speed 260 · lasts 7.5s
- new **Ability (MermonkyAbility) › Activates attack › Attack › Weapon › Projectile › Filter › FilterBloonIfDamageType**: if Cant Hit Bloon Properties 4
- new **Ability (MermonkyAbility) › Activates attack › Attack › Weapon › Projectile › Freeze**: layers 3 · lasts 3s
- new **Ability (MermonkyAbility) › Activates attack › Attack › Weapon › Projectile › Freeze › Damage**: damage 20 · can't damage White, Purple
- new **Ability (MermonkyAbility) › Activates attack › Attack › Weapon › Projectile › Lifetime**: rounds 1 · lasts 15s
- new **Ability (MermonkyAbility) › Activates attack › Attack › Weapon › Projectile › AddHeatToBloon**: heat Amount -50

> [!abstract]- Full stats at 040
> - **Tower** range 32
> - **PlacementAreaTypeRangeBuff** range Multiplier 1.35
> - **Attack** camo ✗
>   - **Weapon** cooldown 1.5s
>     - **Projectile** pierce 25
>       - **FilterBloonIfDamageType** if Cant Hit Bloon Properties 4
>       - **Damage** damage 8 · can't damage White, Purple
>       - **Travel** speed 130 · lasts 1.538s
>         - **FilterBloonIfDamageType** if Cant Hit Bloon Properties 4
>       - **ScaleDamageWithTime** max damage 3 · scale Per Second 0.75 · base Damage 1
>       - **ScaleProjectileOverTime** base Scale 1 · max Scale 20 · scale Per Second 10 · effect Offset 15
>         - **Projectile (SplitProjectile)** pierce 25
>           - **FilterBloonIfDamageType** if Cant Hit Bloon Properties 4
>           - **Damage** damage 8 · can't damage White, Purple
>           - **Travel** speed 100 · lasts 2s
>             - **FilterBloonIfDamageType** if Cant Hit Bloon Properties 4
>           - **ScaleDamageWithTime** max damage 20
>           - **ScaleProjectileOverTime** base Scale 20 · max Scale 20 · scale Per Second -20 · effect Offset -5
>           - **DamageModifierForBloonState** bloon State Ice · bloon States Ice · damage Multiplier 1 · damage Additive 4 · must Be Modified yes
>           - **Bonus damage (Moabs)** +8 damage vs Moabs
>           - **Freeze** layers ∞ · apply After Damage yes · lasts 1s
>             - **Damage** damage 8 · can't damage White, Purple
>           - **AddHeatToBloon** heat Amount -10
>           - **FreezeModifierForTags** freeze Id Ice: MermonkeyFreeze · freeze Time Multiplier 0.5
>         - **Emission** spread 180° · offset 180 · use Projectile Rotation yes · count 2
>       - **Freeze** layers 5 · apply After Damage yes · lasts 1s
>         - **Damage** damage 8 · can't damage White, Purple
>       - **DamageModifierForBloonState** bloon State Ice · bloon States Ice · damage Multiplier 1 · damage Additive 4 · must Be Modified yes
>       - **Bonus damage (Moabs)** +8 damage vs Moabs
>       - **AddHeatToBloon** heat Amount -10
>       - **FreezeModifierForTags** freeze Id Ice: MermonkeyFreeze · freeze Time Multiplier 0.5
> - **Ability (MermonkyAbility)** cooldown 45s
>   - **MutateRemoveAllAttacksOnAbilityActivate** lasts 3s · exclude Ability Attacks yes
>   - **Activates attack** lasts 3s
>     - **Attack** camo ✗ · range ∞ · attack Through Walls yes
>       - **Weapon** cooldown 0.1s
>         - **Emission** spread 30° · count 1
>         - **Projectile** pierce 240
>           - **FilterBloonIfDamageType** if Cant Hit Bloon Properties 4
>           - **Damage** damage 20 · can't damage White, Purple
>           - **Travel** speed 260 · lasts 7.5s
>             - **FilterBloonIfDamageType** if Cant Hit Bloon Properties 4
>           - **Freeze** layers 3 · lasts 3s
>             - **Damage** damage 20 · can't damage White, Purple
>           - **Lifetime** rounds 1 · lasts 15s
>           - **AddHeatToBloon** heat Amount -50
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 5 · Popseidon**
**$52,000** · E $44,200 · H $56,160 · I $62,400
Total $62,725 · XP to unlock 70,000
*Popseidon's Ice Jet ability draws such power that a rogue wave floods the map with supercooled water, freezing all Bloons and reclaiming the weak for the sea.*
%% col-break:68 %%
**Changes** (050)
- **Tower**: range 32 → range 40
- **Attack › Weapon**: cooldown 1.5s → cooldown 0.75s
- **Attack › Weapon › Projectile › Damage**: damage 8 → damage 15
- **Attack › Weapon › Projectile › ScaleProjectileOverTime › Projectile (SplitProjectile) › Damage**: damage 8 → damage 15
- **Attack › Weapon › Projectile › ScaleProjectileOverTime › Projectile (SplitProjectile) › DamageModifierForBloonState**: damage Additive 4 → damage Additive 7.5
- **Attack › Weapon › Projectile › ScaleProjectileOverTime › Projectile (SplitProjectile) › Bonus damage (Moabs)**: +8 damage vs Moabs → +15 damage vs Moabs
- **Attack › Weapon › Projectile › ScaleProjectileOverTime › Projectile (SplitProjectile) › Freeze › Damage**: damage 8 → damage 15
- **Attack › Weapon › Projectile › Freeze › Damage**: damage 8 → damage 15
- **Attack › Weapon › Projectile › DamageModifierForBloonState**: damage Additive 4 → damage Additive 7.5
- **Attack › Weapon › Projectile › Bonus damage (Moabs)**: +8 damage vs Moabs → +15 damage vs Moabs
- new **Attack › Weapon (Weapon2)**: cooldown 0.75s
- new **Attack › Weapon (Weapon2) › Emission**: spread 45° · count 2
- new **Attack › Weapon (Weapon2) › Projectile**: pierce 25
- new **Attack › Weapon (Weapon2) › Projectile › FilterBloonIfDamageType**: if Cant Hit Bloon Properties 4
- new **Attack › Weapon (Weapon2) › Projectile › Damage**: damage 15 · can't damage White, Purple
- new **Attack › Weapon (Weapon2) › Projectile › Travel**: speed 130 · lasts 1.538s
- new **Attack › Weapon (Weapon2) › Projectile › Filter › FilterBloonIfDamageType**: if Cant Hit Bloon Properties 4
- new **Attack › Weapon (Weapon2) › Projectile › ScaleDamageWithTime**: max damage 3 · scale Per Second 0.75 · base Damage 1
- new **Attack › Weapon (Weapon2) › Projectile › ScaleProjectileOverTime**: base Scale 1 · max Scale 20 · scale Per Second 9 · effect Offset 15
- new **Attack › Weapon (Weapon2) › Projectile › ScaleProjectileOverTime › Projectile (SplitProjectile)**: pierce 25
- new **Attack › Weapon (Weapon2) › Projectile › ScaleProjectileOverTime › Projectile (SplitProjectile) › FilterBloonIfDamageType**: if Cant Hit Bloon Properties 4
- new **Attack › Weapon (Weapon2) › Projectile › ScaleProjectileOverTime › Projectile (SplitProjectile) › Damage**: damage 15 · can't damage White, Purple
- new **Attack › Weapon (Weapon2) › Projectile › ScaleProjectileOverTime › Projectile (SplitProjectile) › Travel**: speed 130 · lasts 1.538s
- new **Attack › Weapon (Weapon2) › Projectile › ScaleProjectileOverTime › Projectile (SplitProjectile) › Filter › FilterBloonIfDamageType**: if Cant Hit Bloon Properties 4
- new **Attack › Weapon (Weapon2) › Projectile › ScaleProjectileOverTime › Projectile (SplitProjectile) › ScaleDamageWithTime**: max damage 20
- new **Attack › Weapon (Weapon2) › Projectile › ScaleProjectileOverTime › Projectile (SplitProjectile) › ScaleProjectileOverTime**: base Scale 20 · max Scale 20 · scale Per Second -20 · effect Offset -5
- new **Attack › Weapon (Weapon2) › Projectile › ScaleProjectileOverTime › Projectile (SplitProjectile) › DamageModifierForBloonState**: bloon State Ice · bloon States Ice · damage Multiplier 1 · damage Additive 7.5 · must Be Modified yes
- new **Attack › Weapon (Weapon2) › Projectile › ScaleProjectileOverTime › Projectile (SplitProjectile) › Bonus damage (Moabs)**: +15 damage vs Moabs
- new **Attack › Weapon (Weapon2) › Projectile › ScaleProjectileOverTime › Projectile (SplitProjectile) › Freeze**: layers ∞ · apply After Damage yes · lasts 1s
- new **Attack › Weapon (Weapon2) › Projectile › ScaleProjectileOverTime › Projectile (SplitProjectile) › Freeze › Damage**: damage 15 · can't damage White, Purple
- new **Attack › Weapon (Weapon2) › Projectile › ScaleProjectileOverTime › Projectile (SplitProjectile) › AddHeatToBloon**: heat Amount -10
- new **Attack › Weapon (Weapon2) › Projectile › ScaleProjectileOverTime › Emission**: spread 180° · offset 180 · use Projectile Rotation yes · count 2
- new **Attack › Weapon (Weapon2) › Projectile › Freeze**: layers 5 · apply After Damage yes · lasts 1s
- new **Attack › Weapon (Weapon2) › Projectile › Freeze › Damage**: damage 15 · can't damage White, Purple
- new **Attack › Weapon (Weapon2) › Projectile › DamageModifierForBloonState**: bloon State Ice · bloon States Ice · damage Multiplier 1 · damage Additive 7.5 · must Be Modified yes
- new **Attack › Weapon (Weapon2) › Projectile › Bonus damage (Moabs)**: +15 damage vs Moabs
- new **Attack › Weapon (Weapon2) › Projectile › AddHeatToBloon**: heat Amount -10
- new **Ability (MermonkyAbilityBig)**: cooldown 45s
- new **Ability (MermonkyAbilityBig) › MutateRemoveAllAttacksOnAbilityActivate**: lasts 3s · exclude Ability Attacks yes
- new **Ability (MermonkyAbilityBig) › Activates attack**: lasts 3s
- new **Ability (MermonkyAbilityBig) › Activates attack › Attack**: camo ✗ · range ∞ · attack Through Walls yes
- new **Ability (MermonkyAbilityBig) › Activates attack › Attack › Weapon**: cooldown 0.1s
- new **Ability (MermonkyAbilityBig) › Activates attack › Attack › Weapon › Emission**: spread 30° · count 1
- new **Ability (MermonkyAbilityBig) › Activates attack › Attack › Weapon › Projectile**: pierce 240
- new **Ability (MermonkyAbilityBig) › Activates attack › Attack › Weapon › Projectile › FilterBloonIfDamageType**: if Cant Hit Bloon Properties 4
- new **Ability (MermonkyAbilityBig) › Activates attack › Attack › Weapon › Projectile › Damage**: damage 30 · can't damage White, Purple
- new **Ability (MermonkyAbilityBig) › Activates attack › Attack › Weapon › Projectile › Travel**: speed 260 · lasts 15s
- new **Ability (MermonkyAbilityBig) › Activates attack › Attack › Weapon › Projectile › Filter › FilterBloonIfDamageType**: if Cant Hit Bloon Properties 4
- new **Ability (MermonkyAbilityBig) › Activates attack › Attack › Weapon › Projectile › Bounces off map edge**: change Rotation yes
- new **Ability (MermonkyAbilityBig) › Activates attack › Attack › Weapon › Projectile › Freeze**: layers 3 · lasts 3s
- new **Ability (MermonkyAbilityBig) › Activates attack › Attack › Weapon › Projectile › Freeze › Damage**: damage 30 · can't damage White, Purple
- new **Ability (MermonkyAbilityBig) › Activates attack › Attack › Weapon › Projectile › Lifetime**: rounds 1 · lasts 20s
- new **Ability (MermonkyAbilityBig) › Activates attack › Attack › Weapon › Projectile › AddHeatToBloon**: heat Amount -100
- new **Ability (MermonkyAbilityBig) › Activates attack › Attack › Weapon (WeaponGlobalDamage)**: cooldown 7s
- new **Ability (MermonkyAbilityBig) › Activates attack › Attack › Weapon (WeaponGlobalDamage) › Projectile (SnowstormProjectile)**: pierce ∞
- new **Ability (MermonkyAbilityBig) › Activates attack › Attack › Weapon (WeaponGlobalDamage) › Projectile (SnowstormProjectile) › Lifetime**: lasts 0.05s
- new **Ability (MermonkyAbilityBig) › Activates attack › Attack › Weapon (WeaponGlobalDamage) › Projectile (SnowstormProjectile) › Slow**: layers 10 · lasts 8s · multiplier 0.5
- new **Ability (MermonkyAbilityBig) › Activates attack › Attack › Weapon (WeaponGlobalDamage) › Projectile (SnowstormProjectile) › Damage**: damage 70 · can't damage White, Purple · ignore Immunity Destroy yes
- new **Ability (MermonkyAbilityBig) › Activates attack › Attack › Weapon (WeaponGlobalDamage) › Projectile (SnowstormProjectile) › AddHeatToBloon**: heat Amount -10
- new **Ability (MermonkyAbilityBig) › Activates attack › Attack › Weapon (WeaponGlobalDamage) › Projectile (SnowstormProjectile) › DamageModifierForBloonState**: bloon State Freeze · bloon States Freeze · damage Multiplier 1 · damage Additive 70
- removed **Ability (MermonkyAbility)**
- removed **Ability (MermonkyAbility) › MutateRemoveAllAttacksOnAbilityActivate**
- removed **Ability (MermonkyAbility) › Activates attack**
- removed **Ability (MermonkyAbility) › Activates attack › Attack**
- removed **Ability (MermonkyAbility) › Activates attack › Attack › Weapon**
- removed **Ability (MermonkyAbility) › Activates attack › Attack › Weapon › Emission**
- removed **Ability (MermonkyAbility) › Activates attack › Attack › Weapon › Projectile**
- removed **Ability (MermonkyAbility) › Activates attack › Attack › Weapon › Projectile › FilterBloonIfDamageType**
- removed **Ability (MermonkyAbility) › Activates attack › Attack › Weapon › Projectile › Damage**
- removed **Ability (MermonkyAbility) › Activates attack › Attack › Weapon › Projectile › Travel**
- removed **Ability (MermonkyAbility) › Activates attack › Attack › Weapon › Projectile › Filter › FilterBloonIfDamageType**
- removed **Ability (MermonkyAbility) › Activates attack › Attack › Weapon › Projectile › Freeze**
- removed **Ability (MermonkyAbility) › Activates attack › Attack › Weapon › Projectile › Freeze › Damage**
- removed **Ability (MermonkyAbility) › Activates attack › Attack › Weapon › Projectile › Lifetime**
- removed **Ability (MermonkyAbility) › Activates attack › Attack › Weapon › Projectile › AddHeatToBloon**

> [!abstract]- Full stats at 050
> - **Tower** range 40
> - **PlacementAreaTypeRangeBuff** range Multiplier 1.35
> - **Attack** camo ✗
>   - **Weapon** cooldown 0.75s
>     - **Projectile** pierce 25
>       - **FilterBloonIfDamageType** if Cant Hit Bloon Properties 4
>       - **Damage** damage 15 · can't damage White, Purple
>       - **Travel** speed 130 · lasts 1.538s
>         - **FilterBloonIfDamageType** if Cant Hit Bloon Properties 4
>       - **ScaleDamageWithTime** max damage 3 · scale Per Second 0.75 · base Damage 1
>       - **ScaleProjectileOverTime** base Scale 1 · max Scale 20 · scale Per Second 10 · effect Offset 15
>         - **Projectile (SplitProjectile)** pierce 25
>           - **FilterBloonIfDamageType** if Cant Hit Bloon Properties 4
>           - **Damage** damage 15 · can't damage White, Purple
>           - **Travel** speed 100 · lasts 2s
>             - **FilterBloonIfDamageType** if Cant Hit Bloon Properties 4
>           - **ScaleDamageWithTime** max damage 20
>           - **ScaleProjectileOverTime** base Scale 20 · max Scale 20 · scale Per Second -20 · effect Offset -5
>           - **DamageModifierForBloonState** bloon State Ice · bloon States Ice · damage Multiplier 1 · damage Additive 7.5 · must Be Modified yes
>           - **Bonus damage (Moabs)** +15 damage vs Moabs
>           - **Freeze** layers ∞ · apply After Damage yes · lasts 1s
>             - **Damage** damage 15 · can't damage White, Purple
>           - **AddHeatToBloon** heat Amount -10
>           - **FreezeModifierForTags** freeze Id Ice: MermonkeyFreeze · freeze Time Multiplier 0.5
>         - **Emission** spread 180° · offset 180 · use Projectile Rotation yes · count 2
>       - **Freeze** layers 5 · apply After Damage yes · lasts 1s
>         - **Damage** damage 15 · can't damage White, Purple
>       - **DamageModifierForBloonState** bloon State Ice · bloon States Ice · damage Multiplier 1 · damage Additive 7.5 · must Be Modified yes
>       - **Bonus damage (Moabs)** +15 damage vs Moabs
>       - **AddHeatToBloon** heat Amount -10
>       - **FreezeModifierForTags** freeze Id Ice: MermonkeyFreeze · freeze Time Multiplier 0.5
>   - **Weapon (Weapon2)** cooldown 0.75s
>     - **Emission** spread 45° · count 2
>     - **Projectile** pierce 25
>       - **FilterBloonIfDamageType** if Cant Hit Bloon Properties 4
>       - **Damage** damage 15 · can't damage White, Purple
>       - **Travel** speed 130 · lasts 1.538s
>         - **FilterBloonIfDamageType** if Cant Hit Bloon Properties 4
>       - **ScaleDamageWithTime** max damage 3 · scale Per Second 0.75 · base Damage 1
>       - **ScaleProjectileOverTime** base Scale 1 · max Scale 20 · scale Per Second 9 · effect Offset 15
>         - **Projectile (SplitProjectile)** pierce 25
>           - **FilterBloonIfDamageType** if Cant Hit Bloon Properties 4
>           - **Damage** damage 15 · can't damage White, Purple
>           - **Travel** speed 130 · lasts 1.538s
>             - **FilterBloonIfDamageType** if Cant Hit Bloon Properties 4
>           - **ScaleDamageWithTime** max damage 20
>           - **ScaleProjectileOverTime** base Scale 20 · max Scale 20 · scale Per Second -20 · effect Offset -5
>           - **DamageModifierForBloonState** bloon State Ice · bloon States Ice · damage Multiplier 1 · damage Additive 7.5 · must Be Modified yes
>           - **Bonus damage (Moabs)** +15 damage vs Moabs
>           - **Freeze** layers ∞ · apply After Damage yes · lasts 1s
>             - **Damage** damage 15 · can't damage White, Purple
>           - **AddHeatToBloon** heat Amount -10
>         - **Emission** spread 180° · offset 180 · use Projectile Rotation yes · count 2
>       - **Freeze** layers 5 · apply After Damage yes · lasts 1s
>         - **Damage** damage 15 · can't damage White, Purple
>       - **DamageModifierForBloonState** bloon State Ice · bloon States Ice · damage Multiplier 1 · damage Additive 7.5 · must Be Modified yes
>       - **Bonus damage (Moabs)** +15 damage vs Moabs
>       - **AddHeatToBloon** heat Amount -10
> - **Ability (MermonkyAbilityBig)** cooldown 45s
>   - **MutateRemoveAllAttacksOnAbilityActivate** lasts 3s · exclude Ability Attacks yes
>   - **Activates attack** lasts 3s
>     - **Attack** camo ✗ · range ∞ · attack Through Walls yes
>       - **Weapon** cooldown 0.1s
>         - **Emission** spread 30° · count 1
>         - **Projectile** pierce 240
>           - **FilterBloonIfDamageType** if Cant Hit Bloon Properties 4
>           - **Damage** damage 30 · can't damage White, Purple
>           - **Travel** speed 260 · lasts 15s
>             - **FilterBloonIfDamageType** if Cant Hit Bloon Properties 4
>           - **Bounces off map edge** change Rotation yes
>           - **Freeze** layers 3 · lasts 3s
>             - **Damage** damage 30 · can't damage White, Purple
>           - **Lifetime** rounds 1 · lasts 20s
>           - **AddHeatToBloon** heat Amount -100
>       - **Weapon (WeaponGlobalDamage)** cooldown 7s
>         - **Projectile (SnowstormProjectile)** pierce ∞
>           - **Lifetime** lasts 0.05s
>           - **Slow** layers 10 · lasts 8s · multiplier 0.5
>           - **Damage** damage 70 · can't damage White, Purple · ignore Immunity Destroy yes
>           - **AddHeatToBloon** heat Amount -10
>           - **DamageModifierForBloonState** bloon State Freeze · bloon States Freeze · damage Multiplier 1 · damage Additive 70
%% col-end %%

## Path 3

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 1 · Echosense Precision**
**$200** · E $170 · H $215 · I $240
Total $500 · XP to unlock 120
*Mermonkey can detect Camo Bloons and tridents seek their target.*
%% col-break:68 %%
**Changes** (001)
- **Attack**: camo ✗ → camo ✓
- new **Attack › Weapon › Projectile › Seeking**: distance 80 · track New Targets yes · max Seek Angle 360 · turn Rate 260
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 2 · Echosense Network**
**$280** · E $240 · H $300 · I $335
Total $780 · XP to unlock 670
*Increases range for all Echosense Mermonkeys. Stacks up to 10 times.*
%% col-break:68 %%
**Changes** (002)
- new **SupportStackingRange**: max Stack Size 10 · max Stacks 10 · range Multiplier 0.075
- new **SupportStackingRange › FilterInBaseTowerId**: base Ids Mermonkey
- new **SupportStackingRange › FilterInTowerTiers**: path1 Max Tier ∞ · path2 Max Tier ∞ · path3 Min Tier 2 · path3 Max Tier ∞
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 3 · Alluring Melody**
**$2,000** · E $1,700 · H $2,160 · I $2,400
Total $2,780 · XP to unlock 3,000
*Entrances non MOAB-Class Bloons with a hypnotic tune, magically detonating all damage over time effects, disrupting Bloon movement, and strips Camo.*
%% col-break:68 %%
**Changes** (003)
- new **LinkProjectileRadiusToTowerRange**: base Tower Range 28 · display Radius 28
- new **LinkProjectileRadiusToTowerRange › Projectile**: pierce 6
- new **LinkProjectileRadiusToTowerRange › Projectile › FilterOutTag**: tag Moabs
- new **LinkProjectileRadiusToTowerRange › Projectile › Lifetime**: lasts 6s
- new **LinkProjectileRadiusToTowerRange › Projectile › TranceBloon**: speed Multiplier 3 · moab Orbit Speed 1 · duration 6 · orbit Radius 30 · radius Bloon Size Multiplier 8 · cooldown 4s · max Dot Damage 50
- new **LinkProjectileRadiusToTowerRange › Projectile › TranceBloon › Damage**: can't damage Purple · ignore Immunity Destroy yes
- new **LinkProjectileRadiusToTowerRange › Projectile › RefreshPierce**: every 0.3 · is Buffed By Rate yes
- new **LinkProjectileRadiusToTowerRange › Projectile › ClearHitBloons**: every 0.3
- new **LinkProjectileRadiusToTowerRange › Projectile › Filter › FilterOutTag**: tag Moabs
- new **LinkProjectileRadiusToTowerRange › Projectile › CollideExtraPierceReduction**: bloon Tag Ceramic · extra Amount 1
- new **LinkProjectileRadiusToTowerRange › Projectile › RemoveBloonModifiers**: cleanse Camo yes
- **Attack › Weapon › Projectile › On pierce used up**: use Bloon Position yes
- **Attack › Weapon › Projectile › On pierce used up › Projectile (TridentAOE)**: max pierce 3 → max pierce 9 · pierce 3 → pierce 9
- new **Attack (AttackTrance)**: camo ✓ · attack Through Walls yes
- new **Attack (AttackTrance) › Weapon**: cooldown 12s · custom Start Cooldown 1
- new **Attack (AttackTrance) › Weapon › Projectile**: pierce 6
- new **Attack (AttackTrance) › Weapon › Projectile › FilterOutTag**: tag Moabs
- new **Attack (AttackTrance) › Weapon › Projectile › Lifetime**: lasts 6s
- new **Attack (AttackTrance) › Weapon › Projectile › TranceBloon**: speed Multiplier 3 · moab Orbit Speed 1 · duration 6 · orbit Radius 30 · radius Bloon Size Multiplier 8 · cooldown 4s · max Dot Damage 50
- new **Attack (AttackTrance) › Weapon › Projectile › TranceBloon › Damage**: can't damage Purple · ignore Immunity Destroy yes
- new **Attack (AttackTrance) › Weapon › Projectile › RefreshPierce**: every 0.3 · is Buffed By Rate yes
- new **Attack (AttackTrance) › Weapon › Projectile › ClearHitBloons**: every 0.3
- new **Attack (AttackTrance) › Weapon › Projectile › Filter › FilterOutTag**: tag Moabs
- new **Attack (AttackTrance) › Weapon › Projectile › CollideExtraPierceReduction**: bloon Tag Ceramic · extra Amount 1
- new **Attack (AttackTrance) › Weapon › Projectile › RemoveBloonModifiers**: cleanse Camo yes
- new **Attack (AttackTrance) › Weapon › WeaponRateMin**: min 12
- new **Attack (AttackTrance) › Weapon › PauseOtherAttacks**: duration 1.2 · duration Frames 72
- new **Attack (AttackTrance) › Filter › FilterWithTag**: moab Tag yes · tag Moabs · inclusive yes · has Moab Tag yes
- new **Attack (AttackTrance) › Filter › FilterMutatedTarget**: mutation Ids Trance

> [!abstract]- Full stats at 003
> - **Tower** range 28
> - **PlacementAreaTypeRangeBuff** range Multiplier 1.35
> - **LinkProjectileRadiusToTowerRange** base Tower Range 28 · display Radius 28
>   - **Projectile** pierce 6
>     - **FilterOutTag** tag Moabs
>     - **Lifetime** lasts 6s
>     - **TranceBloon** speed Multiplier 3 · moab Orbit Speed 1 · duration 6 · orbit Radius 30 · radius Bloon Size Multiplier 8 · cooldown 4s · max Dot Damage 50
>       - **Damage** can't damage Purple · ignore Immunity Destroy yes
>     - **RefreshPierce** every 0.3 · is Buffed By Rate yes
>     - **ClearHitBloons** every 0.3
>       - **FilterOutTag** tag Moabs
>     - **CollideExtraPierceReduction** bloon Tag Ceramic · extra Amount 1
>     - **RemoveBloonModifiers** cleanse Camo yes
> - **Attack** camo ✓
>   - **Weapon** cooldown 1.2s
>     - **Projectile** pierce 2
>       - **Travel** speed 200 · lasts 1s
>       - **On pierce used up** pierce Interval 1 · count ∞ · minimum Time Difference In Frames 2 · use Bloon Position yes
>         - **Projectile (TridentAOE)** max pierce 9 · pierce 9 · can Collision Be Blocked By Map Los yes
>           - **Damage** damage 2 · can't damage Lead
>           - **Lifetime** use Round Time yes · lasts 0.05s
>       - **Seeking** distance 80 · track New Targets yes · max Seek Angle 360 · turn Rate 260
> - **SupportStackingRange** max Stack Size 10 · max Stacks 10 · range Multiplier 0.075
>   - **FilterInBaseTowerId** base Ids Mermonkey
>   - **FilterInTowerTiers** path1 Max Tier ∞ · path2 Max Tier ∞ · path3 Min Tier 2 · path3 Max Tier ∞
> - **Attack (AttackTrance)** camo ✓ · attack Through Walls yes
>   - **Weapon** cooldown 12s · custom Start Cooldown 1
>     - **Projectile** pierce 6
>       - **FilterOutTag** tag Moabs
>       - **Lifetime** lasts 6s
>       - **TranceBloon** speed Multiplier 3 · moab Orbit Speed 1 · duration 6 · orbit Radius 30 · radius Bloon Size Multiplier 8 · cooldown 4s · max Dot Damage 50
>         - **Damage** can't damage Purple · ignore Immunity Destroy yes
>       - **RefreshPierce** every 0.3 · is Buffed By Rate yes
>       - **ClearHitBloons** every 0.3
>         - **FilterOutTag** tag Moabs
>       - **CollideExtraPierceReduction** bloon Tag Ceramic · extra Amount 1
>       - **RemoveBloonModifiers** cleanse Camo yes
>     - **WeaponRateMin** min 12
>     - **PauseOtherAttacks** duration 1.2 · duration Frames 72
>     - **FilterWithTag** moab Tag yes · tag Moabs · inclusive yes · has Moab Tag yes
>     - **FilterMutatedTarget** mutation Ids Trance
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 4 · Symphonic Resonance**
**$7,600** · E $6,460 · H $8,210 · I $9,120
Total $10,380 · XP to unlock 14,500
*Hypnotic tune can affect low tier MOAB-Class Bloons. Can be set to echo from a nearby point.*
%% col-break:68 %%
**Changes** (004)
- **Tower**: range 28 → range 32
- new **TranceTotemSpawner**: within Tower Range yes
- new **TranceTotemSpawner › Tower (TranceTotem)**: tower TranceTotem
- removed **LinkProjectileRadiusToTowerRange**
- removed **LinkProjectileRadiusToTowerRange › Projectile**
- removed **LinkProjectileRadiusToTowerRange › Projectile › FilterOutTag**
- removed **LinkProjectileRadiusToTowerRange › Projectile › Lifetime**
- removed **LinkProjectileRadiusToTowerRange › Projectile › TranceBloon**
- removed **LinkProjectileRadiusToTowerRange › Projectile › TranceBloon › Damage**
- removed **LinkProjectileRadiusToTowerRange › Projectile › RefreshPierce**
- removed **LinkProjectileRadiusToTowerRange › Projectile › ClearHitBloons**
- removed **LinkProjectileRadiusToTowerRange › Projectile › Filter › FilterOutTag**
- removed **LinkProjectileRadiusToTowerRange › Projectile › CollideExtraPierceReduction**
- removed **LinkProjectileRadiusToTowerRange › Projectile › RemoveBloonModifiers**
- removed **Attack (AttackTrance)**
- removed **Attack (AttackTrance) › Weapon**
- removed **Attack (AttackTrance) › Weapon › Projectile**
- removed **Attack (AttackTrance) › Weapon › Projectile › FilterOutTag**
- removed **Attack (AttackTrance) › Weapon › Projectile › Lifetime**
- removed **Attack (AttackTrance) › Weapon › Projectile › TranceBloon**
- removed **Attack (AttackTrance) › Weapon › Projectile › TranceBloon › Damage**
- removed **Attack (AttackTrance) › Weapon › Projectile › RefreshPierce**
- removed **Attack (AttackTrance) › Weapon › Projectile › ClearHitBloons**
- removed **Attack (AttackTrance) › Weapon › Projectile › Filter › FilterOutTag**
- removed **Attack (AttackTrance) › Weapon › Projectile › CollideExtraPierceReduction**
- removed **Attack (AttackTrance) › Weapon › Projectile › RemoveBloonModifiers**
- removed **Attack (AttackTrance) › Weapon › WeaponRateMin**
- removed **Attack (AttackTrance) › Weapon › PauseOtherAttacks**
- removed **Attack (AttackTrance) › Filter › FilterWithTag**
- removed **Attack (AttackTrance) › Filter › FilterMutatedTarget**

> [!abstract]- Full stats at 004
> - **Tower** range 32
> - **PlacementAreaTypeRangeBuff** range Multiplier 1.35
> - **TranceTotemSpawner** within Tower Range yes
>   - **Tower (TranceTotem)** tower TranceTotem
> - **Attack** camo ✓
>   - **Weapon** cooldown 1.2s
>     - **Projectile** pierce 2
>       - **Travel** speed 200 · lasts 1s
>       - **On pierce used up** pierce Interval 1 · count ∞ · minimum Time Difference In Frames 2 · use Bloon Position yes
>         - **Projectile (TridentAOE)** max pierce 9 · pierce 9 · can Collision Be Blocked By Map Los yes
>           - **Damage** damage 2 · can't damage Lead
>           - **Lifetime** use Round Time yes · lasts 0.05s
>       - **Seeking** distance 80 · track New Targets yes · max Seek Angle 360 · turn Rate 260
> - **SupportStackingRange** max Stack Size 10 · max Stacks 10 · range Multiplier 0.075
>   - **FilterInBaseTowerId** base Ids Mermonkey
>   - **FilterInTowerTiers** path1 Max Tier ∞ · path2 Max Tier ∞ · path3 Min Tier 2 · path3 Max Tier ∞
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 5 · The Final Harmonic**
**$25,000** · E $21,250 · H $27,000 · I $30,000
Total $35,380 · XP to unlock 52,000
*This Elder can echo its irresistible tune anywhere. While devastating to Bloons, the call inspires nearby Heroes with improved range and cooldowns, and Magic Monkeys extra pierce.*
%% col-break:68 %%
**Changes** (005)
- **Tower**: range 32 → range 38
- **Attack › Weapon › Projectile › On pierce used up › Projectile (TridentAOE)**: max pierce 9 → max pierce 18 · pierce 9 → pierce 18
- removed **TranceTotemSpawner**

> [!abstract]- Full stats at 005
> - **Tower** range 38
> - **PlacementAreaTypeRangeBuff** range Multiplier 1.35
>   - **Tower (TranceTotem)** tower TranceTotem
> - **Attack** camo ✓
>   - **Weapon** cooldown 1.2s
>     - **Projectile** pierce 2
>       - **Travel** speed 200 · lasts 1s
>       - **On pierce used up** pierce Interval 1 · count ∞ · minimum Time Difference In Frames 2 · use Bloon Position yes
>         - **Projectile (TridentAOE)** max pierce 18 · pierce 18 · can Collision Be Blocked By Map Los yes
>           - **Damage** damage 2 · can't damage Lead
>           - **Lifetime** use Round Time yes · lasts 0.05s
>       - **Seeking** distance 80 · track New Targets yes · max Seek Angle 360 · turn Rate 260
> - **SupportStackingRange** max Stack Size 10 · max Stacks 10 · range Multiplier 0.075
>   - **FilterInBaseTowerId** base Ids Mermonkey
>   - **FilterInTowerTiers** path1 Max Tier ∞ · path2 Max Tier ∞ · path3 Min Tier 2 · path3 Max Tier ∞
%% col-end %%
