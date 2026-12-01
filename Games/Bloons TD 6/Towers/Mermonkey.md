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

%% col-start %%
%% col-break:78 %%
> [!summary] At a glance
> *A magical trident throwing Monkey of the sea that calls upon the power of the depths for damage, support, or Bloon clean up. Amphibious, but thrives in water.*
> **Cost** **$300** · E $255 · H $325 · I $360 ([[Costs and XP|difficulty prices]])
> **Placed on** land, water · **Range** 28 · **Damage** 2 · **Pierce** 3 · **Cooldown** 1.2s · **Camo** ✗ · **Can't damage** Lead ([[Damage and Immunities|types]])
%% col-break:22 %%
![[BTD6 Mermonkey.png|180]]
%% col-end %%

## What it can pop

Own damage only, cheapest upgrade states that do it (crosspaths included). Help from other towers is listed in [[Damage and Immunities]]; it works on any tower in range unless the line says otherwise.

| | Default | Own upgrades | Help from others |
|---|---|---|---|
| **Lead** | ✗ | 0-3-0 Riptide Champion | [[Damage and Immunities#Help with Lead\|8 effects]] |
| **Black** | ✓ | — | [[Damage and Immunities#Help with Black\|5 effects]] |
| **White** | ✓ | — | [[Damage and Immunities#Help with White\|5 effects]] |
| **Purple** | ✓ | — | [[Damage and Immunities#Help with Purple\|5 effects]] |
| **Camo** | ✗ | 0-0-1 Echosense Precision | [[Damage and Immunities#Help with Camo\|16 effects]] |

**Helps other towers**
- Camo: removes camo from bloons it hits (permanently) (0-0-3 Alluring Melody)

## Stats by tier

Main attack only; open a tier card below for everything. Cost is Medium, total includes the tower. Terms: [[Reading Stat Blocks]].

| Tier | Upgrade | Cost | Total | Damage | Pierce | Cooldown (s) | Range | Camo | Can't damage |
|---|---|---|---|---|---|---|---|---|---|
| 0-0-0 | base | $300 | $300 | 2 | 3 | 1.2 | 28 | ✗ | Lead |
| **1-0-0** | Trident Efficiency | $150 | $450 | 2 | 3 | 0.96 | 28 | ✗ | Lead |
| **2-0-0** | Trident Swiftness | $250 | $700 | 2 | 3 | 0.66 | 28 | ✗ | Lead |
| **3-0-0** | Abyss Dweller | $1,800 | $2,500 | 4 | 3 | 0.66 | 28 | ✗ | Lead |
| **4-0-0** | Abyssal Warrior | $4,200 | $6,700 | 8 | 3 | 0.66 | 28 | ✗ | Lead |
| **5-0-0** | Lord of the Abyss | $23,000 | $29,700 | 10 | 3 | 0.33 | 32 | ✗ | Lead |
| **0-1-0** | Sharper Prongs | $200 | $500 | 2 | 6 | 1.2 | 28 | ✗ | Lead |
| **0-2-0** | Tidal Chill | $225 | $725 | 2 | 6 | 1.2 | 28 | ✗ | Lead |
| **0-3-0** | Riptide Champion | $2,000 | $2,725 | 4 | 25 | 1.5 | 32 | ✗ | White, Purple |
| **0-4-0** | Arctic Knight | $8,000 | $10,725 | 8 | 25 | 1.5 | 32 | ✗ | White, Purple |
| **0-5-0** | Popseidon | $52,000 | $62,725 | 15 | 25 | 0.75 | 40 | ✗ | White, Purple |
| **0-0-1** | Echosense Precision | $200 | $500 | 2 | 3 | 1.2 | 28 | ✓ | Lead |
| **0-0-2** | Echosense Network | $280 | $780 | 2 | 3 | 1.2 | 28 | ✓ | Lead |
| **0-0-3** | Alluring Melody | $2,000 | $2,780 | 2 | 9 | 1.2 | 28 | ✓ | Lead |
| **0-0-4** | Symphonic Resonance | $7,600 | $10,380 | 2 | 9 | 1.2 | 32 | ✓ | Lead |
| **0-0-5** | The Final Harmonic | $25,000 | $35,380 | 2 | 18 | 1.2 | 38 | ✓ | Lead |

## Upgrades

%% col-start %%
%% col-break:33,b:blue-soft,sb:1,bc:blue %%
**Path 1**

> [!info]- 1 · Trident Efficiency · $150
> ![[BTD6 Mermonkey 1-0-0.png|100]]
> *Acclimation to local water density allows Mermonkey to attack faster with all attacks.*
> E $130 · H $160 · I $180 · XP 160 · total $450
>
> **Changes**
> - cooldown -20% (1.2→0.96s)
>
> > [!abstract]- Full stats 1-0-0
> > - **Tower** range 28
> > - **PlacementAreaTypeRangeBuff** range Multiplier 1.35
> > - **Attack** camo ✗
> >   - **Weapon** cooldown 0.96s
> >     - **Projectile** pierce 2
> >       - **Travel** speed 200 · lasts 1s
> >       - **On pierce used up** pierce Interval 1 · count ∞ · minimum Time Difference In Frames 2
> >         - **Projectile (TridentAOE)** max pierce 3 · pierce 3 · can Collision Be Blocked By Map Los yes
> >           - **Damage** damage 2 · can't damage Lead
> >           - **Lifetime** use Round Time yes · lasts 0.05s

> [!info]- 2 · Trident Swiftness · $250
> ![[BTD6 Mermonkey 2-0-0.png|100]]
> *Tridents are thrown faster and travel further.*
> E $215 · H $270 · I $300 · XP 580 · total $700
>
> **Changes**
> - cooldown -31% (0.96→0.66s)
> - speed +100 (200→300)
> - lifespan −0.3333 (1→0.6667)
>
> > [!abstract]- Full stats 2-0-0
> > - **Tower** range 28
> > - **PlacementAreaTypeRangeBuff** range Multiplier 1.35
> > - **Attack** camo ✗
> >   - **Weapon** cooldown 0.66s
> >     - **Projectile** pierce 2
> >       - **Travel** speed 300 · lasts 0.6667s
> >       - **On pierce used up** pierce Interval 1 · count ∞ · minimum Time Difference In Frames 2
> >         - **Projectile (TridentAOE)** max pierce 3 · pierce 3 · can Collision Be Blocked By Map Los yes
> >           - **Damage** damage 2 · can't damage Lead
> >           - **Lifetime** use Round Time yes · lasts 0.05s

> [!info]- 3 · Abyss Dweller · $1,800
> ![[BTD6 Mermonkey 3-0-0.png|100]]
> *The Abyssal Creature awakens, angrily lashing out at Bloons with powerful tentacles and granting nearby Monkeys a small pierce increase.*
> E $1,530 · H $1,945 · I $2,160 · XP 2,800 · total $2,500
>
> **Changes**
> - damage +2 (2→4)
> - new Attack (AttackTentacle1): camo ✗
> - new Weapon: cooldown 3s · start In Cooldown yes · custom Start Cooldown 0.5
> - new Projectile: pierce ∞
> - new Lifetime: lasts 1.5s
> - new Instant: ignore Target Z yes · dont Follow Target yes
> - new CreateProjectileOnInterval: is Buffed By Rate yes · use Raw Weapon Rate yes · only Emit Once yes
> - new Projectile (Explosion): pierce 15 · can Collision Be Blocked By Map Los yes
> - new Damage: damage 8 · can't damage Lead
> - new Lifetime: rounds 1 · lasts 0.1s
> - new FilterTargetAngle: field Of View 45 · base Tower Rotation Offset 22.5 · ignore Tower Rotation yes
> - new Attack (AttackTentacle2): camo ✗
> - new Projectile: pierce 2
> - new Lifetime: lasts 1s
> - new FilterTargetAngle: field Of View 45 · base Tower Rotation Offset 67.5 · ignore Tower Rotation yes
> - new Attack (AttackTentacle3): camo ✗
> - new FilterTargetAngle: field Of View 45 · base Tower Rotation Offset 112.5 · ignore Tower Rotation yes
> - new Attack (AttackTentacle4): camo ✗
> - new FilterTargetAngle: field Of View 45 · base Tower Rotation Offset 157.5 · ignore Tower Rotation yes
> - new Attack (AttackTentacle5): camo ✗
> - new FilterTargetAngle: field Of View 45 · base Tower Rotation Offset 202.5 · ignore Tower Rotation yes
> - new Attack (AttackTentacle6): camo ✗
> - new FilterTargetAngle: field Of View 45 · base Tower Rotation Offset 247.5 · ignore Tower Rotation yes
> - new Attack (AttackTentacle7): camo ✗
> - new FilterTargetAngle: field Of View 45 · base Tower Rotation Offset 292.5 · ignore Tower Rotation yes
> - new Attack (AttackTentacle8): camo ✗
> - new FilterTargetAngle: field Of View 45 · base Tower Rotation Offset 337.5 · ignore Tower Rotation yes
> - new PiercePercentageSupport: percent Increase 1.1
>
> > [!abstract]- Full stats 3-0-0
> > - **Tower** range 28
> > - **PlacementAreaTypeRangeBuff** range Multiplier 1.35
> > - **Attack** camo ✗
> >   - **Weapon** cooldown 0.66s
> >     - **Projectile** pierce 2
> >       - **Travel** speed 300 · lasts 0.6667s
> >       - **On pierce used up** pierce Interval 1 · count ∞ · minimum Time Difference In Frames 2
> >         - **Projectile (TridentAOE)** max pierce 3 · pierce 3 · can Collision Be Blocked By Map Los yes
> >           - **Damage** damage 4 · can't damage Lead
> >           - **Lifetime** use Round Time yes · lasts 0.05s
> > - **Attack (AttackTentacle1)** camo ✗
> >   - **Weapon** cooldown 3s · start In Cooldown yes · custom Start Cooldown 0.5
> >     - **Projectile** pierce ∞
> >       - **Lifetime** lasts 1.5s
> >       - **Instant** ignore Target Z yes · dont Follow Target yes
> >       - **CreateProjectileOnInterval** is Buffed By Rate yes · use Raw Weapon Rate yes · only Emit Once yes
> >         - **Projectile (Explosion)** pierce 15 · can Collision Be Blocked By Map Los yes
> >           - **Damage** damage 8 · can't damage Lead
> >           - **Lifetime** rounds 1 · lasts 0.1s
> >     - **FilterTargetAngle** field Of View 45 · base Tower Rotation Offset 22.5 · ignore Tower Rotation yes
> > - **Attack (AttackTentacle2)** camo ✗
> >   - **Weapon** cooldown 3s · start In Cooldown yes · custom Start Cooldown 0.5
> >     - **Projectile** pierce 2
> >       - **Lifetime** lasts 1s
> >       - **Instant** ignore Target Z yes · dont Follow Target yes
> >       - **CreateProjectileOnInterval** is Buffed By Rate yes · use Raw Weapon Rate yes · only Emit Once yes
> >         - **Projectile (Explosion)** pierce 15 · can Collision Be Blocked By Map Los yes
> >           - **Damage** damage 8 · can't damage Lead
> >           - **Lifetime** rounds 1 · lasts 0.1s
> >     - **FilterTargetAngle** field Of View 45 · base Tower Rotation Offset 67.5 · ignore Tower Rotation yes
> > - **Attack (AttackTentacle3)** camo ✗
> >   - **Weapon** cooldown 3s · start In Cooldown yes · custom Start Cooldown 0.5
> >     - **Projectile** pierce 2
> >       - **Lifetime** lasts 1s
> >       - **Instant** ignore Target Z yes · dont Follow Target yes
> >       - **CreateProjectileOnInterval** is Buffed By Rate yes · use Raw Weapon Rate yes · only Emit Once yes
> >         - **Projectile (Explosion)** pierce 15 · can Collision Be Blocked By Map Los yes
> >           - **Damage** damage 8 · can't damage Lead
> >           - **Lifetime** rounds 1 · lasts 0.1s
> >     - **FilterTargetAngle** field Of View 45 · base Tower Rotation Offset 112.5 · ignore Tower Rotation yes
> > - **Attack (AttackTentacle4)** camo ✗
> >   - **Weapon** cooldown 3s · start In Cooldown yes · custom Start Cooldown 0.5
> >     - **Projectile** pierce 2
> >       - **Lifetime** lasts 1s
> >       - **Instant** ignore Target Z yes · dont Follow Target yes
> >       - **CreateProjectileOnInterval** is Buffed By Rate yes · use Raw Weapon Rate yes · only Emit Once yes
> >         - **Projectile (Explosion)** pierce 15 · can Collision Be Blocked By Map Los yes
> >           - **Damage** damage 8 · can't damage Lead
> >           - **Lifetime** rounds 1 · lasts 0.1s
> >     - **FilterTargetAngle** field Of View 45 · base Tower Rotation Offset 157.5 · ignore Tower Rotation yes
> > - **Attack (AttackTentacle5)** camo ✗
> >   - **Weapon** cooldown 3s · start In Cooldown yes · custom Start Cooldown 0.5
> >     - **Projectile** pierce 2
> >       - **Lifetime** lasts 1s
> >       - **Instant** ignore Target Z yes · dont Follow Target yes
> >       - **CreateProjectileOnInterval** is Buffed By Rate yes · use Raw Weapon Rate yes · only Emit Once yes
> >         - **Projectile (Explosion)** pierce 15 · can Collision Be Blocked By Map Los yes
> >           - **Damage** damage 8 · can't damage Lead
> >           - **Lifetime** rounds 1 · lasts 0.1s
> >     - **FilterTargetAngle** field Of View 45 · base Tower Rotation Offset 202.5 · ignore Tower Rotation yes
> > - **Attack (AttackTentacle6)** camo ✗
> >   - **Weapon** cooldown 3s · start In Cooldown yes · custom Start Cooldown 0.5
> >     - **Projectile** pierce 2
> >       - **Lifetime** lasts 1s
> >       - **Instant** ignore Target Z yes · dont Follow Target yes
> >       - **CreateProjectileOnInterval** is Buffed By Rate yes · use Raw Weapon Rate yes · only Emit Once yes
> >         - **Projectile (Explosion)** pierce 15 · can Collision Be Blocked By Map Los yes
> >           - **Damage** damage 8 · can't damage Lead
> >           - **Lifetime** rounds 1 · lasts 0.1s
> >     - **FilterTargetAngle** field Of View 45 · base Tower Rotation Offset 247.5 · ignore Tower Rotation yes
> > - **Attack (AttackTentacle7)** camo ✗
> >   - **Weapon** cooldown 3s · start In Cooldown yes · custom Start Cooldown 0.5
> >     - **Projectile** pierce 2
> >       - **Lifetime** lasts 1s
> >       - **Instant** ignore Target Z yes · dont Follow Target yes
> >       - **CreateProjectileOnInterval** is Buffed By Rate yes · use Raw Weapon Rate yes · only Emit Once yes
> >         - **Projectile (Explosion)** pierce 15 · can Collision Be Blocked By Map Los yes
> >           - **Damage** damage 8 · can't damage Lead
> >           - **Lifetime** rounds 1 · lasts 0.1s
> >     - **FilterTargetAngle** field Of View 45 · base Tower Rotation Offset 292.5 · ignore Tower Rotation yes
> > - **Attack (AttackTentacle8)** camo ✗
> >   - **Weapon** cooldown 3s · start In Cooldown yes · custom Start Cooldown 0.5
> >     - **Projectile** pierce 2
> >       - **Lifetime** lasts 1s
> >       - **Instant** ignore Target Z yes · dont Follow Target yes
> >       - **CreateProjectileOnInterval** is Buffed By Rate yes · use Raw Weapon Rate yes · only Emit Once yes
> >         - **Projectile (Explosion)** pierce 15 · can Collision Be Blocked By Map Los yes
> >           - **Damage** damage 8 · can't damage Lead
> >           - **Lifetime** rounds 1 · lasts 0.1s
> >     - **FilterTargetAngle** field Of View 45 · base Tower Rotation Offset 337.5 · ignore Tower Rotation yes
> > - **PiercePercentageSupport** percent Increase 1.1

> [!info]- 4 · Abyssal Warrior · $4,200
> ![[BTD6 Mermonkey 4-0-0.png|100]]
> *Coats tridents in a thick ink that slows Bloons. Abyssal Creature grows in power, destroying most Bloons with ease and enhancing nearby Monkeys with more pierce.*
> E $3,570 · H $4,535 · I $5,040 · XP 11,000 · total $6,700
>
> **Changes**
> - new FilterOutTag: tag Lead · disable When Support Mutator IDs MibMutator
> - damage +4 (4→8)
> - new Slow: layers 999 · lasts 10s · multiplier 0.6
> - new SlowModifierForTag (MoabSlow): tag Moabs · slow Id SlowInk · slow Multiplier 1.2
> - new SlowModifierForTag (DdtSlow): tag Ddt · slow Id SlowInk · slow Multiplier 1 · reset To Unmodified yes · prevent Mutation yes
> - new SlowModifierForTag (ZomgSlow): tag Zomg · slow Id SlowInk · slow Multiplier 1 · reset To Unmodified yes · prevent Mutation yes
> - cooldown -17% (3→2.5s)
> - Projectile (Explosion): pierce +10 (15→25)
> - damage +4 (8→12)
> - Bonus damage (Ceramic): +6 damage vs Ceramic
> - PiercePercentageSupport: percent Increase +0.1 (1.1→1.2)
>
> > [!abstract]- Full stats 4-0-0
> > - **Tower** range 28
> > - **PlacementAreaTypeRangeBuff** range Multiplier 1.35
> > - **Attack** camo ✗
> >   - **Weapon** cooldown 0.66s
> >     - **Projectile** pierce 2
> >       - **Travel** speed 300 · lasts 0.6667s
> >       - **On pierce used up** pierce Interval 1 · count ∞ · minimum Time Difference In Frames 2
> >         - **Projectile (TridentAOE)** max pierce 3 · pierce 3 · can Collision Be Blocked By Map Los yes
> >           - **FilterOutTag** tag Lead · disable When Support Mutator IDs MibMutator
> >           - **Damage** damage 8 · can't damage Lead
> >           - **Lifetime** use Round Time yes · lasts 0.05s
> >             - **FilterOutTag** tag Lead · disable When Support Mutator IDs MibMutator
> >           - **Slow** layers 999 · lasts 10s · multiplier 0.6
> >           - **SlowModifierForTag (MoabSlow)** tag Moabs · slow Id SlowInk · slow Multiplier 1.2
> >           - **SlowModifierForTag (DdtSlow)** tag Ddt · slow Id SlowInk · slow Multiplier 1 · reset To Unmodified yes · prevent Mutation yes
> >           - **SlowModifierForTag (ZomgSlow)** tag Zomg · slow Id SlowInk · slow Multiplier 1 · reset To Unmodified yes · prevent Mutation yes
> > - **Attack (AttackTentacle1)** camo ✗
> >   - **Weapon** cooldown 2.5s · start In Cooldown yes · custom Start Cooldown 0.5
> >     - **Projectile** pierce ∞
> >       - **Lifetime** lasts 1.5s
> >       - **Instant** ignore Target Z yes · dont Follow Target yes
> >       - **CreateProjectileOnInterval** is Buffed By Rate yes · use Raw Weapon Rate yes · only Emit Once yes
> >         - **Projectile (Explosion)** pierce 25 · can Collision Be Blocked By Map Los yes
> >           - **Damage** damage 12 · can't damage Lead
> >           - **Lifetime** rounds 1 · lasts 0.1s
> >           - **Bonus damage (Ceramic)** +6 damage vs Ceramic
> >     - **FilterTargetAngle** field Of View 45 · base Tower Rotation Offset 22.5 · ignore Tower Rotation yes
> > - **Attack (AttackTentacle2)** camo ✗
> >   - **Weapon** cooldown 2.5s · start In Cooldown yes · custom Start Cooldown 0.5
> >     - **Projectile** pierce 2
> >       - **Lifetime** lasts 1s
> >       - **Instant** ignore Target Z yes · dont Follow Target yes
> >       - **CreateProjectileOnInterval** is Buffed By Rate yes · use Raw Weapon Rate yes · only Emit Once yes
> >         - **Projectile (Explosion)** pierce 25 · can Collision Be Blocked By Map Los yes
> >           - **Damage** damage 12 · can't damage Lead
> >           - **Lifetime** rounds 1 · lasts 0.1s
> >           - **Bonus damage (Ceramic)** +6 damage vs Ceramic
> >     - **FilterTargetAngle** field Of View 45 · base Tower Rotation Offset 67.5 · ignore Tower Rotation yes
> > - **Attack (AttackTentacle3)** camo ✗
> >   - **Weapon** cooldown 2.5s · start In Cooldown yes · custom Start Cooldown 0.5
> >     - **Projectile** pierce 2
> >       - **Lifetime** lasts 1s
> >       - **Instant** ignore Target Z yes · dont Follow Target yes
> >       - **CreateProjectileOnInterval** is Buffed By Rate yes · use Raw Weapon Rate yes · only Emit Once yes
> >         - **Projectile (Explosion)** pierce 25 · can Collision Be Blocked By Map Los yes
> >           - **Damage** damage 12 · can't damage Lead
> >           - **Lifetime** rounds 1 · lasts 0.1s
> >           - **Bonus damage (Ceramic)** +6 damage vs Ceramic
> >     - **FilterTargetAngle** field Of View 45 · base Tower Rotation Offset 112.5 · ignore Tower Rotation yes
> > - **Attack (AttackTentacle4)** camo ✗
> >   - **Weapon** cooldown 2.5s · start In Cooldown yes · custom Start Cooldown 0.5
> >     - **Projectile** pierce 2
> >       - **Lifetime** lasts 1s
> >       - **Instant** ignore Target Z yes · dont Follow Target yes
> >       - **CreateProjectileOnInterval** is Buffed By Rate yes · use Raw Weapon Rate yes · only Emit Once yes
> >         - **Projectile (Explosion)** pierce 25 · can Collision Be Blocked By Map Los yes
> >           - **Damage** damage 12 · can't damage Lead
> >           - **Lifetime** rounds 1 · lasts 0.1s
> >           - **Bonus damage (Ceramic)** +6 damage vs Ceramic
> >     - **FilterTargetAngle** field Of View 45 · base Tower Rotation Offset 157.5 · ignore Tower Rotation yes
> > - **Attack (AttackTentacle5)** camo ✗
> >   - **Weapon** cooldown 2.5s · start In Cooldown yes · custom Start Cooldown 0.5
> >     - **Projectile** pierce 2
> >       - **Lifetime** lasts 1s
> >       - **Instant** ignore Target Z yes · dont Follow Target yes
> >       - **CreateProjectileOnInterval** is Buffed By Rate yes · use Raw Weapon Rate yes · only Emit Once yes
> >         - **Projectile (Explosion)** pierce 25 · can Collision Be Blocked By Map Los yes
> >           - **Damage** damage 12 · can't damage Lead
> >           - **Lifetime** rounds 1 · lasts 0.1s
> >           - **Bonus damage (Ceramic)** +6 damage vs Ceramic
> >     - **FilterTargetAngle** field Of View 45 · base Tower Rotation Offset 202.5 · ignore Tower Rotation yes
> > - **Attack (AttackTentacle6)** camo ✗
> >   - **Weapon** cooldown 2.5s · start In Cooldown yes · custom Start Cooldown 0.5
> >     - **Projectile** pierce 2
> >       - **Lifetime** lasts 1s
> >       - **Instant** ignore Target Z yes · dont Follow Target yes
> >       - **CreateProjectileOnInterval** is Buffed By Rate yes · use Raw Weapon Rate yes · only Emit Once yes
> >         - **Projectile (Explosion)** pierce 25 · can Collision Be Blocked By Map Los yes
> >           - **Damage** damage 12 · can't damage Lead
> >           - **Lifetime** rounds 1 · lasts 0.1s
> >           - **Bonus damage (Ceramic)** +6 damage vs Ceramic
> >     - **FilterTargetAngle** field Of View 45 · base Tower Rotation Offset 247.5 · ignore Tower Rotation yes
> > - **Attack (AttackTentacle7)** camo ✗
> >   - **Weapon** cooldown 2.5s · start In Cooldown yes · custom Start Cooldown 0.5
> >     - **Projectile** pierce 2
> >       - **Lifetime** lasts 1s
> >       - **Instant** ignore Target Z yes · dont Follow Target yes
> >       - **CreateProjectileOnInterval** is Buffed By Rate yes · use Raw Weapon Rate yes · only Emit Once yes
> >         - **Projectile (Explosion)** pierce 25 · can Collision Be Blocked By Map Los yes
> >           - **Damage** damage 12 · can't damage Lead
> >           - **Lifetime** rounds 1 · lasts 0.1s
> >           - **Bonus damage (Ceramic)** +6 damage vs Ceramic
> >     - **FilterTargetAngle** field Of View 45 · base Tower Rotation Offset 292.5 · ignore Tower Rotation yes
> > - **Attack (AttackTentacle8)** camo ✗
> >   - **Weapon** cooldown 2.5s · start In Cooldown yes · custom Start Cooldown 0.5
> >     - **Projectile** pierce 2
> >       - **Lifetime** lasts 1s
> >       - **Instant** ignore Target Z yes · dont Follow Target yes
> >       - **CreateProjectileOnInterval** is Buffed By Rate yes · use Raw Weapon Rate yes · only Emit Once yes
> >         - **Projectile (Explosion)** pierce 25 · can Collision Be Blocked By Map Los yes
> >           - **Damage** damage 12 · can't damage Lead
> >           - **Lifetime** rounds 1 · lasts 0.1s
> >           - **Bonus damage (Ceramic)** +6 damage vs Ceramic
> >     - **FilterTargetAngle** field Of View 45 · base Tower Rotation Offset 337.5 · ignore Tower Rotation yes
> > - **PiercePercentageSupport** percent Increase 1.2

> [!info]- 5 · Lord of the Abyss · $23,000
> ![[BTD6 Mermonkey 5-0-0.png|100]]
> *The fully unleashed wrath of the Abyssal Creature brings the power of the depths to the surface, annihilating most Bloons, and greatly enhancing the pierce of nearby Monkeys.*
> E $19,550 · H $24,840 · I $27,600 · XP 68,000 · total $29,700
>
> **Changes**
> - range +4 (28→32)
> - new CreateNearbyWater: area Height Offset 1
> - cooldown -50% (0.66→0.33s)
> - pierce +7 (2→9)
> - damage +2 (8→10)
> - cooldown -40% (2.5→1.5s)
> - Projectile (Explosion): pierce +25 (25→50)
> - damage +38 (12→50)
> - PiercePercentageSupport: percent Increase +0.2 (1.2→1.4)
>
> > [!abstract]- Full stats 5-0-0
> > - **Tower** range 32
> > - **CreateNearbyWater** area Height Offset 1
> > - **PlacementAreaTypeRangeBuff** range Multiplier 1.35
> > - **Attack** camo ✗
> >   - **Weapon** cooldown 0.33s
> >     - **Projectile** pierce 9
> >       - **Travel** speed 300 · lasts 0.6667s
> >       - **On pierce used up** pierce Interval 1 · count ∞ · minimum Time Difference In Frames 2
> >         - **Projectile (TridentAOE)** max pierce 3 · pierce 3 · can Collision Be Blocked By Map Los yes
> >           - **FilterOutTag** tag Lead · disable When Support Mutator IDs MibMutator
> >           - **Damage** damage 10 · can't damage Lead
> >           - **Lifetime** use Round Time yes · lasts 0.05s
> >             - **FilterOutTag** tag Lead · disable When Support Mutator IDs MibMutator
> >           - **Slow** layers 999 · lasts 10s · multiplier 0.6
> >           - **SlowModifierForTag (MoabSlow)** tag Moabs · slow Id SlowInk · slow Multiplier 1.2
> >           - **SlowModifierForTag (DdtSlow)** tag Ddt · slow Id SlowInk · slow Multiplier 1 · reset To Unmodified yes · prevent Mutation yes
> >           - **SlowModifierForTag (ZomgSlow)** tag Zomg · slow Id SlowInk · slow Multiplier 1 · reset To Unmodified yes · prevent Mutation yes
> > - **Attack (AttackTentacle1)** camo ✗
> >   - **Weapon** cooldown 1.5s · start In Cooldown yes · custom Start Cooldown 0.5
> >     - **Projectile** pierce ∞
> >       - **Lifetime** lasts 1.5s
> >       - **Instant** ignore Target Z yes · dont Follow Target yes
> >       - **CreateProjectileOnInterval** is Buffed By Rate yes · use Raw Weapon Rate yes · only Emit Once yes
> >         - **Projectile (Explosion)** pierce 50 · can Collision Be Blocked By Map Los yes
> >           - **Damage** damage 50 · can't damage Lead
> >           - **Lifetime** rounds 1 · lasts 0.1s
> >           - **Bonus damage (Ceramic)** +6 damage vs Ceramic
> >     - **FilterTargetAngle** field Of View 45 · base Tower Rotation Offset 22.5 · ignore Tower Rotation yes
> > - **Attack (AttackTentacle2)** camo ✗
> >   - **Weapon** cooldown 1.5s · start In Cooldown yes · custom Start Cooldown 0.5
> >     - **Projectile** pierce 9
> >       - **Lifetime** lasts 1s
> >       - **Instant** ignore Target Z yes · dont Follow Target yes
> >       - **CreateProjectileOnInterval** is Buffed By Rate yes · use Raw Weapon Rate yes · only Emit Once yes
> >         - **Projectile (Explosion)** pierce 50 · can Collision Be Blocked By Map Los yes
> >           - **Damage** damage 50 · can't damage Lead
> >           - **Lifetime** rounds 1 · lasts 0.1s
> >           - **Bonus damage (Ceramic)** +6 damage vs Ceramic
> >     - **FilterTargetAngle** field Of View 45 · base Tower Rotation Offset 67.5 · ignore Tower Rotation yes
> > - **Attack (AttackTentacle3)** camo ✗
> >   - **Weapon** cooldown 1.5s · start In Cooldown yes · custom Start Cooldown 0.5
> >     - **Projectile** pierce 9
> >       - **Lifetime** lasts 1s
> >       - **Instant** ignore Target Z yes · dont Follow Target yes
> >       - **CreateProjectileOnInterval** is Buffed By Rate yes · use Raw Weapon Rate yes · only Emit Once yes
> >         - **Projectile (Explosion)** pierce 50 · can Collision Be Blocked By Map Los yes
> >           - **Damage** damage 50 · can't damage Lead
> >           - **Lifetime** rounds 1 · lasts 0.1s
> >           - **Bonus damage (Ceramic)** +6 damage vs Ceramic
> >     - **FilterTargetAngle** field Of View 45 · base Tower Rotation Offset 112.5 · ignore Tower Rotation yes
> > - **Attack (AttackTentacle4)** camo ✗
> >   - **Weapon** cooldown 1.5s · start In Cooldown yes · custom Start Cooldown 0.5
> >     - **Projectile** pierce 9
> >       - **Lifetime** lasts 1s
> >       - **Instant** ignore Target Z yes · dont Follow Target yes
> >       - **CreateProjectileOnInterval** is Buffed By Rate yes · use Raw Weapon Rate yes · only Emit Once yes
> >         - **Projectile (Explosion)** pierce 50 · can Collision Be Blocked By Map Los yes
> >           - **Damage** damage 50 · can't damage Lead
> >           - **Lifetime** rounds 1 · lasts 0.1s
> >           - **Bonus damage (Ceramic)** +6 damage vs Ceramic
> >     - **FilterTargetAngle** field Of View 45 · base Tower Rotation Offset 157.5 · ignore Tower Rotation yes
> > - **Attack (AttackTentacle5)** camo ✗
> >   - **Weapon** cooldown 1.5s · start In Cooldown yes · custom Start Cooldown 0.5
> >     - **Projectile** pierce 9
> >       - **Lifetime** lasts 1s
> >       - **Instant** ignore Target Z yes · dont Follow Target yes
> >       - **CreateProjectileOnInterval** is Buffed By Rate yes · use Raw Weapon Rate yes · only Emit Once yes
> >         - **Projectile (Explosion)** pierce 50 · can Collision Be Blocked By Map Los yes
> >           - **Damage** damage 50 · can't damage Lead
> >           - **Lifetime** rounds 1 · lasts 0.1s
> >           - **Bonus damage (Ceramic)** +6 damage vs Ceramic
> >     - **FilterTargetAngle** field Of View 45 · base Tower Rotation Offset 202.5 · ignore Tower Rotation yes
> > - **Attack (AttackTentacle6)** camo ✗
> >   - **Weapon** cooldown 1.5s · start In Cooldown yes · custom Start Cooldown 0.5
> >     - **Projectile** pierce 9
> >       - **Lifetime** lasts 1s
> >       - **Instant** ignore Target Z yes · dont Follow Target yes
> >       - **CreateProjectileOnInterval** is Buffed By Rate yes · use Raw Weapon Rate yes · only Emit Once yes
> >         - **Projectile (Explosion)** pierce 50 · can Collision Be Blocked By Map Los yes
> >           - **Damage** damage 50 · can't damage Lead
> >           - **Lifetime** rounds 1 · lasts 0.1s
> >           - **Bonus damage (Ceramic)** +6 damage vs Ceramic
> >     - **FilterTargetAngle** field Of View 45 · base Tower Rotation Offset 247.5 · ignore Tower Rotation yes
> > - **Attack (AttackTentacle7)** camo ✗
> >   - **Weapon** cooldown 1.5s · start In Cooldown yes · custom Start Cooldown 0.5
> >     - **Projectile** pierce 9
> >       - **Lifetime** lasts 1s
> >       - **Instant** ignore Target Z yes · dont Follow Target yes
> >       - **CreateProjectileOnInterval** is Buffed By Rate yes · use Raw Weapon Rate yes · only Emit Once yes
> >         - **Projectile (Explosion)** pierce 50 · can Collision Be Blocked By Map Los yes
> >           - **Damage** damage 50 · can't damage Lead
> >           - **Lifetime** rounds 1 · lasts 0.1s
> >           - **Bonus damage (Ceramic)** +6 damage vs Ceramic
> >     - **FilterTargetAngle** field Of View 45 · base Tower Rotation Offset 292.5 · ignore Tower Rotation yes
> > - **Attack (AttackTentacle8)** camo ✗
> >   - **Weapon** cooldown 1.5s · start In Cooldown yes · custom Start Cooldown 0.5
> >     - **Projectile** pierce 9
> >       - **Lifetime** lasts 1s
> >       - **Instant** ignore Target Z yes · dont Follow Target yes
> >       - **CreateProjectileOnInterval** is Buffed By Rate yes · use Raw Weapon Rate yes · only Emit Once yes
> >         - **Projectile (Explosion)** pierce 50 · can Collision Be Blocked By Map Los yes
> >           - **Damage** damage 50 · can't damage Lead
> >           - **Lifetime** rounds 1 · lasts 0.1s
> >           - **Bonus damage (Ceramic)** +6 damage vs Ceramic
> >     - **FilterTargetAngle** field Of View 45 · base Tower Rotation Offset 337.5 · ignore Tower Rotation yes
> > - **PiercePercentageSupport** percent Increase 1.4

%% col-break:33,b:blue-soft,sb:1,bc:blue %%
**Path 2**

> [!info]- 1 · Sharper Prongs · $200
> ![[BTD6 Mermonkey 0-1-0.png|100]]
> *Can pop more Bloons with each attack.*
> E $170 · H $215 · I $240 · XP 150 · total $500
>
> **Changes**
> - pierce +1 (2→3)
> - Projectile (TridentAOE): max pierce +3 (3→6)
> - Projectile (TridentAOE): pierce +3 (3→6)
>
> > [!abstract]- Full stats 0-1-0
> > - **Tower** range 28
> > - **PlacementAreaTypeRangeBuff** range Multiplier 1.35
> > - **Attack** camo ✗
> >   - **Weapon** cooldown 1.2s
> >     - **Projectile** pierce 3
> >       - **Travel** speed 200 · lasts 1s
> >       - **On pierce used up** pierce Interval 1 · count ∞ · minimum Time Difference In Frames 2
> >         - **Projectile (TridentAOE)** max pierce 6 · pierce 6 · can Collision Be Blocked By Map Los yes
> >           - **Damage** damage 2 · can't damage Lead
> >           - **Lifetime** use Round Time yes · lasts 0.05s

> [!info]- 2 · Tidal Chill · $225
> ![[BTD6 Mermonkey 0-2-0.png|100]]
> *Icy tridents are larger and can freeze Bloons.*
> E $190 · H $245 · I $270 · XP 700 · total $725
>
> **Changes**
> - new Freeze: layers 4 · apply After Damage yes · lasts 0.5s
> - new Damage: damage 2 · can't damage Lead
>
> > [!abstract]- Full stats 0-2-0
> > - **Tower** range 28
> > - **PlacementAreaTypeRangeBuff** range Multiplier 1.35
> > - **Attack** camo ✗
> >   - **Weapon** cooldown 1.2s
> >     - **Projectile** pierce 3
> >       - **Travel** speed 200 · lasts 1s
> >       - **On pierce used up** pierce Interval 1 · count ∞ · minimum Time Difference In Frames 2
> >         - **Projectile (TridentAOE)** max pierce 6 · pierce 6 · can Collision Be Blocked By Map Los yes
> >           - **Damage** damage 2 · can't damage Lead
> >           - **Lifetime** use Round Time yes · lasts 0.05s
> >           - **Freeze** layers 4 · apply After Damage yes · lasts 0.5s
> >             - **Damage** damage 2 · can't damage Lead

> [!info]- 3 · Riptide Champion · $2,000
> ![[BTD6 Mermonkey 0-3-0.png|100]]
> *Mermonkey draws energy from the sea. Tridents can pop Lead Bloons, grow in power as they travel, and crash with devastating force.*
> E $1,700 · H $2,160 · I $2,400 · XP 2,500 · total $2,725
>
> **Changes**
> - range +4 (28→32)
> - cooldown +25% (1.2→1.5s)
> - pierce +22 (3→25)
> - new FilterBloonIfDamageType: if Cant Hit Bloon Properties 4
> - new Damage: damage 4 · can't damage White, Purple
> - speed −70 (200→130)
> - lifespan +0.5385 (1→1.538)
> - new ScaleDamageWithTime: max damage 3 · scale Per Second 0.5 · base Damage 1
> - new ScaleProjectileOverTime: base Scale 1 · max Scale 20 · scale Per Second 10 · effect Offset 15
> - new Projectile (SplitProjectile): pierce 25
> - new Travel: speed 100 · lasts 2s
> - new ScaleDamageWithTime: max damage 20
> - new ScaleProjectileOverTime: base Scale 20 · max Scale 20 · scale Per Second -20 · effect Offset -5
> - new DamageModifierForBloonState: bloon State Ice · bloon States Ice · damage Multiplier 1 · damage Additive 2 · must Be Modified yes
> - new Freeze: layers ∞ · apply After Damage yes · lasts 1s
> - new FreezeModifierForTags: freeze Id Ice: MermonkeyFreeze · freeze Time Multiplier 0.5
> - new Emission: spread 180° · offset 180 · use Projectile Rotation yes · count 2
> - loses On pierce used up
> - loses Projectile (TridentAOE)
> - loses Damage
> - loses Lifetime
> - loses Freeze
>
> > [!abstract]- Full stats 0-3-0
> > - **Tower** range 32
> > - **PlacementAreaTypeRangeBuff** range Multiplier 1.35
> > - **Attack** camo ✗
> >   - **Weapon** cooldown 1.5s
> >     - **Projectile** pierce 25
> >       - **FilterBloonIfDamageType** if Cant Hit Bloon Properties 4
> >       - **Damage** damage 4 · can't damage White, Purple
> >       - **Travel** speed 130 · lasts 1.538s
> >         - **FilterBloonIfDamageType** if Cant Hit Bloon Properties 4
> >       - **ScaleDamageWithTime** max damage 3 · scale Per Second 0.5 · base Damage 1
> >       - **ScaleProjectileOverTime** base Scale 1 · max Scale 20 · scale Per Second 10 · effect Offset 15
> >         - **Projectile (SplitProjectile)** pierce 25
> >           - **FilterBloonIfDamageType** if Cant Hit Bloon Properties 4
> >           - **Damage** damage 4 · can't damage White, Purple
> >           - **Travel** speed 100 · lasts 2s
> >             - **FilterBloonIfDamageType** if Cant Hit Bloon Properties 4
> >           - **ScaleDamageWithTime** max damage 20
> >           - **ScaleProjectileOverTime** base Scale 20 · max Scale 20 · scale Per Second -20 · effect Offset -5
> >           - **DamageModifierForBloonState** bloon State Ice · bloon States Ice · damage Multiplier 1 · damage Additive 2 · must Be Modified yes
> >           - **Freeze** layers ∞ · apply After Damage yes · lasts 1s
> >             - **Damage** damage 4 · can't damage White, Purple
> >           - **FreezeModifierForTags** freeze Id Ice: MermonkeyFreeze · freeze Time Multiplier 0.5
> >         - **Emission** spread 180° · offset 180 · use Projectile Rotation yes · count 2
> >       - **Freeze** layers ∞ · apply After Damage yes · lasts 1s
> >         - **Damage** damage 4 · can't damage White, Purple
> >       - **DamageModifierForBloonState** bloon State Ice · bloon States Ice · damage Multiplier 1 · damage Additive 2 · must Be Modified yes
> >       - **FreezeModifierForTags** freeze Id Ice: MermonkeyFreeze · freeze Time Multiplier 0.5

> [!info]- 4 · Arctic Knight · $8,000
> ![[BTD6 Mermonkey 0-4-0.png|100]]
> *Tridents grow in power faster. Ice Jet ability: Launches a barrage of bouncing ice balls following target priority, or targeted point.*
> E $6,800 · H $8,640 · I $9,600 · XP 16,000 · total $10,725
>
> **Changes**
> - damage +4 (4→8)
> - ScaleDamageWithTime: scale Per Second +0.25 (0.5→0.75)
> - DamageModifierForBloonState: damage Additive +2 (2→4)
> - new Bonus damage (Moabs): +8 damage vs Moabs
> - new AddHeatToBloon: heat Amount -10
> - Freeze: layers 5
> - new Ability (MermonkyAbility): cooldown 45s
> - new MutateRemoveAllAttacksOnAbilityActivate: lasts 3s · exclude Ability Attacks yes
> - new Activates attack: lasts 3s
> - new Attack: camo ✗ · range ∞ · attack Through Walls yes
> - new Weapon: cooldown 0.1s
> - new Emission: spread 30° · count 1
> - new Projectile: pierce 240
> - new FilterBloonIfDamageType: if Cant Hit Bloon Properties 4
> - new Damage: damage 20 · can't damage White, Purple
> - new Travel: speed 260 · lasts 7.5s
> - new Freeze: layers 3 · lasts 3s
> - new Lifetime: rounds 1 · lasts 15s
> - new AddHeatToBloon: heat Amount -50
>
> > [!abstract]- Full stats 0-4-0
> > - **Tower** range 32
> > - **PlacementAreaTypeRangeBuff** range Multiplier 1.35
> > - **Attack** camo ✗
> >   - **Weapon** cooldown 1.5s
> >     - **Projectile** pierce 25
> >       - **FilterBloonIfDamageType** if Cant Hit Bloon Properties 4
> >       - **Damage** damage 8 · can't damage White, Purple
> >       - **Travel** speed 130 · lasts 1.538s
> >         - **FilterBloonIfDamageType** if Cant Hit Bloon Properties 4
> >       - **ScaleDamageWithTime** max damage 3 · scale Per Second 0.75 · base Damage 1
> >       - **ScaleProjectileOverTime** base Scale 1 · max Scale 20 · scale Per Second 10 · effect Offset 15
> >         - **Projectile (SplitProjectile)** pierce 25
> >           - **FilterBloonIfDamageType** if Cant Hit Bloon Properties 4
> >           - **Damage** damage 8 · can't damage White, Purple
> >           - **Travel** speed 100 · lasts 2s
> >             - **FilterBloonIfDamageType** if Cant Hit Bloon Properties 4
> >           - **ScaleDamageWithTime** max damage 20
> >           - **ScaleProjectileOverTime** base Scale 20 · max Scale 20 · scale Per Second -20 · effect Offset -5
> >           - **DamageModifierForBloonState** bloon State Ice · bloon States Ice · damage Multiplier 1 · damage Additive 4 · must Be Modified yes
> >           - **Bonus damage (Moabs)** +8 damage vs Moabs
> >           - **Freeze** layers ∞ · apply After Damage yes · lasts 1s
> >             - **Damage** damage 8 · can't damage White, Purple
> >           - **AddHeatToBloon** heat Amount -10
> >           - **FreezeModifierForTags** freeze Id Ice: MermonkeyFreeze · freeze Time Multiplier 0.5
> >         - **Emission** spread 180° · offset 180 · use Projectile Rotation yes · count 2
> >       - **Freeze** layers 5 · apply After Damage yes · lasts 1s
> >         - **Damage** damage 8 · can't damage White, Purple
> >       - **DamageModifierForBloonState** bloon State Ice · bloon States Ice · damage Multiplier 1 · damage Additive 4 · must Be Modified yes
> >       - **Bonus damage (Moabs)** +8 damage vs Moabs
> >       - **AddHeatToBloon** heat Amount -10
> >       - **FreezeModifierForTags** freeze Id Ice: MermonkeyFreeze · freeze Time Multiplier 0.5
> > - **Ability (MermonkyAbility)** cooldown 45s
> >   - **MutateRemoveAllAttacksOnAbilityActivate** lasts 3s · exclude Ability Attacks yes
> >   - **Activates attack** lasts 3s
> >     - **Attack** camo ✗ · range ∞ · attack Through Walls yes
> >       - **Weapon** cooldown 0.1s
> >         - **Emission** spread 30° · count 1
> >         - **Projectile** pierce 240
> >           - **FilterBloonIfDamageType** if Cant Hit Bloon Properties 4
> >           - **Damage** damage 20 · can't damage White, Purple
> >           - **Travel** speed 260 · lasts 7.5s
> >             - **FilterBloonIfDamageType** if Cant Hit Bloon Properties 4
> >           - **Freeze** layers 3 · lasts 3s
> >             - **Damage** damage 20 · can't damage White, Purple
> >           - **Lifetime** rounds 1 · lasts 15s
> >           - **AddHeatToBloon** heat Amount -50

> [!info]- 5 · Popseidon · $52,000
> ![[BTD6 Mermonkey 0-5-0.png|100]]
> *Popseidon's Ice Jet ability draws such power that a rogue wave floods the map with supercooled water, freezing all Bloons and reclaiming the weak for the sea.*
> E $44,200 · H $56,160 · I $62,400 · XP 70,000 · total $62,725
>
> **Changes**
> - range +8 (32→40)
> - cooldown -50% (1.5→0.75s)
> - damage +7 (8→15)
> - DamageModifierForBloonState: damage Additive +3.5 (4→7.5)
> - Bonus damage (Moabs): +15 damage vs Moabs (was +8)
> - new Weapon (Weapon2): cooldown 0.75s
> - new Emission: spread 45° · count 2
> - new Projectile: pierce 25
> - new FilterBloonIfDamageType: if Cant Hit Bloon Properties 4
> - new Damage: damage 15 · can't damage White, Purple
> - new Travel: speed 130 · lasts 1.538s
> - new ScaleDamageWithTime: max damage 3 · scale Per Second 0.75 · base Damage 1
> - new ScaleProjectileOverTime: base Scale 1 · max Scale 20 · scale Per Second 9 · effect Offset 15
> - new Projectile (SplitProjectile): pierce 25
> - new ScaleDamageWithTime: max damage 20
> - new ScaleProjectileOverTime: base Scale 20 · max Scale 20 · scale Per Second -20 · effect Offset -5
> - new DamageModifierForBloonState: bloon State Ice · bloon States Ice · damage Multiplier 1 · damage Additive 7.5 · must Be Modified yes
> - new Bonus damage (Moabs): +15 damage vs Moabs
> - new Freeze: layers ∞ · apply After Damage yes · lasts 1s
> - new AddHeatToBloon: heat Amount -10
> - new Emission: spread 180° · offset 180 · use Projectile Rotation yes · count 2
> - new Freeze: layers 5 · apply After Damage yes · lasts 1s
> - new Ability (MermonkyAbilityBig): cooldown 45s
> - new MutateRemoveAllAttacksOnAbilityActivate: lasts 3s · exclude Ability Attacks yes
> - new Activates attack: lasts 3s
> - new Attack: camo ✗ · range ∞ · attack Through Walls yes
> - new Weapon: cooldown 0.1s
> - new Emission: spread 30° · count 1
> - new Projectile: pierce 240
> - new Damage: damage 30 · can't damage White, Purple
> - new Travel: speed 260 · lasts 15s
> - new Bounces off map edge: change Rotation yes
> - new Freeze: layers 3 · lasts 3s
> - new Lifetime: rounds 1 · lasts 20s
> - new AddHeatToBloon: heat Amount -100
> - new Weapon (WeaponGlobalDamage): cooldown 7s
> - new Projectile (SnowstormProjectile): pierce ∞
> - new Lifetime: lasts 0.05s
> - new Slow: layers 10 · lasts 8s · multiplier 0.5
> - new Damage: damage 70 · can't damage White, Purple · ignore Immunity Destroy yes
> - new DamageModifierForBloonState: bloon State Freeze · bloon States Freeze · damage Multiplier 1 · damage Additive 70
> - loses Ability (MermonkyAbility)
> - loses MutateRemoveAllAttacksOnAbilityActivate
> - loses Activates attack
> - loses Attack
> - loses Weapon
> - loses Emission
> - loses Projectile
> - loses FilterBloonIfDamageType
> - loses Damage
> - loses Travel
> - loses Freeze
> - loses Lifetime
> - loses AddHeatToBloon
>
> > [!abstract]- Full stats 0-5-0
> > - **Tower** range 40
> > - **PlacementAreaTypeRangeBuff** range Multiplier 1.35
> > - **Attack** camo ✗
> >   - **Weapon** cooldown 0.75s
> >     - **Projectile** pierce 25
> >       - **FilterBloonIfDamageType** if Cant Hit Bloon Properties 4
> >       - **Damage** damage 15 · can't damage White, Purple
> >       - **Travel** speed 130 · lasts 1.538s
> >         - **FilterBloonIfDamageType** if Cant Hit Bloon Properties 4
> >       - **ScaleDamageWithTime** max damage 3 · scale Per Second 0.75 · base Damage 1
> >       - **ScaleProjectileOverTime** base Scale 1 · max Scale 20 · scale Per Second 10 · effect Offset 15
> >         - **Projectile (SplitProjectile)** pierce 25
> >           - **FilterBloonIfDamageType** if Cant Hit Bloon Properties 4
> >           - **Damage** damage 15 · can't damage White, Purple
> >           - **Travel** speed 100 · lasts 2s
> >             - **FilterBloonIfDamageType** if Cant Hit Bloon Properties 4
> >           - **ScaleDamageWithTime** max damage 20
> >           - **ScaleProjectileOverTime** base Scale 20 · max Scale 20 · scale Per Second -20 · effect Offset -5
> >           - **DamageModifierForBloonState** bloon State Ice · bloon States Ice · damage Multiplier 1 · damage Additive 7.5 · must Be Modified yes
> >           - **Bonus damage (Moabs)** +15 damage vs Moabs
> >           - **Freeze** layers ∞ · apply After Damage yes · lasts 1s
> >             - **Damage** damage 15 · can't damage White, Purple
> >           - **AddHeatToBloon** heat Amount -10
> >           - **FreezeModifierForTags** freeze Id Ice: MermonkeyFreeze · freeze Time Multiplier 0.5
> >         - **Emission** spread 180° · offset 180 · use Projectile Rotation yes · count 2
> >       - **Freeze** layers 5 · apply After Damage yes · lasts 1s
> >         - **Damage** damage 15 · can't damage White, Purple
> >       - **DamageModifierForBloonState** bloon State Ice · bloon States Ice · damage Multiplier 1 · damage Additive 7.5 · must Be Modified yes
> >       - **Bonus damage (Moabs)** +15 damage vs Moabs
> >       - **AddHeatToBloon** heat Amount -10
> >       - **FreezeModifierForTags** freeze Id Ice: MermonkeyFreeze · freeze Time Multiplier 0.5
> >   - **Weapon (Weapon2)** cooldown 0.75s
> >     - **Emission** spread 45° · count 2
> >     - **Projectile** pierce 25
> >       - **FilterBloonIfDamageType** if Cant Hit Bloon Properties 4
> >       - **Damage** damage 15 · can't damage White, Purple
> >       - **Travel** speed 130 · lasts 1.538s
> >         - **FilterBloonIfDamageType** if Cant Hit Bloon Properties 4
> >       - **ScaleDamageWithTime** max damage 3 · scale Per Second 0.75 · base Damage 1
> >       - **ScaleProjectileOverTime** base Scale 1 · max Scale 20 · scale Per Second 9 · effect Offset 15
> >         - **Projectile (SplitProjectile)** pierce 25
> >           - **FilterBloonIfDamageType** if Cant Hit Bloon Properties 4
> >           - **Damage** damage 15 · can't damage White, Purple
> >           - **Travel** speed 130 · lasts 1.538s
> >             - **FilterBloonIfDamageType** if Cant Hit Bloon Properties 4
> >           - **ScaleDamageWithTime** max damage 20
> >           - **ScaleProjectileOverTime** base Scale 20 · max Scale 20 · scale Per Second -20 · effect Offset -5
> >           - **DamageModifierForBloonState** bloon State Ice · bloon States Ice · damage Multiplier 1 · damage Additive 7.5 · must Be Modified yes
> >           - **Bonus damage (Moabs)** +15 damage vs Moabs
> >           - **Freeze** layers ∞ · apply After Damage yes · lasts 1s
> >             - **Damage** damage 15 · can't damage White, Purple
> >           - **AddHeatToBloon** heat Amount -10
> >         - **Emission** spread 180° · offset 180 · use Projectile Rotation yes · count 2
> >       - **Freeze** layers 5 · apply After Damage yes · lasts 1s
> >         - **Damage** damage 15 · can't damage White, Purple
> >       - **DamageModifierForBloonState** bloon State Ice · bloon States Ice · damage Multiplier 1 · damage Additive 7.5 · must Be Modified yes
> >       - **Bonus damage (Moabs)** +15 damage vs Moabs
> >       - **AddHeatToBloon** heat Amount -10
> > - **Ability (MermonkyAbilityBig)** cooldown 45s
> >   - **MutateRemoveAllAttacksOnAbilityActivate** lasts 3s · exclude Ability Attacks yes
> >   - **Activates attack** lasts 3s
> >     - **Attack** camo ✗ · range ∞ · attack Through Walls yes
> >       - **Weapon** cooldown 0.1s
> >         - **Emission** spread 30° · count 1
> >         - **Projectile** pierce 240
> >           - **FilterBloonIfDamageType** if Cant Hit Bloon Properties 4
> >           - **Damage** damage 30 · can't damage White, Purple
> >           - **Travel** speed 260 · lasts 15s
> >             - **FilterBloonIfDamageType** if Cant Hit Bloon Properties 4
> >           - **Bounces off map edge** change Rotation yes
> >           - **Freeze** layers 3 · lasts 3s
> >             - **Damage** damage 30 · can't damage White, Purple
> >           - **Lifetime** rounds 1 · lasts 20s
> >           - **AddHeatToBloon** heat Amount -100
> >       - **Weapon (WeaponGlobalDamage)** cooldown 7s
> >         - **Projectile (SnowstormProjectile)** pierce ∞
> >           - **Lifetime** lasts 0.05s
> >           - **Slow** layers 10 · lasts 8s · multiplier 0.5
> >           - **Damage** damage 70 · can't damage White, Purple · ignore Immunity Destroy yes
> >           - **AddHeatToBloon** heat Amount -10
> >           - **DamageModifierForBloonState** bloon State Freeze · bloon States Freeze · damage Multiplier 1 · damage Additive 70

%% col-break:33,b:blue-soft,sb:1,bc:blue %%
**Path 3**

> [!info]- 1 · Echosense Precision · $200
> ![[BTD6 Mermonkey 0-0-1.png|100]]
> *Mermonkey can detect Camo Bloons and tridents seek their target.*
> E $170 · H $215 · I $240 · XP 120 · total $500
>
> **Changes**
> - camo ✓
> - new Seeking: distance 80 · track New Targets yes · max Seek Angle 360 · turn Rate 260
>
> > [!abstract]- Full stats 0-0-1
> > - **Tower** range 28
> > - **PlacementAreaTypeRangeBuff** range Multiplier 1.35
> > - **Attack** camo ✓
> >   - **Weapon** cooldown 1.2s
> >     - **Projectile** pierce 2
> >       - **Travel** speed 200 · lasts 1s
> >       - **On pierce used up** pierce Interval 1 · count ∞ · minimum Time Difference In Frames 2
> >         - **Projectile (TridentAOE)** max pierce 3 · pierce 3 · can Collision Be Blocked By Map Los yes
> >           - **Damage** damage 2 · can't damage Lead
> >           - **Lifetime** use Round Time yes · lasts 0.05s
> >       - **Seeking** distance 80 · track New Targets yes · max Seek Angle 360 · turn Rate 260

> [!info]- 2 · Echosense Network · $280
> ![[BTD6 Mermonkey 0-0-2.png|100]]
> *Increases range for all Echosense Mermonkeys. Stacks up to 10 times.*
> E $240 · H $300 · I $335 · XP 670 · total $780
>
> **Changes**
> - new SupportStackingRange: max Stack Size 10 · max Stacks 10 · range Multiplier 0.075
> - new FilterInBaseTowerId: base Ids Mermonkey
> - new FilterInTowerTiers: path1 Max Tier ∞ · path2 Max Tier ∞ · path3 Min Tier 2 · path3 Max Tier ∞
>
> > [!abstract]- Full stats 0-0-2
> > - **Tower** range 28
> > - **PlacementAreaTypeRangeBuff** range Multiplier 1.35
> > - **Attack** camo ✓
> >   - **Weapon** cooldown 1.2s
> >     - **Projectile** pierce 2
> >       - **Travel** speed 200 · lasts 1s
> >       - **On pierce used up** pierce Interval 1 · count ∞ · minimum Time Difference In Frames 2
> >         - **Projectile (TridentAOE)** max pierce 3 · pierce 3 · can Collision Be Blocked By Map Los yes
> >           - **Damage** damage 2 · can't damage Lead
> >           - **Lifetime** use Round Time yes · lasts 0.05s
> >       - **Seeking** distance 80 · track New Targets yes · max Seek Angle 360 · turn Rate 260
> > - **SupportStackingRange** max Stack Size 10 · max Stacks 10 · range Multiplier 0.075
> >   - **FilterInBaseTowerId** base Ids Mermonkey
> >   - **FilterInTowerTiers** path1 Max Tier ∞ · path2 Max Tier ∞ · path3 Min Tier 2 · path3 Max Tier ∞

> [!info]- 3 · Alluring Melody · $2,000
> ![[BTD6 Mermonkey 0-0-3.png|100]]
> *Entrances non MOAB-Class Bloons with a hypnotic tune, magically detonating all damage over time effects, disrupting Bloon movement, and strips Camo.*
> E $1,700 · H $2,160 · I $2,400 · XP 3,000 · total $2,780
>
> **Changes**
> - new LinkProjectileRadiusToTowerRange: base Tower Range 28 · display Radius 28
> - new Projectile: pierce 6
> - new FilterOutTag: tag Moabs
> - new Lifetime: lasts 6s
> - new TranceBloon: speed Multiplier 3 · moab Orbit Speed 1 · duration 6 · orbit Radius 30 · radius Bloon Size Multiplier 8 · cooldown 4s · max Dot Damage 50
> - new Damage: damage 0 · can't damage Purple · ignore Immunity Destroy yes
> - new RefreshPierce: every 0.3 · is Buffed By Rate yes
> - new ClearHitBloons: every 0.3
> - new CollideExtraPierceReduction: bloon Tag Ceramic · extra Amount 1
> - new RemoveBloonModifiers: cleanse Camo yes
> - On pierce used up: use Bloon Position yes
> - Projectile (TridentAOE): max pierce +6 (3→9)
> - Projectile (TridentAOE): pierce +6 (3→9)
> - new Attack (AttackTrance): camo ✓ · attack Through Walls yes
> - new Weapon: cooldown 12s · custom Start Cooldown 1
> - new WeaponRateMin: min 12
> - new PauseOtherAttacks: duration 1.2 · duration Frames 72
> - new FilterWithTag: moab Tag yes · tag Moabs · inclusive yes · has Moab Tag yes
> - new FilterMutatedTarget: mutation Ids Trance
>
> > [!abstract]- Full stats 0-0-3
> > - **Tower** range 28
> > - **PlacementAreaTypeRangeBuff** range Multiplier 1.35
> > - **LinkProjectileRadiusToTowerRange** base Tower Range 28 · display Radius 28
> >   - **Projectile** pierce 6
> >     - **FilterOutTag** tag Moabs
> >     - **Lifetime** lasts 6s
> >     - **TranceBloon** speed Multiplier 3 · moab Orbit Speed 1 · duration 6 · orbit Radius 30 · radius Bloon Size Multiplier 8 · cooldown 4s · max Dot Damage 50
> >       - **Damage** damage 0 · can't damage Purple · ignore Immunity Destroy yes
> >     - **RefreshPierce** every 0.3 · is Buffed By Rate yes
> >     - **ClearHitBloons** every 0.3
> >       - **FilterOutTag** tag Moabs
> >     - **CollideExtraPierceReduction** bloon Tag Ceramic · extra Amount 1
> >     - **RemoveBloonModifiers** cleanse Camo yes
> > - **Attack** camo ✓
> >   - **Weapon** cooldown 1.2s
> >     - **Projectile** pierce 2
> >       - **Travel** speed 200 · lasts 1s
> >       - **On pierce used up** pierce Interval 1 · count ∞ · minimum Time Difference In Frames 2 · use Bloon Position yes
> >         - **Projectile (TridentAOE)** max pierce 9 · pierce 9 · can Collision Be Blocked By Map Los yes
> >           - **Damage** damage 2 · can't damage Lead
> >           - **Lifetime** use Round Time yes · lasts 0.05s
> >       - **Seeking** distance 80 · track New Targets yes · max Seek Angle 360 · turn Rate 260
> > - **SupportStackingRange** max Stack Size 10 · max Stacks 10 · range Multiplier 0.075
> >   - **FilterInBaseTowerId** base Ids Mermonkey
> >   - **FilterInTowerTiers** path1 Max Tier ∞ · path2 Max Tier ∞ · path3 Min Tier 2 · path3 Max Tier ∞
> > - **Attack (AttackTrance)** camo ✓ · attack Through Walls yes
> >   - **Weapon** cooldown 12s · custom Start Cooldown 1
> >     - **Projectile** pierce 6
> >       - **FilterOutTag** tag Moabs
> >       - **Lifetime** lasts 6s
> >       - **TranceBloon** speed Multiplier 3 · moab Orbit Speed 1 · duration 6 · orbit Radius 30 · radius Bloon Size Multiplier 8 · cooldown 4s · max Dot Damage 50
> >         - **Damage** damage 0 · can't damage Purple · ignore Immunity Destroy yes
> >       - **RefreshPierce** every 0.3 · is Buffed By Rate yes
> >       - **ClearHitBloons** every 0.3
> >         - **FilterOutTag** tag Moabs
> >       - **CollideExtraPierceReduction** bloon Tag Ceramic · extra Amount 1
> >       - **RemoveBloonModifiers** cleanse Camo yes
> >     - **WeaponRateMin** min 12
> >     - **PauseOtherAttacks** duration 1.2 · duration Frames 72
> >     - **FilterWithTag** moab Tag yes · tag Moabs · inclusive yes · has Moab Tag yes
> >     - **FilterMutatedTarget** mutation Ids Trance

> [!info]- 4 · Symphonic Resonance · $7,600
> ![[BTD6 Mermonkey 0-0-4.png|100]]
> *Hypnotic tune can affect low tier MOAB-Class Bloons. Can be set to echo from a nearby point.*
> E $6,460 · H $8,210 · I $9,120 · XP 14,500 · total $10,380
>
> **Changes**
> - range +4 (28→32)
> - new TranceTotemSpawner: within Tower Range yes
> - new Tower (TranceTotem): tower TranceTotem
> - loses LinkProjectileRadiusToTowerRange
> - loses Projectile
> - loses FilterOutTag
> - loses Lifetime
> - loses TranceBloon
> - loses Damage
> - loses RefreshPierce
> - loses ClearHitBloons
> - loses CollideExtraPierceReduction
> - loses RemoveBloonModifiers
> - loses Attack (AttackTrance)
> - loses Weapon
> - loses WeaponRateMin
> - loses PauseOtherAttacks
> - loses FilterWithTag
> - loses FilterMutatedTarget
>
> > [!abstract]- Full stats 0-0-4
> > - **Tower** range 32
> > - **PlacementAreaTypeRangeBuff** range Multiplier 1.35
> > - **TranceTotemSpawner** within Tower Range yes
> >   - **Tower (TranceTotem)** tower TranceTotem
> > - **Attack** camo ✓
> >   - **Weapon** cooldown 1.2s
> >     - **Projectile** pierce 2
> >       - **Travel** speed 200 · lasts 1s
> >       - **On pierce used up** pierce Interval 1 · count ∞ · minimum Time Difference In Frames 2 · use Bloon Position yes
> >         - **Projectile (TridentAOE)** max pierce 9 · pierce 9 · can Collision Be Blocked By Map Los yes
> >           - **Damage** damage 2 · can't damage Lead
> >           - **Lifetime** use Round Time yes · lasts 0.05s
> >       - **Seeking** distance 80 · track New Targets yes · max Seek Angle 360 · turn Rate 260
> > - **SupportStackingRange** max Stack Size 10 · max Stacks 10 · range Multiplier 0.075
> >   - **FilterInBaseTowerId** base Ids Mermonkey
> >   - **FilterInTowerTiers** path1 Max Tier ∞ · path2 Max Tier ∞ · path3 Min Tier 2 · path3 Max Tier ∞

> [!info]- 5 · The Final Harmonic · $25,000
> ![[BTD6 Mermonkey 0-0-5.png|100]]
> *This Elder can echo its irresistible tune anywhere. While devastating to Bloons, the call inspires nearby Heroes with improved range and cooldowns, and Magic Monkeys extra pierce.*
> E $21,250 · H $27,000 · I $30,000 · XP 52,000 · total $35,380
>
> **Changes**
> - range +6 (32→38)
> - Projectile (TridentAOE): max pierce +9 (9→18)
> - Projectile (TridentAOE): pierce +9 (9→18)
> - loses TranceTotemSpawner
>
> > [!abstract]- Full stats 0-0-5
> > - **Tower** range 38
> > - **PlacementAreaTypeRangeBuff** range Multiplier 1.35
> >   - **Tower (TranceTotem)** tower TranceTotem
> > - **Attack** camo ✓
> >   - **Weapon** cooldown 1.2s
> >     - **Projectile** pierce 2
> >       - **Travel** speed 200 · lasts 1s
> >       - **On pierce used up** pierce Interval 1 · count ∞ · minimum Time Difference In Frames 2 · use Bloon Position yes
> >         - **Projectile (TridentAOE)** max pierce 18 · pierce 18 · can Collision Be Blocked By Map Los yes
> >           - **Damage** damage 2 · can't damage Lead
> >           - **Lifetime** use Round Time yes · lasts 0.05s
> >       - **Seeking** distance 80 · track New Targets yes · max Seek Angle 360 · turn Rate 260
> > - **SupportStackingRange** max Stack Size 10 · max Stacks 10 · range Multiplier 0.075
> >   - **FilterInBaseTowerId** base Ids Mermonkey
> >   - **FilterInTowerTiers** path1 Max Tier ∞ · path2 Max Tier ∞ · path3 Min Tier 2 · path3 Max Tier ∞

%% col-end %%

## Crosspaths

What a crosspath adds compared with the same tier without it. The x-2 column includes x-1 (e.g. 5-2-0 vs 5-0-0). Only tiers 1–2 of a second path can be added to tier 3+.

### Path 1 · Trident Efficiency → Trident Swiftness → Abyss Dweller → Abyssal Warrior → Lord of the Abyss

| Tier | + Sharper Prongs (x-1-0) | + Tidal Chill (x-2-0) | + Echosense Precision (x-0-1) | + Echosense Network (x-0-2) |
|---|---|---|---|---|
| **1** Trident Efficiency | pierce +1 (2→3)<br>Projectile (TridentAOE): max pierce +3 (3→6)<br>Projectile (TridentAOE): pierce +3 (3→6) | pierce +1 (2→3)<br>Projectile (TridentAOE): max pierce +3 (3→6)<br>Projectile (TridentAOE): pierce +3 (3→6)<br>new Freeze: layers 4 · apply After Damage yes · lasts 0.5s<br>new Damage: damage 2 · can't damage Lead | camo ✓<br>new Seeking: distance 80 · track New Targets yes · max Seek Angle 360 · turn Rate 260 | camo ✓<br>new Seeking: distance 80 · track New Targets yes · max Seek Angle 360 · turn Rate 260<br>new SupportStackingRange: max Stack Size 10 · max Stacks 10 · range Multiplier 0.075<br>new FilterInBaseTowerId: base Ids Mermonkey<br>new FilterInTowerTiers: path1 Max Tier ∞ · path2 Max Tier ∞ · path3 Min Tier 2 · path3 Max Tier ∞ |
| **2** Trident Swiftness | pierce +1 (2→3)<br>Projectile (TridentAOE): max pierce +3 (3→6)<br>Projectile (TridentAOE): pierce +3 (3→6) | pierce +1 (2→3)<br>Projectile (TridentAOE): max pierce +3 (3→6)<br>Projectile (TridentAOE): pierce +3 (3→6)<br>new Freeze: layers 4 · apply After Damage yes · lasts 0.5s<br>new Damage: damage 2 · can't damage Lead | camo ✓<br>new Seeking: distance 80 · track New Targets yes · max Seek Angle 360 · turn Rate 390 | camo ✓<br>new Seeking: distance 80 · track New Targets yes · max Seek Angle 360 · turn Rate 390<br>new SupportStackingRange: max Stack Size 10 · max Stacks 10 · range Multiplier 0.075<br>new FilterInBaseTowerId: base Ids Mermonkey<br>new FilterInTowerTiers: path1 Max Tier ∞ · path2 Max Tier ∞ · path3 Min Tier 2 · path3 Max Tier ∞ |
| **3** Abyss Dweller | pierce +1 (2→3)<br>Projectile (TridentAOE): max pierce +3 (3→6)<br>Projectile (TridentAOE): pierce +3 (3→6)<br>Projectile (Explosion): pierce +5.25 (15→20.25)<br>new Bonus damage (): damage Multiplier 1 | pierce +1 (2→3)<br>Projectile (TridentAOE): max pierce +3 (3→6)<br>Projectile (TridentAOE): pierce +3 (3→6)<br>new Freeze: layers 4 · apply After Damage yes · lasts 0.5s<br>new Damage: damage 4 · can't damage Lead<br>*… +2 more, see below* | camo ✓<br>new Seeking: distance 80 · track New Targets yes · max Seek Angle 360 · turn Rate 390<br>Attack (AttackTentacle1): camo ✓<br>Attack (AttackTentacle2): camo ✓<br>Attack (AttackTentacle3): camo ✓<br>*… +5 more, see below* | camo ✓<br>new Seeking: distance 80 · track New Targets yes · max Seek Angle 360 · turn Rate 390<br>Attack (AttackTentacle1): camo ✓<br>Attack (AttackTentacle2): camo ✓<br>Attack (AttackTentacle3): camo ✓<br>*… +8 more, see below* |
| **4** Abyssal Warrior | pierce +1 (2→3)<br>Projectile (TridentAOE): max pierce +3 (3→6)<br>Projectile (TridentAOE): pierce +3 (3→6)<br>Projectile (Explosion): pierce +8.75 (25→33.75) | pierce +1 (2→3)<br>Projectile (TridentAOE): max pierce +3 (3→6)<br>Projectile (TridentAOE): pierce +3 (3→6)<br>new Freeze: layers 4 · apply After Damage yes · lasts 0.5s<br>new Damage: damage 8 · can't damage Lead<br>Projectile (Explosion): pierce +8.75 (25→33.75) | camo ✓<br>new Seeking: distance 80 · track New Targets yes · max Seek Angle 360 · turn Rate 390<br>Attack (AttackTentacle1): camo ✓<br>Attack (AttackTentacle2): camo ✓<br>Attack (AttackTentacle3): camo ✓<br>*… +5 more, see below* | camo ✓<br>new Seeking: distance 80 · track New Targets yes · max Seek Angle 360 · turn Rate 390<br>Attack (AttackTentacle1): camo ✓<br>Attack (AttackTentacle2): camo ✓<br>Attack (AttackTentacle3): camo ✓<br>*… +8 more, see below* |
| **5** Lord of the Abyss | pierce +1 (9→10)<br>Projectile (TridentAOE): max pierce +3 (3→6)<br>Projectile (TridentAOE): pierce +3 (3→6)<br>Projectile (Explosion): pierce +17.5 (50→67.5) | pierce +1 (9→10)<br>Projectile (TridentAOE): max pierce +3 (3→6)<br>Projectile (TridentAOE): pierce +3 (3→6)<br>new Freeze: layers 4 · apply After Damage yes · lasts 0.5s<br>new Damage: damage 10 · can't damage Lead<br>Projectile (Explosion): pierce +17.5 (50→67.5) | camo ✓<br>new Seeking: distance 80 · track New Targets yes · max Seek Angle 360 · turn Rate 390<br>Attack (AttackTentacle1): camo ✓<br>Attack (AttackTentacle2): camo ✓<br>Attack (AttackTentacle3): camo ✓<br>*… +5 more, see below* | camo ✓<br>new Seeking: distance 80 · track New Targets yes · max Seek Angle 360 · turn Rate 390<br>Attack (AttackTentacle1): camo ✓<br>Attack (AttackTentacle2): camo ✓<br>Attack (AttackTentacle3): camo ✓<br>*… +8 more, see below* |

> [!abstract]- All changes of the long crosspaths · path 1
> **3-2-0** vs 3-0-0
> - pierce +1 (2→3)
> - Projectile (TridentAOE): max pierce +3 (3→6)
> - Projectile (TridentAOE): pierce +3 (3→6)
> - new Freeze: layers 4 · apply After Damage yes · lasts 0.5s
> - new Damage: damage 4 · can't damage Lead
> - Projectile (Explosion): pierce +5.25 (15→20.25)
> - new Bonus damage (): damage Multiplier 1
>
> **3-0-1** vs 3-0-0
> - camo ✓
> - new Seeking: distance 80 · track New Targets yes · max Seek Angle 360 · turn Rate 390
> - Attack (AttackTentacle1): camo ✓
> - Attack (AttackTentacle2): camo ✓
> - Attack (AttackTentacle3): camo ✓
> - Attack (AttackTentacle4): camo ✓
> - Attack (AttackTentacle5): camo ✓
> - Attack (AttackTentacle6): camo ✓
> - Attack (AttackTentacle7): camo ✓
> - Attack (AttackTentacle8): camo ✓
>
> **3-0-2** vs 3-0-0
> - camo ✓
> - new Seeking: distance 80 · track New Targets yes · max Seek Angle 360 · turn Rate 390
> - Attack (AttackTentacle1): camo ✓
> - Attack (AttackTentacle2): camo ✓
> - Attack (AttackTentacle3): camo ✓
> - Attack (AttackTentacle4): camo ✓
> - Attack (AttackTentacle5): camo ✓
> - Attack (AttackTentacle6): camo ✓
> - Attack (AttackTentacle7): camo ✓
> - Attack (AttackTentacle8): camo ✓
> - new SupportStackingRange: max Stack Size 10 · max Stacks 10 · range Multiplier 0.075
> - new FilterInBaseTowerId: base Ids Mermonkey
> - new FilterInTowerTiers: path1 Max Tier ∞ · path2 Max Tier ∞ · path3 Min Tier 2 · path3 Max Tier ∞
>
> **4-0-1** vs 4-0-0
> - camo ✓
> - new Seeking: distance 80 · track New Targets yes · max Seek Angle 360 · turn Rate 390
> - Attack (AttackTentacle1): camo ✓
> - Attack (AttackTentacle2): camo ✓
> - Attack (AttackTentacle3): camo ✓
> - Attack (AttackTentacle4): camo ✓
> - Attack (AttackTentacle5): camo ✓
> - Attack (AttackTentacle6): camo ✓
> - Attack (AttackTentacle7): camo ✓
> - Attack (AttackTentacle8): camo ✓
>
> **4-0-2** vs 4-0-0
> - camo ✓
> - new Seeking: distance 80 · track New Targets yes · max Seek Angle 360 · turn Rate 390
> - Attack (AttackTentacle1): camo ✓
> - Attack (AttackTentacle2): camo ✓
> - Attack (AttackTentacle3): camo ✓
> - Attack (AttackTentacle4): camo ✓
> - Attack (AttackTentacle5): camo ✓
> - Attack (AttackTentacle6): camo ✓
> - Attack (AttackTentacle7): camo ✓
> - Attack (AttackTentacle8): camo ✓
> - new SupportStackingRange: max Stack Size 10 · max Stacks 10 · range Multiplier 0.075
> - new FilterInBaseTowerId: base Ids Mermonkey
> - new FilterInTowerTiers: path1 Max Tier ∞ · path2 Max Tier ∞ · path3 Min Tier 2 · path3 Max Tier ∞
>
> **5-0-1** vs 5-0-0
> - camo ✓
> - new Seeking: distance 80 · track New Targets yes · max Seek Angle 360 · turn Rate 390
> - Attack (AttackTentacle1): camo ✓
> - Attack (AttackTentacle2): camo ✓
> - Attack (AttackTentacle3): camo ✓
> - Attack (AttackTentacle4): camo ✓
> - Attack (AttackTentacle5): camo ✓
> - Attack (AttackTentacle6): camo ✓
> - Attack (AttackTentacle7): camo ✓
> - Attack (AttackTentacle8): camo ✓
>
> **5-0-2** vs 5-0-0
> - camo ✓
> - new Seeking: distance 80 · track New Targets yes · max Seek Angle 360 · turn Rate 390
> - Attack (AttackTentacle1): camo ✓
> - Attack (AttackTentacle2): camo ✓
> - Attack (AttackTentacle3): camo ✓
> - Attack (AttackTentacle4): camo ✓
> - Attack (AttackTentacle5): camo ✓
> - Attack (AttackTentacle6): camo ✓
> - Attack (AttackTentacle7): camo ✓
> - Attack (AttackTentacle8): camo ✓
> - new SupportStackingRange: max Stack Size 10 · max Stacks 10 · range Multiplier 0.075
> - new FilterInBaseTowerId: base Ids Mermonkey
> - new FilterInTowerTiers: path1 Max Tier ∞ · path2 Max Tier ∞ · path3 Min Tier 2 · path3 Max Tier ∞

### Path 2 · Sharper Prongs → Tidal Chill → Riptide Champion → Arctic Knight → Popseidon

| Tier | + Trident Efficiency (1-x-0) | + Trident Swiftness (2-x-0) | + Echosense Precision (0-x-1) | + Echosense Network (0-x-2) |
|---|---|---|---|---|
| **1** Sharper Prongs | cooldown -20% (1.2→0.96s) | cooldown -45% (1.2→0.66s)<br>speed +100 (200→300)<br>lifespan −0.3333 (1→0.6667) | camo ✓<br>new Seeking: distance 80 · track New Targets yes · max Seek Angle 360 · turn Rate 260 | camo ✓<br>new Seeking: distance 80 · track New Targets yes · max Seek Angle 360 · turn Rate 260<br>new SupportStackingRange: max Stack Size 10 · max Stacks 10 · range Multiplier 0.075<br>new FilterInBaseTowerId: base Ids Mermonkey<br>new FilterInTowerTiers: path1 Max Tier ∞ · path2 Max Tier ∞ · path3 Min Tier 2 · path3 Max Tier ∞ |
| **2** Tidal Chill | cooldown -20% (1.2→0.96s) | cooldown -45% (1.2→0.66s)<br>speed +100 (200→300)<br>lifespan −0.3333 (1→0.6667) | camo ✓<br>new Seeking: distance 80 · track New Targets yes · max Seek Angle 360 · turn Rate 260 | camo ✓<br>new Seeking: distance 80 · track New Targets yes · max Seek Angle 360 · turn Rate 260<br>new SupportStackingRange: max Stack Size 10 · max Stacks 10 · range Multiplier 0.075<br>new FilterInBaseTowerId: base Ids Mermonkey<br>new FilterInTowerTiers: path1 Max Tier ∞ · path2 Max Tier ∞ · path3 Min Tier 2 · path3 Max Tier ∞ |
| **3** Riptide Champion | cooldown -20% (1.5→1.2s) | cooldown -45% (1.5→0.825s)<br>speed +65 (130→195)<br>lifespan −0.5128 (1.538→1.026)<br>ScaleDamageWithTime: scale Per Second +0.25 (0.5→0.75)<br>ScaleProjectileOverTime: scale Per Second +5 (10→15) | camo ✓<br>new Seeking: distance 80 · track New Targets yes · max Seek Angle 360 · turn Rate 169 | camo ✓<br>new Seeking: distance 80 · track New Targets yes · max Seek Angle 360 · turn Rate 169<br>new SupportStackingRange: max Stack Size 10 · max Stacks 10 · range Multiplier 0.075<br>new FilterInBaseTowerId: base Ids Mermonkey<br>new FilterInTowerTiers: path1 Max Tier ∞ · path2 Max Tier ∞ · path3 Min Tier 2 · path3 Max Tier ∞ |
| **4** Arctic Knight | cooldown -20% (1.5→1.2s) | cooldown -45% (1.5→0.825s)<br>speed +65 (130→195)<br>lifespan −0.5128 (1.538→1.026)<br>ScaleDamageWithTime: scale Per Second +0.375 (0.75→1.125)<br>ScaleProjectileOverTime: scale Per Second +5 (10→15)<br>speed +130 (260→390) | camo ✓<br>new Seeking: distance 80 · track New Targets yes · max Seek Angle 360 · turn Rate 169<br>Emission: spread −20 (30→10) | camo ✓<br>new Seeking: distance 80 · track New Targets yes · max Seek Angle 360 · turn Rate 169<br>new SupportStackingRange: max Stack Size 10 · max Stacks 10 · range Multiplier 0.075<br>new FilterInBaseTowerId: base Ids Mermonkey<br>new FilterInTowerTiers: path1 Max Tier ∞ · path2 Max Tier ∞ · path3 Min Tier 2 · path3 Max Tier ∞<br>Emission: spread −20 (30→10) |
| **5** Popseidon | cooldown -20% (0.75→0.6s)<br>Weapon (Weapon2): cooldown -20% (0.75→0.6s) | cooldown -45% (0.75→0.4125s)<br>speed +65 (130→195)<br>lifespan −0.5128 (1.538→1.026)<br>ScaleDamageWithTime: scale Per Second +0.375 (0.75→1.125)<br>ScaleProjectileOverTime: scale Per Second +5 (10→15)<br>*… +2 more, see below* | camo ✓<br>new Seeking: distance 80 · track New Targets yes · max Seek Angle 360 · turn Rate 169<br>Emission: spread +15 (45→60) | camo ✓<br>new Seeking: distance 80 · track New Targets yes · max Seek Angle 360 · turn Rate 169<br>Emission: spread +15 (45→60)<br>new SupportStackingRange: max Stack Size 10 · max Stacks 10 · range Multiplier 0.075<br>new FilterInBaseTowerId: base Ids Mermonkey<br>new FilterInTowerTiers: path1 Max Tier ∞ · path2 Max Tier ∞ · path3 Min Tier 2 · path3 Max Tier ∞ |

> [!abstract]- All changes of the long crosspaths · path 2
> **2-5-0** vs 0-5-0
> - cooldown -45% (0.75→0.4125s)
> - speed +65 (130→195)
> - lifespan −0.5128 (1.538→1.026)
> - ScaleDamageWithTime: scale Per Second +0.375 (0.75→1.125)
> - ScaleProjectileOverTime: scale Per Second +5 (10→15)
> - Weapon (Weapon2): cooldown -45% (0.75→0.4125s)
> - speed +130 (260→390)

### Path 3 · Echosense Precision → Echosense Network → Alluring Melody → Symphonic Resonance → The Final Harmonic

| Tier | + Trident Efficiency (1-0-x) | + Trident Swiftness (2-0-x) | + Sharper Prongs (0-1-x) | + Tidal Chill (0-2-x) |
|---|---|---|---|---|
| **1** Echosense Precision | cooldown -20% (1.2→0.96s) | cooldown -45% (1.2→0.66s)<br>speed +100 (200→300)<br>lifespan −0.3333 (1→0.6667)<br>Seeking: turn Rate +130 (260→390) | pierce +1 (2→3)<br>Projectile (TridentAOE): max pierce +3 (3→6)<br>Projectile (TridentAOE): pierce +3 (3→6) | pierce +1 (2→3)<br>Projectile (TridentAOE): max pierce +3 (3→6)<br>Projectile (TridentAOE): pierce +3 (3→6)<br>new Freeze: layers 4 · apply After Damage yes · lasts 0.5s<br>new Damage: damage 2 · can't damage Lead |
| **2** Echosense Network | cooldown -20% (1.2→0.96s) | cooldown -45% (1.2→0.66s)<br>speed +100 (200→300)<br>lifespan −0.3333 (1→0.6667)<br>Seeking: turn Rate +130 (260→390) | pierce +1 (2→3)<br>Projectile (TridentAOE): max pierce +3 (3→6)<br>Projectile (TridentAOE): pierce +3 (3→6) | pierce +1 (2→3)<br>Projectile (TridentAOE): max pierce +3 (3→6)<br>Projectile (TridentAOE): pierce +3 (3→6)<br>new Freeze: layers 4 · apply After Damage yes · lasts 0.5s<br>new Damage: damage 2 · can't damage Lead |
| **3** Alluring Melody | RefreshPierce: interval -10% (0.3→0.27s)<br>ClearHitBloons: interval -10% (0.3→0.27s)<br>cooldown -20% (1.2→0.96s)<br>PauseOtherAttacks: duration −0.24 (1.2→0.96)<br>PauseOtherAttacks: duration Frames −15 (72→57)<br>loses FilterMutatedTarget | TranceBloon: speed Multiplier +1.5 (3→4.5)<br>TranceBloon: moab Orbit Speed +0.5 (1→1.5)<br>RefreshPierce: interval -22% (0.3→0.234s)<br>ClearHitBloons: interval -22% (0.3→0.234s)<br>cooldown -45% (1.2→0.66s)<br>*… +6 more, see below* | pierce +2 (6→8)<br>pierce +1 (2→3)<br>Projectile (TridentAOE): max pierce +3 (9→12)<br>Projectile (TridentAOE): pierce +3 (9→12)<br>loses FilterMutatedTarget | pierce +2 (6→8)<br>pierce +1 (2→3)<br>Projectile (TridentAOE): max pierce +3 (9→12)<br>Projectile (TridentAOE): pierce +3 (9→12)<br>new Freeze: layers 4 · apply After Damage yes · lasts 0.5s<br>*… +2 more, see below* |
| **4** Symphonic Resonance | cooldown -20% (1.2→0.96s) | cooldown -45% (1.2→0.66s)<br>speed +100 (200→300)<br>lifespan −0.3333 (1→0.6667)<br>Seeking: turn Rate +130 (260→390) | pierce +1 (2→3)<br>Projectile (TridentAOE): max pierce +3 (9→12)<br>Projectile (TridentAOE): pierce +3 (9→12) | pierce +1 (2→3)<br>Projectile (TridentAOE): max pierce +3 (9→12)<br>Projectile (TridentAOE): pierce +3 (9→12)<br>new Freeze: layers 4 · apply After Damage yes · lasts 0.5s<br>new Damage: damage 2 · can't damage Lead |
| **5** The Final Harmonic | cooldown -20% (1.2→0.96s) | cooldown -45% (1.2→0.66s)<br>speed +100 (200→300)<br>lifespan −0.3333 (1→0.6667)<br>Seeking: turn Rate +130 (260→390) | pierce +1 (2→3)<br>Projectile (TridentAOE): max pierce +3 (18→21)<br>Projectile (TridentAOE): pierce +3 (18→21) | pierce +1 (2→3)<br>Projectile (TridentAOE): max pierce +3 (18→21)<br>Projectile (TridentAOE): pierce +3 (18→21)<br>new Freeze: layers 4 · apply After Damage yes · lasts 0.5s<br>new Damage: damage 2 · can't damage Lead |

> [!abstract]- All changes of the long crosspaths · path 3
> **2-0-3** vs 0-0-3
> - TranceBloon: speed Multiplier +1.5 (3→4.5)
> - TranceBloon: moab Orbit Speed +0.5 (1→1.5)
> - RefreshPierce: interval -22% (0.3→0.234s)
> - ClearHitBloons: interval -22% (0.3→0.234s)
> - cooldown -45% (1.2→0.66s)
> - speed +100 (200→300)
> - lifespan −0.3333 (1→0.6667)
> - Seeking: turn Rate +130 (260→390)
> - PauseOtherAttacks: duration −0.54 (1.2→0.66)
> - PauseOtherAttacks: duration Frames −33 (72→39)
> - loses FilterMutatedTarget
>
> **0-2-3** vs 0-0-3
> - pierce +2 (6→8)
> - pierce +1 (2→3)
> - Projectile (TridentAOE): max pierce +3 (9→12)
> - Projectile (TridentAOE): pierce +3 (9→12)
> - new Freeze: layers 4 · apply After Damage yes · lasts 0.5s
> - new Damage: damage 2 · can't damage Lead
> - loses FilterMutatedTarget
