---
tags:
  - btd6/tower
  - btd6/tower/primary
category: "Primary"
cost: 300
cost_hard: 325
range: 60
damage: 1
pierce: 1
cooldown: 1.2
camo: false
cant_damage:
  - Lead
  - Frozen
path_1:
  - Quickdraw
  - Standoff
  - Big Iron
  - Twin Sixes
  - The Blazing Sun
path_2:
  - Eagle Eye
  - Bullseye
  - Deadeye
  - Bounty Hunter
  - Golden Justice
path_3:
  - Wanderer
  - Nomad
  - Enforcer
  - Avenger
  - The Desert Phantom
paragon: ""
---

# Desperado

[[Bloons TD 6]] › [[Towers]] · **Primary** · game data v57.4

%% col-start %%
%% col-break:78 %%
> [!summary] At a glance
> *No Monkey claims to know the Desperado well, and no rumor matches the accuracy of the iron on that swaggering hip. Attacks in 2 shot bursts.*
> **Cost** **$300** · E $255 · H $325 · I $360 ([[Costs and XP|difficulty prices]])
> **Placed on** land · **Range** 60 · **Damage** 1 · **Pierce** 1 · **Cooldown** 1.2s · **Camo** ✗ · **Can't damage** Lead, Frozen ([[Damage and Immunities|types]])
%% col-break:22 %%
![[BTD6 Desperado.png|180]]
%% col-end %%

## What it can pop

Own damage only, cheapest upgrade states that do it (crosspaths included). Help from other towers is listed in [[Damage and Immunities]]; it works on any tower in range unless the line says otherwise.

| | Default | Own upgrades | Help from others |
|---|---|---|---|
| **Lead** | ✗ | 0-3-0 Deadeye · 3-0-0 Big Iron · 0-0-5 The Desert Phantom | [[Damage and Immunities#Help with Lead\|8 effects]] |
| **Black** | ✓ | — | [[Damage and Immunities#Help with Black\|5 effects]] |
| **White** | ✓ | — | [[Damage and Immunities#Help with White\|5 effects]] |
| **Purple** | ✓ | — | [[Damage and Immunities#Help with Purple\|5 effects]] |
| **Camo** | ✗ | 0-1-0 Eagle Eye | [[Damage and Immunities#Help with Camo\|16 effects]] |

## Stats by tier

Main attack only; open a tier card below for everything. Cost is Medium, total includes the tower. Terms: [[Reading Stat Blocks]].

| Tier | Upgrade | Cost | Total | Damage | Pierce | Cooldown (s) | Range | Camo | Can't damage |
|---|---|---|---|---|---|---|---|---|---|
| 0-0-0 | base | $300 | $300 | 1 | 1 | 1.2 | 60 | ✗ | Lead, Frozen |
| **1-0-0** | Quickdraw | $200 | $500 | 1 | 1 | 1.2 | 60 | ✗ | Lead, Frozen |
| **2-0-0** | Standoff | $200 | $700 | 1 | 1 | 1.2 | 60 | ✗ | Lead, Frozen |
| **3-0-0** | Big Iron | $1,200 | $1,900 | 2 | 1 | 1.2 | 60 | ✗ | — |
| **4-0-0** | Twin Sixes | $5,800 | $7,700 | 6 | 1 | 1.2 | 60 | ✗ | — |
| **5-0-0** | The Blazing Sun | $16,500 | $24,200 | 20 | 1 | 0.3 | 60 | ✗ | — |
| **0-1-0** | Eagle Eye | $150 | $450 | 1 | 1 | 1.2 | 60 | ✓ | Lead, Frozen |
| **0-2-0** | Bullseye | $350 | $800 | 1 | 1 | 1.2 | 60 | ✓ | Lead, Frozen |
| **0-3-0** | Deadeye | $3,000 | $3,800 | 6 | 1 | 1.2 | 80 | ✓ | — |
| **0-4-0** | Bounty Hunter | $6,000 | $9,800 | 6 | 1 | 1.2 | 80 | ✓ | — |
| **0-5-0** | Golden Justice | $42,000 | $51,800 | 24 | 1 | 1.2 | 80 | ✓ | — |
| **0-0-1** | Wanderer | $220 | $520 | 1 | 1 | 1.2 | 60 | ✗ | Lead, Frozen |
| **0-0-2** | Nomad | $280 | $800 | 1 | 1 | 1.2 | 60 | ✗ | Lead, Frozen |
| **0-0-3** | Enforcer | $2,100 | $2,900 | 6 | 1 | 1.2 | 60 | ✗ | Lead, Frozen |
| **0-0-4** | Avenger | $9,500 | $12,400 | 18 | 1 | 1.2 | 60 | ✗ | Lead, Frozen |
| **0-0-5** | The Desert Phantom | $31,000 | $43,400 | 50 | 1 | 0.6 | 60 | ✗ | Lead, Frozen |

## Upgrades

%% col-start %%
%% col-break:33,b:blue-soft,sb:1,bc:blue %%
**Path 1**

> [!info]- 1 · Quickdraw · $200
> ![[BTD6 Desperado 1-0-0.png|100]]
> *Attacks faster the further Bloons are from Desperado.*
> E $170 · H $215 · I $240 · XP 200 · total $500
>
> **Changes**
> - new BloonDistanceRateBonus: rate Bonus Per Range 0.01 · range Max 50
>
> > [!abstract]- Full stats 1-0-0
> > - **Tower** range 60
> > - **Attack** camo ✗
> >   - **Weapon** cooldown 1.2s
> >     - **Projectile** max pierce 1 · pierce 1
> >       - **Damage** damage 1 · can't damage Lead, Frozen
> >     - **BurstWeaponBehavior** every 0.1 · count 2
> >     - **BloonDistanceRateBonus** rate Bonus Per Range 0.01 · range Max 50

> [!info]- 2 · Standoff · $200
> ![[BTD6 Desperado 2-0-0.png|100]]
> *Attacks faster the fewer Bloons are in range.*
> E $170 · H $215 · I $240 · XP 450 · total $700
>
> **Changes**
> - new Standoff: max Rate Increase 0.6 · rate Decrease Per Bloon 0.1
>
> > [!abstract]- Full stats 2-0-0
> > - **Tower** range 60
> > - **Attack** camo ✗
> >   - **Weapon** cooldown 1.2s
> >     - **Projectile** max pierce 1 · pierce 1
> >       - **Damage** damage 1 · can't damage Lead, Frozen
> >     - **BurstWeaponBehavior** every 0.1 · count 2
> >     - **BloonDistanceRateBonus** rate Bonus Per Range 0.01 · range Max 50
> >     - **Standoff** max Rate Increase 0.6 · rate Decrease Per Bloon 0.1

> [!info]- 3 · Big Iron · $1,200
> ![[BTD6 Desperado 3-0-0.png|100]]
> *Upgrades pistol to a 6-shot revolver that can pop Lead Bloons. Attacks even faster the fewer Bloons are in range.*
> E $1,020 · H $1,295 · I $1,440 · XP 2,100 · total $1,900
>
> **Changes**
> - damage +1 (1→2)
> - now pops all types
> - BurstWeaponBehavior: count +4 (2→6)
> - Standoff: max Rate Increase +0.6 (0.6→1.2)
> - Standoff: rate Decrease Per Bloon +0.1 (0.1→0.2)
>
> > [!abstract]- Full stats 3-0-0
> > - **Tower** range 60
> > - **Attack** camo ✗
> >   - **Weapon** cooldown 1.2s
> >     - **Projectile** max pierce 1 · pierce 1
> >       - **Damage** damage 2 · pops all types
> >     - **BurstWeaponBehavior** every 0.1 · count 6
> >     - **BloonDistanceRateBonus** rate Bonus Per Range 0.01 · range Max 50
> >     - **Standoff** max Rate Increase 1.2 · rate Decrease Per Bloon 0.2

> [!info]- 4 · Twin Sixes · $5,800
> ![[BTD6 Desperado 4-0-0.png|100]]
> *Gains twin higher damage revolvers.*
> E $4,930 · H $6,265 · I $6,960 · XP 9,500 · total $7,700
>
> **Changes**
> - new Emission: projectile Count 1 · rotate Projectile With Tower yes · spread Projectiles Across Markers yes
> - damage +4 (2→6)
> - BurstWeaponBehavior: interval -50% (0.1→0.05s)
> - BurstWeaponBehavior: count +6 (6→12)
>
> > [!abstract]- Full stats 4-0-0
> > - **Tower** range 60
> > - **Attack** camo ✗
> >   - **Weapon** cooldown 1.2s
> >     - **Emission** projectile Count 1 · rotate Projectile With Tower yes · spread Projectiles Across Markers yes
> >     - **Projectile** max pierce 1 · pierce 1
> >       - **Damage** damage 6 · pops all types
> >     - **BurstWeaponBehavior** every 0.05 · count 12
> >     - **BloonDistanceRateBonus** rate Bonus Per Range 0.01 · range Max 50
> >     - **Standoff** max Rate Increase 1.2 · rate Decrease Per Bloon 0.2

> [!info]- 5 · The Blazing Sun · $16,500
> ![[BTD6 Desperado 5-0-0.png|100]]
> *They say Desperado shoots so fast them revolvers catch alight.*
> E $14,025 · H $17,820 · I $19,800 · XP 29,000 · total $24,200
>
> **Changes**
> - cooldown -75% (1.2→0.3s)
> - damage +14 (6→20)
> - new Bonus damage (Ceramic): +40 damage vs Ceramic
> - new TheBlazingSun: max Stacks 75 · stacks To Burn 50 · attack Speed Per Stack -0.01 · debuff Expires After Frames 53
> - new Applies to bloon: layers ∞ · lasts 6.05s · apply Only If Damaged yes
> - new Damage over time: damage 75 · can't damage Purple · every 1.5 · is Fire Based yes
> - new Projectile (BlazingSunAreaProjectile): pierce 8 · can Collision Be Blocked By Map Los yes
> - new Lifetime: rounds 1 · lasts 0.1s
> - new Applies to bloon: layers ∞ · lasts 12.05s · apply Only If Damaged yes
>
> > [!abstract]- Full stats 5-0-0
> > - **Tower** range 60
> > - **Attack** camo ✗
> >   - **Weapon** cooldown 0.3s
> >     - **Emission** projectile Count 1 · rotate Projectile With Tower yes · spread Projectiles Across Markers yes
> >     - **Projectile** max pierce 1 · pierce 1
> >       - **Damage** damage 20 · pops all types
> >       - **Bonus damage (Ceramic)** +40 damage vs Ceramic
> >     - **BurstWeaponBehavior** every 0.05 · count 12
> >     - **BloonDistanceRateBonus** rate Bonus Per Range 0.01 · range Max 50
> >     - **Standoff** max Rate Increase 1.2 · rate Decrease Per Bloon 0.2
> >     - **TheBlazingSun** max Stacks 75 · stacks To Burn 50 · attack Speed Per Stack -0.01 · debuff Expires After Frames 53
> >       - **Applies to bloon** layers ∞ · lasts 6.05s · apply Only If Damaged yes
> >         - **Damage over time** damage 75 · can't damage Purple · every 1.5 · is Fire Based yes
> >       - **Projectile (BlazingSunAreaProjectile)** pierce 8 · can Collision Be Blocked By Map Los yes
> >         - **Lifetime** rounds 1 · lasts 0.1s
> >         - **Applies to bloon** layers ∞ · lasts 12.05s · apply Only If Damaged yes
> >           - **Damage over time** damage 75 · can't damage Purple · every 1.5 · is Fire Based yes

%% col-break:33,b:blue-soft,sb:1,bc:blue %%
**Path 2**

> [!info]- 1 · Eagle Eye · $150
> ![[BTD6 Desperado 0-1-0.png|100]]
> *Desperado can see Camo Bloons.*
> E $130 · H $160 · I $180 · XP 200 · total $450
>
> **Changes**
> - camo ✓
> - new TargetDesperadoFirst: can Prioritise Camo yes
> - new TargetDesperadoLast: can Prioritise Camo yes
> - new TargetDesperadoClose: can Prioritise Camo yes
> - new TargetDesperadoStrong: can Prioritise Camo yes
>
> > [!abstract]- Full stats 0-1-0
> > - **Tower** range 60
> > - **Attack** camo ✓
> >   - **Weapon** cooldown 1.2s
> >     - **Projectile** max pierce 1 · pierce 1
> >       - **Damage** damage 1 · can't damage Lead, Frozen
> >     - **BurstWeaponBehavior** every 0.1 · count 2
> >   - **TargetDesperadoFirst** can Prioritise Camo yes
> >   - **TargetDesperadoLast** can Prioritise Camo yes
> >   - **TargetDesperadoClose** can Prioritise Camo yes
> >   - **TargetDesperadoStrong** can Prioritise Camo yes

> [!info]- 2 · Bullseye · $350
> ![[BTD6 Desperado 0-2-0.png|100]]
> *Shots get a chance to Crit. Chance to Crit goes up when target Bloon is further away.*
> E $300 · H $380 · I $420 · XP 650 · total $800
>
> **Changes**
> - new CritRollWithDistance: damage Multiplier 4 · chance 0.025 · bonus Per Distance 0.0025
>
> > [!abstract]- Full stats 0-2-0
> > - **Tower** range 60
> > - **Attack** camo ✓
> >   - **Weapon** cooldown 1.2s
> >     - **Projectile** max pierce 1 · pierce 1
> >       - **Damage** damage 1 · can't damage Lead, Frozen
> >     - **BurstWeaponBehavior** every 0.1 · count 2
> >     - **CritRollWithDistance** damage Multiplier 4 · chance 0.025 · bonus Per Distance 0.0025
> >   - **TargetDesperadoFirst** can Prioritise Camo yes
> >   - **TargetDesperadoLast** can Prioritise Camo yes
> >   - **TargetDesperadoClose** can Prioritise Camo yes
> >   - **TargetDesperadoStrong** can Prioritise Camo yes

> [!info]- 3 · Deadeye · $3,000
> ![[BTD6 Desperado 0-3-0.png|100]]
> *Take Aim ability: target Monkey gains improved range, accuracy, and Camo detection. Desperado gains a long range rifle to use against distant targets. Rifle shots excel against Fortified targets and can pop Lead Bloons.*
> E $2,550 · H $3,240 · I $3,600 · XP 3,750 · total $3,800
>
> **Changes**
> - range +20 (60→80)
> - range 40
> - draw Range Circle yes
> - fixed Range yes
> - damage +5 (1→6)
> - now pops all types
> - new FilterIfAttackHasTarget: attack Name AttackModel_AttackRifle_
> - new Attack (AttackRifle): camo ✓
> - new Weapon: cooldown 1.59s
> - new LineProjectileEmission: effect At End Rate 0.4 · dont Use Tower Position yes · emit From Target yes · emit From Target Length 24
> - new Projectile: pierce 4
> - new Damage: damage 10 · pops all types
> - new Bonus damage (Fortified): +10 damage vs Fortified
> - new Lifetime: lasts 0.05s
> - new CritRollWithDistance: damage Multiplier 4 · chance 0.025 · bonus Per Distance 0.004
> - new TargetDesperadoFirst: can Prioritise Camo yes
> - new TargetDesperadoLast: can Prioritise Camo yes
> - new TargetDesperadoClose: can Prioritise Camo yes
> - new TargetDesperadoStrong: can Prioritise Camo yes
> - new AttackMinimumRange: minimum Range 40
> - new Ability (Take Aim): cooldown 30s
> - new TakeAim: range Modifier 1.25 · spread Modifier 0.5 · mutator Priority 3
>
> > [!abstract]- Full stats 0-3-0
> > - **Tower** range 80
> > - **Attack** camo ✓ · range 40 · draw Range Circle yes · fixed Range yes
> >   - **Weapon** cooldown 1.2s
> >     - **Projectile** max pierce 1 · pierce 1
> >       - **Damage** damage 6 · pops all types
> >     - **BurstWeaponBehavior** every 0.1 · count 2
> >     - **CritRollWithDistance** damage Multiplier 4 · chance 0.025 · bonus Per Distance 0.0025
> >     - **FilterIfAttackHasTarget** attack Name AttackModel_AttackRifle_
> >   - **TargetDesperadoFirst** can Prioritise Camo yes
> >   - **TargetDesperadoLast** can Prioritise Camo yes
> >   - **TargetDesperadoClose** can Prioritise Camo yes
> >   - **TargetDesperadoStrong** can Prioritise Camo yes
> > - **Attack (AttackRifle)** camo ✓
> >   - **Weapon** cooldown 1.59s
> >     - **LineProjectileEmission** effect At End Rate 0.4 · dont Use Tower Position yes · emit From Target yes · emit From Target Length 24
> >     - **Projectile** pierce 4
> >       - **Damage** damage 10 · pops all types
> >       - **Bonus damage (Fortified)** +10 damage vs Fortified
> >       - **Lifetime** lasts 0.05s
> >     - **CritRollWithDistance** damage Multiplier 4 · chance 0.025 · bonus Per Distance 0.004
> >   - **TargetDesperadoFirst** can Prioritise Camo yes
> >   - **TargetDesperadoLast** can Prioritise Camo yes
> >   - **TargetDesperadoClose** can Prioritise Camo yes
> >   - **TargetDesperadoStrong** can Prioritise Camo yes
> >   - **AttackMinimumRange** minimum Range 40
> > - **Ability (Take Aim)** cooldown 30s
> >   - **TakeAim** range Modifier 1.25 · spread Modifier 0.5 · mutator Priority 3

> [!info]- 4 · Bounty Hunter · $6,000
> ![[BTD6 Desperado 0-4-0.png|100]]
> *Marked to Pop ability: Marks extra Bloons, then proceeds to attack all Marked Bloons. Marked Bloons take more damage and give more cash. All Desperados can target Marked Bloons.*
> E $5,100 · H $6,480 · I $7,200 · XP 18,000 · total $9,800
>
> **Changes**
> - new BountyHunterZone: is Global yes
> - new Bonus damage (Ceramic): +6 damage vs Ceramic
> - TargetDesperadoFirst: can Target Marked yes
> - TargetDesperadoLast: can Target Marked yes
> - TargetDesperadoClose: can Target Marked yes
> - TargetDesperadoStrong: can Target Marked yes
> - LineProjectileEmission: emit From Target Length +12 (24→36)
> - new Bonus damage (Fortified, Ceramic): +10 damage vs Fortified, Ceramic
> - new Ability (TakeAim2): cooldown 30s
> - new TakeAim: range Modifier 1.5 · spread Modifier 0.2 · immunities Granted Purple, Black, White · mutator Priority 4
> - new Attack (AttackMark): camo ✓
> - new Weapon: cooldown 6s
> - new Projectile: max pierce 2 · pierce 2
> - new Applies to bloon: layers 1 · lasts ∞s · dont Remove On Bloon Degrade yes
> - new DesperadoMark: desperado Damage Multiplier 2 · pop Cash Multiplier 2
> - new WeaponRateMin: min 3
> - new FilterMutatedTarget: mutation Ids DesperadoMark
> - new TargetDesperadoFirst: can Target Marked yes · can Prioritise Camo yes
> - new TargetDesperadoLast: can Target Marked yes · can Prioritise Camo yes
> - new TargetDesperadoClose: can Target Marked yes · can Prioritise Camo yes
> - new TargetDesperadoStrong: can Target Marked yes · can Prioritise Camo yes
> - new Ability (Marked To Pop): cooldown 45s
> - new MarkedToPop: marking Time Frames 120 · execution Time Max Frames 60
> - new Attack (MarkingAttack): camo ✓ · range ∞
> - new Weapon: cooldown 0.2s
> - new Projectile: max pierce 1 · pierce 1
> - new Attack (ExecutionAttack): camo ✓ · range ∞
> - new Weapon: cooldown 0.05s
> - new Damage: damage 30 · pops all types
> - new CritRollWithDistance: damage Multiplier 4 · chance 0.025 · bonus Per Distance 0.0025
> - new FilterMutatedTarget: mutation Ids DesperadoMark · inverse yes
> - loses Bonus damage (Fortified)
> - loses Ability (Take Aim)
> - loses TakeAim
>
> > [!abstract]- Full stats 0-4-0
> > - **Tower** range 80
> > - **BountyHunterZone** is Global yes
> > - **Attack** camo ✓ · range 40 · draw Range Circle yes · fixed Range yes
> >   - **Weapon** cooldown 1.2s
> >     - **Projectile** max pierce 1 · pierce 1
> >       - **Damage** damage 6 · pops all types
> >       - **Bonus damage (Ceramic)** +6 damage vs Ceramic
> >     - **BurstWeaponBehavior** every 0.1 · count 2
> >     - **CritRollWithDistance** damage Multiplier 4 · chance 0.025 · bonus Per Distance 0.0025
> >     - **FilterIfAttackHasTarget** attack Name AttackModel_AttackRifle_
> >   - **TargetDesperadoFirst** can Target Marked yes · can Prioritise Camo yes
> >   - **TargetDesperadoLast** can Target Marked yes · can Prioritise Camo yes
> >   - **TargetDesperadoClose** can Target Marked yes · can Prioritise Camo yes
> >   - **TargetDesperadoStrong** can Target Marked yes · can Prioritise Camo yes
> > - **Attack (AttackRifle)** camo ✓
> >   - **Weapon** cooldown 1.59s
> >     - **LineProjectileEmission** effect At End Rate 0.4 · dont Use Tower Position yes · emit From Target yes · emit From Target Length 36
> >     - **Projectile** pierce 4
> >       - **Damage** damage 10 · pops all types
> >       - **Bonus damage (Fortified, Ceramic)** +10 damage vs Fortified, Ceramic
> >       - **Lifetime** lasts 0.05s
> >     - **CritRollWithDistance** damage Multiplier 4 · chance 0.025 · bonus Per Distance 0.004
> >   - **TargetDesperadoFirst** can Target Marked yes · can Prioritise Camo yes
> >   - **TargetDesperadoLast** can Target Marked yes · can Prioritise Camo yes
> >   - **TargetDesperadoClose** can Target Marked yes · can Prioritise Camo yes
> >   - **TargetDesperadoStrong** can Target Marked yes · can Prioritise Camo yes
> >   - **AttackMinimumRange** minimum Range 40
> > - **Ability (TakeAim2)** cooldown 30s
> >   - **TakeAim** range Modifier 1.5 · spread Modifier 0.2 · immunities Granted Purple, Black, White · mutator Priority 4
> > - **Attack (AttackMark)** camo ✓
> >   - **Weapon** cooldown 6s
> >     - **Projectile** max pierce 2 · pierce 2
> >       - **Applies to bloon** layers 1 · lasts ∞s · dont Remove On Bloon Degrade yes
> >         - **DesperadoMark** desperado Damage Multiplier 2 · pop Cash Multiplier 2
> >     - **WeaponRateMin** min 3
> >     - **FilterMutatedTarget** mutation Ids DesperadoMark
> >   - **TargetDesperadoFirst** can Target Marked yes · can Prioritise Camo yes
> >   - **TargetDesperadoLast** can Target Marked yes · can Prioritise Camo yes
> >   - **TargetDesperadoClose** can Target Marked yes · can Prioritise Camo yes
> >   - **TargetDesperadoStrong** can Target Marked yes · can Prioritise Camo yes
> > - **Ability (Marked To Pop)** cooldown 45s
> >   - **MarkedToPop** marking Time Frames 120 · execution Time Max Frames 60
> >     - **Attack (MarkingAttack)** camo ✓ · range ∞
> >       - **Weapon** cooldown 0.2s
> >         - **Projectile** max pierce 1 · pierce 1
> >           - **Applies to bloon** layers 1 · lasts ∞s · dont Remove On Bloon Degrade yes
> >             - **DesperadoMark** desperado Damage Multiplier 2 · pop Cash Multiplier 2
> >         - **FilterMutatedTarget** mutation Ids DesperadoMark
> >       - **TargetDesperadoFirst** can Target Marked yes · can Prioritise Camo yes
> >       - **TargetDesperadoLast** can Target Marked yes · can Prioritise Camo yes
> >       - **TargetDesperadoClose** can Target Marked yes · can Prioritise Camo yes
> >       - **TargetDesperadoStrong** can Target Marked yes · can Prioritise Camo yes
> >     - **Attack (ExecutionAttack)** camo ✓ · range ∞
> >       - **Weapon** cooldown 0.05s
> >         - **Projectile** max pierce 1 · pierce 1
> >           - **Damage** damage 30 · pops all types
> >         - **CritRollWithDistance** damage Multiplier 4 · chance 0.025 · bonus Per Distance 0.0025
> >         - **FilterMutatedTarget** mutation Ids DesperadoMark · inverse yes
> >       - **TargetDesperadoFirst** can Target Marked yes · can Prioritise Camo yes
> >       - **TargetDesperadoLast** can Target Marked yes · can Prioritise Camo yes
> >       - **TargetDesperadoClose** can Target Marked yes · can Prioritise Camo yes
> >       - **TargetDesperadoStrong** can Target Marked yes · can Prioritise Camo yes

> [!info]- 5 · Golden Justice · $42,000
> ![[BTD6 Desperado 0-5-0.png|100]]
> *They say Desperado's longarm can hit clean through an army of Bloons.*
> E $35,700 · H $45,360 · I $50,400 · XP 40,000 · total $51,800
>
> **Changes**
> - damage +18 (6→24)
> - Bonus damage (Ceramic): +24 damage vs Ceramic (was +6)
> - new Projectile (Explosion): pierce 8 · can Collision Be Blocked By Map Los yes
> - new Damage: damage 24 · pops all types
> - new Lifetime: rounds 1 · lasts 0.1s
> - new Bonus damage (Ceramic): +24 damage vs Ceramic
> - new Applies to bloon: layers 1 · lasts ∞s · dont Remove On Bloon Degrade yes
> - new DesperadoMark: desperado Damage Multiplier 2 · pop Cash Multiplier 2
> - CritRollWithDistance: damage Multiplier +4 (4→8)
> - cooldown +100% (1.59→3.18s)
> - LineProjectileEmission: display Length 86.23
> - ~~effect At End Rate 0.4~~
> - ~~emit From Target yes~~
> - ~~emit From Target Length 36~~
> - pierce ∞
> - damage +270 (10→280)
> - Bonus damage (Fortified, Ceramic): +280 damage vs Fortified, Ceramic (was +10)
> - TakeAim: mutator Priority +1 (4→5)
> - cooldown -50% (6→3s)
> - WeaponRateMin: min −2 (3→1)
> - new Ability (Marked To Pop2): cooldown 45s
> - new MarkedToPop: marking Time Frames 120 · execution Time Max Frames 60
> - new Attack (MarkingAttack): camo ✓ · range ∞
> - new Weapon: cooldown 0.2s
> - new Projectile: max pierce 1 · pierce 1
> - new FilterMutatedTarget: mutation Ids DesperadoMark
> - new TargetDesperadoFirst: can Target Marked yes · can Prioritise Camo yes
> - new TargetDesperadoLast: can Target Marked yes · can Prioritise Camo yes
> - new TargetDesperadoClose: can Target Marked yes · can Prioritise Camo yes
> - new TargetDesperadoStrong: can Target Marked yes · can Prioritise Camo yes
> - new Attack (ExecutionAttack): camo ✓ · range ∞
> - new Weapon: cooldown 0.05s
> - new Damage: damage 300 · pops all types
> - new CritRollWithDistance: damage Multiplier 8 · chance 0.025 · bonus Per Distance 0.0025
> - new FilterMutatedTarget: mutation Ids DesperadoMark · inverse yes
> - loses BountyHunterZone
> - loses Ability (Marked To Pop)
> - loses MarkedToPop
> - loses Attack (MarkingAttack)
> - loses Weapon
> - loses Projectile
> - loses Applies to bloon
> - loses DesperadoMark
> - loses FilterMutatedTarget
> - loses TargetDesperadoFirst
> - loses TargetDesperadoLast
> - loses TargetDesperadoClose
> - loses TargetDesperadoStrong
> - loses Attack (ExecutionAttack)
> - loses Damage
> - loses CritRollWithDistance
>
> > [!abstract]- Full stats 0-5-0
> > - **Tower** range 80
> > - **Attack** camo ✓ · range 40 · draw Range Circle yes · fixed Range yes
> >   - **Weapon** cooldown 1.2s
> >     - **Projectile** max pierce 1 · pierce 1
> >       - **Damage** damage 24 · pops all types
> >       - **Bonus damage (Ceramic)** +24 damage vs Ceramic
> >         - **Projectile (Explosion)** pierce 8 · can Collision Be Blocked By Map Los yes
> >           - **Damage** damage 24 · pops all types
> >           - **Lifetime** rounds 1 · lasts 0.1s
> >           - **Bonus damage (Ceramic)** +24 damage vs Ceramic
> >       - **Applies to bloon** layers 1 · lasts ∞s · dont Remove On Bloon Degrade yes
> >         - **DesperadoMark** desperado Damage Multiplier 2 · pop Cash Multiplier 2
> >     - **BurstWeaponBehavior** every 0.1 · count 2
> >     - **CritRollWithDistance** damage Multiplier 8 · chance 0.025 · bonus Per Distance 0.0025
> >     - **FilterIfAttackHasTarget** attack Name AttackModel_AttackRifle_
> >   - **TargetDesperadoFirst** can Target Marked yes · can Prioritise Camo yes
> >   - **TargetDesperadoLast** can Target Marked yes · can Prioritise Camo yes
> >   - **TargetDesperadoClose** can Target Marked yes · can Prioritise Camo yes
> >   - **TargetDesperadoStrong** can Target Marked yes · can Prioritise Camo yes
> > - **Attack (AttackRifle)** camo ✓
> >   - **Weapon** cooldown 3.18s
> >     - **LineProjectileEmission** display Length 86.23 · dont Use Tower Position yes
> >     - **Projectile** pierce ∞
> >       - **Damage** damage 280 · pops all types
> >       - **Bonus damage (Fortified, Ceramic)** +280 damage vs Fortified, Ceramic
> >       - **Lifetime** lasts 0.05s
> >     - **CritRollWithDistance** damage Multiplier 8 · chance 0.025 · bonus Per Distance 0.004
> >   - **TargetDesperadoFirst** can Target Marked yes · can Prioritise Camo yes
> >   - **TargetDesperadoLast** can Target Marked yes · can Prioritise Camo yes
> >   - **TargetDesperadoClose** can Target Marked yes · can Prioritise Camo yes
> >   - **TargetDesperadoStrong** can Target Marked yes · can Prioritise Camo yes
> >   - **AttackMinimumRange** minimum Range 40
> > - **Ability (TakeAim2)** cooldown 30s
> >   - **TakeAim** range Modifier 1.5 · spread Modifier 0.2 · immunities Granted Purple, Black, White · mutator Priority 5
> > - **Attack (AttackMark)** camo ✓
> >   - **Weapon** cooldown 3s
> >     - **Projectile** max pierce 2 · pierce 2
> >       - **Applies to bloon** layers 1 · lasts ∞s · dont Remove On Bloon Degrade yes
> >         - **DesperadoMark** desperado Damage Multiplier 2 · pop Cash Multiplier 2
> >     - **WeaponRateMin** min 1
> >     - **FilterMutatedTarget** mutation Ids DesperadoMark
> >   - **TargetDesperadoFirst** can Target Marked yes · can Prioritise Camo yes
> >   - **TargetDesperadoLast** can Target Marked yes · can Prioritise Camo yes
> >   - **TargetDesperadoClose** can Target Marked yes · can Prioritise Camo yes
> >   - **TargetDesperadoStrong** can Target Marked yes · can Prioritise Camo yes
> > - **Ability (Marked To Pop2)** cooldown 45s
> >   - **MarkedToPop** marking Time Frames 120 · execution Time Max Frames 60
> >     - **Attack (MarkingAttack)** camo ✓ · range ∞
> >       - **Weapon** cooldown 0.2s
> >         - **Projectile** max pierce 1 · pierce 1
> >           - **Applies to bloon** layers 1 · lasts ∞s · dont Remove On Bloon Degrade yes
> >             - **DesperadoMark** desperado Damage Multiplier 2 · pop Cash Multiplier 2
> >         - **FilterMutatedTarget** mutation Ids DesperadoMark
> >       - **TargetDesperadoFirst** can Target Marked yes · can Prioritise Camo yes
> >       - **TargetDesperadoLast** can Target Marked yes · can Prioritise Camo yes
> >       - **TargetDesperadoClose** can Target Marked yes · can Prioritise Camo yes
> >       - **TargetDesperadoStrong** can Target Marked yes · can Prioritise Camo yes
> >     - **Attack (ExecutionAttack)** camo ✓ · range ∞
> >       - **Weapon** cooldown 0.05s
> >         - **Projectile** max pierce 1 · pierce 1
> >           - **Damage** damage 300 · pops all types
> >         - **CritRollWithDistance** damage Multiplier 8 · chance 0.025 · bonus Per Distance 0.0025
> >         - **FilterMutatedTarget** mutation Ids DesperadoMark · inverse yes
> >       - **TargetDesperadoFirst** can Target Marked yes · can Prioritise Camo yes
> >       - **TargetDesperadoLast** can Target Marked yes · can Prioritise Camo yes
> >       - **TargetDesperadoClose** can Target Marked yes · can Prioritise Camo yes
> >       - **TargetDesperadoStrong** can Target Marked yes · can Prioritise Camo yes

%% col-break:33,b:blue-soft,sb:1,bc:blue %%
**Path 3**

> [!info]- 1 · Wanderer · $220
> ![[BTD6 Desperado 0-0-1.png|100]]
> *Wanderers work best with their own. Each weapon gains 5 fire rate buff stacks, but loses one for each non-Wanderer monkey in that weapon's radius.*
> E $190 · H $235 · I $265 · XP 150 · total $520
>
> **Changes**
> - new VagrantWeaponBehavior: no Towers Rate Bonus 0.45 · tower Range Bonus Reduction 0.09 · buff Locs Full Name BuffIconWanderer
>
> > [!abstract]- Full stats 0-0-1
> > - **Tower** range 60
> > - **Attack** camo ✗
> >   - **Weapon** cooldown 1.2s
> >     - **Projectile** max pierce 1 · pierce 1
> >       - **Damage** damage 1 · can't damage Lead, Frozen
> >     - **BurstWeaponBehavior** every 0.1 · count 2
> >     - **VagrantWeaponBehavior** no Towers Rate Bonus 0.45 · tower Range Bonus Reduction 0.09 · buff Locs Full Name BuffIconWanderer

> [!info]- 2 · Nomad · $280
> ![[BTD6 Desperado 0-0-2.png|100]]
> *Attacks faster the more Bloons are in range. When lives are lost gets temporary range and attack speed increase, plus a small amount of cash if a Bloon leaked.*
> E $240 · H $300 · I $335 · XP 600 · total $800
>
> **Changes**
> - new VigilanteTowerBehavior: lose Life Attack Speed Buff 0.6 · lose Life Range Buff 16 · lose Life Buff Duration Frames 900 · lose Life Buff Cooldown Frames 3600 · bloon Leak Value Modifier 2
> - VagrantWeaponBehavior: bloon In Range Attack Speed Buff 0.02
> - VagrantWeaponBehavior: max Bloon Attack Speed Buff 0.5
>
> > [!abstract]- Full stats 0-0-2
> > - **Tower** range 60
> > - **VigilanteTowerBehavior** lose Life Attack Speed Buff 0.6 · lose Life Range Buff 16 · lose Life Buff Duration Frames 900 · lose Life Buff Cooldown Frames 3600 · bloon Leak Value Modifier 2
> > - **Attack** camo ✗
> >   - **Weapon** cooldown 1.2s
> >     - **Projectile** max pierce 1 · pierce 1
> >       - **Damage** damage 1 · can't damage Lead, Frozen
> >     - **BurstWeaponBehavior** every 0.1 · count 2
> >     - **VagrantWeaponBehavior** no Towers Rate Bonus 0.45 · tower Range Bonus Reduction 0.09 · bloon In Range Attack Speed Buff 0.02 · max Bloon Attack Speed Buff 0.5 · buff Locs Full Name BuffIconWanderer

> [!info]- 3 · Enforcer · $2,100
> ![[BTD6 Desperado 0-0-3.png|100]]
> *Uses a shotgun that can knock back Bloons when they get within close range.*
> E $1,785 · H $2,270 · I $2,520 · XP 3,000 · total $2,900
>
> **Changes**
> - damage +5 (1→6)
> - new FilterIfAttackHasTarget: attack Name AttackModel_AttackShotgun_
> - new Attack (AttackShotgun): camo ✗ · range 36 · draw Range Circle yes
> - new Weapon: fire Between Rounds yes · cooldown 1.97s
> - new Emission: spread 35° · count 3 · use Speed Multiplier yes · speed Multiplier Min 0.85 · speed Multiplier Max 1.15 · eject Point Randomness 5
> - new Projectile: pierce 3
> - new Damage: damage 3 · can't damage Lead
> - new Travel: speed 300 · lasts 0.2s
> - new Knockback: lasts 0.2s
> - new VagrantWeaponBehavior: no Towers Rate Bonus 0.45 · tower Range Bonus Reduction 0.09 · bloon In Range Attack Speed Buff 0.02 · max Bloon Attack Speed Buff 0.5 · buff Locs Full Name BuffIconWandererShotgun
> - new BurstWeaponBehavior: every 0.2 · count 2 · always Empty Clip yes
>
> > [!abstract]- Full stats 0-0-3
> > - **Tower** range 60
> > - **VigilanteTowerBehavior** lose Life Attack Speed Buff 0.6 · lose Life Range Buff 16 · lose Life Buff Duration Frames 900 · lose Life Buff Cooldown Frames 3600 · bloon Leak Value Modifier 2
> > - **Attack** camo ✗
> >   - **Weapon** cooldown 1.2s
> >     - **Projectile** max pierce 1 · pierce 1
> >       - **Damage** damage 6 · can't damage Lead, Frozen
> >     - **BurstWeaponBehavior** every 0.1 · count 2
> >     - **VagrantWeaponBehavior** no Towers Rate Bonus 0.45 · tower Range Bonus Reduction 0.09 · bloon In Range Attack Speed Buff 0.02 · max Bloon Attack Speed Buff 0.5 · buff Locs Full Name BuffIconWanderer
> >     - **FilterIfAttackHasTarget** attack Name AttackModel_AttackShotgun_
> > - **Attack (AttackShotgun)** camo ✗ · range 36 · draw Range Circle yes
> >   - **Weapon** fire Between Rounds yes · cooldown 1.97s
> >     - **Emission** spread 35° · count 3 · use Speed Multiplier yes · speed Multiplier Min 0.85 · speed Multiplier Max 1.15 · eject Point Randomness 5
> >     - **Projectile** pierce 3
> >       - **Damage** damage 3 · can't damage Lead
> >       - **Travel** speed 300 · lasts 0.2s
> >       - **Knockback** lasts 0.2s
> >     - **VagrantWeaponBehavior** no Towers Rate Bonus 0.45 · tower Range Bonus Reduction 0.09 · bloon In Range Attack Speed Buff 0.02 · max Bloon Attack Speed Buff 0.5 · buff Locs Full Name BuffIconWandererShotgun
> >     - **BurstWeaponBehavior** every 0.2 · count 2 · always Empty Clip yes

> [!info]- 4 · Avenger · $9,500
> ![[BTD6 Desperado 0-0-4.png|100]]
> *Shotgun hits release shrapnel and can even knock back MOABs. When lives are lost, weaker Bloons only take 1 life each for a short time.*
> E $8,075 · H $10,260 · I $11,400 · XP 14,000 · total $12,400
>
> **Changes**
> - VigilanteTowerBehavior: one Health Highest Bloon Rainbow
> - damage +12 (6→18)
> - new Bonus damage (Ceramic): +18 damage vs Ceramic
> - Knockback: moab Multiplier 1.5
> - new Projectile (Shrapnel): pierce 6
> - new Damage: damage 1 · can't damage Lead, Frozen
> - new Travel: speed 300 · lasts 0.1067s
> - new Emission: spread 120° · count 3 · use Speed Multiplier yes · speed Multiplier Min 0.85 · speed Multiplier Max 1.15 · eject Point Randomness 5
>
> > [!abstract]- Full stats 0-0-4
> > - **Tower** range 60
> > - **VigilanteTowerBehavior** lose Life Attack Speed Buff 0.6 · lose Life Range Buff 16 · lose Life Buff Duration Frames 900 · lose Life Buff Cooldown Frames 3600 · one Health Highest Bloon Rainbow · bloon Leak Value Modifier 2
> > - **Attack** camo ✗
> >   - **Weapon** cooldown 1.2s
> >     - **Projectile** max pierce 1 · pierce 1
> >       - **Damage** damage 18 · can't damage Lead, Frozen
> >       - **Bonus damage (Ceramic)** +18 damage vs Ceramic
> >     - **BurstWeaponBehavior** every 0.1 · count 2
> >     - **VagrantWeaponBehavior** no Towers Rate Bonus 0.45 · tower Range Bonus Reduction 0.09 · bloon In Range Attack Speed Buff 0.02 · max Bloon Attack Speed Buff 0.5 · buff Locs Full Name BuffIconWanderer
> >     - **FilterIfAttackHasTarget** attack Name AttackModel_AttackShotgun_
> > - **Attack (AttackShotgun)** camo ✗ · range 36 · draw Range Circle yes
> >   - **Weapon** fire Between Rounds yes · cooldown 1.97s
> >     - **Emission** spread 35° · count 3 · use Speed Multiplier yes · speed Multiplier Min 0.85 · speed Multiplier Max 1.15 · eject Point Randomness 5
> >     - **Projectile** pierce 3
> >       - **Damage** damage 3 · can't damage Lead
> >       - **Travel** speed 300 · lasts 0.2s
> >       - **Knockback** moab Multiplier 1.5 · lasts 0.2s
> >         - **Projectile (Shrapnel)** pierce 6
> >           - **Damage** damage 1 · can't damage Lead, Frozen
> >           - **Travel** speed 300 · lasts 0.1067s
> >         - **Emission** spread 120° · count 3 · use Speed Multiplier yes · speed Multiplier Min 0.85 · speed Multiplier Max 1.15 · eject Point Randomness 5
> >     - **VagrantWeaponBehavior** no Towers Rate Bonus 0.45 · tower Range Bonus Reduction 0.09 · bloon In Range Attack Speed Buff 0.02 · max Bloon Attack Speed Buff 0.5 · buff Locs Full Name BuffIconWandererShotgun
> >     - **BurstWeaponBehavior** every 0.2 · count 2 · always Empty Clip yes

> [!info]- 5 · The Desert Phantom · $31,000
> ![[BTD6 Desperado 0-0-5.png|100]]
> *They say Desperado hits so hard it's like a mine blast.*
> E $26,350 · H $33,480 · I $37,200 · XP 29,000 · total $43,400
>
> **Changes**
> - cooldown -50% (1.2→0.6s)
> - damage +32 (18→50)
> - Bonus damage (Ceramic): +50 damage vs Ceramic (was +18)
> - damage +7 (3→10)
> - Knockback: moab Multiplier +1.5 (1.5→3)
> - damage +2 (1→3)
> - lifespan +0.1067 (0.1067→0.2133)
> - new Applies to bloon (DesertPhantomFireDot): layers ∞ · lasts 9.05s · cascade Mutators yes · apply Only If Damaged yes
> - new Damage over time: damage 10 · can't damage Purple · every 1.5 · is Fire Based yes
> - new Bonus damage (Ceramic): +10 damage vs Ceramic
> - new Applies to bloon (DesertPhantomFireExplode): layers ∞ · lasts 4.55s · cascade Mutators yes · apply Only If Damaged yes
> - new Projectile (Explosion): max pierce 3 · pierce 3 · can Collision Be Blocked By Map Los yes
> - new Damage: damage 5 · can't damage Purple
> - new Lifetime: rounds 1 · lasts 0.1s
> - new Bonus damage (Ceramic): +15 damage vs Ceramic
> - new Bonus damage (Moabs): +40 damage vs Moabs
>
> > [!abstract]- Full stats 0-0-5
> > - **Tower** range 60
> > - **VigilanteTowerBehavior** lose Life Attack Speed Buff 0.6 · lose Life Range Buff 16 · lose Life Buff Duration Frames 900 · lose Life Buff Cooldown Frames 3600 · one Health Highest Bloon Rainbow · bloon Leak Value Modifier 2
> > - **Attack** camo ✗
> >   - **Weapon** cooldown 0.6s
> >     - **Projectile** max pierce 1 · pierce 1
> >       - **Damage** damage 50 · can't damage Lead, Frozen
> >       - **Bonus damage (Ceramic)** +50 damage vs Ceramic
> >     - **BurstWeaponBehavior** every 0.1 · count 2
> >     - **VagrantWeaponBehavior** no Towers Rate Bonus 0.45 · tower Range Bonus Reduction 0.09 · bloon In Range Attack Speed Buff 0.02 · max Bloon Attack Speed Buff 0.5 · buff Locs Full Name BuffIconWanderer
> >     - **FilterIfAttackHasTarget** attack Name AttackModel_AttackShotgun_
> > - **Attack (AttackShotgun)** camo ✗ · range 36 · draw Range Circle yes
> >   - **Weapon** fire Between Rounds yes · cooldown 1.97s
> >     - **Emission** spread 35° · count 3 · use Speed Multiplier yes · speed Multiplier Min 0.85 · speed Multiplier Max 1.15 · eject Point Randomness 5
> >     - **Projectile** pierce 3
> >       - **Damage** damage 10 · can't damage Lead
> >       - **Travel** speed 300 · lasts 0.2s
> >       - **Knockback** moab Multiplier 3 · lasts 0.2s
> >         - **Projectile (Shrapnel)** pierce 6
> >           - **Damage** damage 3 · can't damage Lead, Frozen
> >           - **Travel** speed 300 · lasts 0.2133s
> >           - **Applies to bloon (DesertPhantomFireDot)** layers ∞ · lasts 9.05s · cascade Mutators yes · apply Only If Damaged yes
> >             - **Damage over time** damage 10 · can't damage Purple · every 1.5 · is Fire Based yes
> >               - **Bonus damage (Ceramic)** +10 damage vs Ceramic
> >           - **Applies to bloon (DesertPhantomFireExplode)** layers ∞ · lasts 4.55s · cascade Mutators yes · apply Only If Damaged yes
> >               - **Projectile (Explosion)** max pierce 3 · pierce 3 · can Collision Be Blocked By Map Los yes
> >                 - **Damage** damage 5 · can't damage Purple
> >                 - **Lifetime** rounds 1 · lasts 0.1s
> >                 - **Bonus damage (Ceramic)** +15 damage vs Ceramic
> >         - **Emission** spread 120° · count 3 · use Speed Multiplier yes · speed Multiplier Min 0.85 · speed Multiplier Max 1.15 · eject Point Randomness 5
> >       - **Bonus damage (Moabs)** +40 damage vs Moabs
> >     - **VagrantWeaponBehavior** no Towers Rate Bonus 0.45 · tower Range Bonus Reduction 0.09 · bloon In Range Attack Speed Buff 0.02 · max Bloon Attack Speed Buff 0.5 · buff Locs Full Name BuffIconWandererShotgun
> >     - **BurstWeaponBehavior** every 0.2 · count 2 · always Empty Clip yes

%% col-end %%

## Crosspaths

What a crosspath adds compared with the same tier without it. The x-2 column includes x-1 (e.g. 5-2-0 vs 5-0-0). Only tiers 1–2 of a second path can be added to tier 3+.

### Path 1 · Quickdraw → Standoff → Big Iron → Twin Sixes → The Blazing Sun

| Tier | + Eagle Eye (x-1-0) | + Bullseye (x-2-0) | + Wanderer (x-0-1) | + Nomad (x-0-2) |
|---|---|---|---|---|
| **1** Quickdraw | camo ✓<br>new TargetDesperadoFirst: can Prioritise Camo yes<br>new TargetDesperadoLast: can Prioritise Camo yes<br>new TargetDesperadoClose: can Prioritise Camo yes<br>new TargetDesperadoStrong: can Prioritise Camo yes | camo ✓<br>new CritRollWithDistance: damage Multiplier 4 · chance 0.025 · bonus Per Distance 0.0025<br>new TargetDesperadoFirst: can Prioritise Camo yes<br>new TargetDesperadoLast: can Prioritise Camo yes<br>new TargetDesperadoClose: can Prioritise Camo yes<br>new TargetDesperadoStrong: can Prioritise Camo yes | new VagrantWeaponBehavior: no Towers Rate Bonus 0.45 · tower Range Bonus Reduction 0.09 · buff Locs Full Name BuffIconWanderer | new VigilanteTowerBehavior: lose Life Attack Speed Buff 0.6 · lose Life Range Buff 16 · lose Life Buff Duration Frames 900 · lose Life Buff Cooldown Frames 3600 · bloon Leak Value Modifier 2<br>new VagrantWeaponBehavior: no Towers Rate Bonus 0.45 · tower Range Bonus Reduction 0.09 · bloon In Range Attack Speed Buff 0.02 · max Bloon Attack Speed Buff 0.5 · buff Locs Full Name BuffIconWanderer |
| **2** Standoff | camo ✓<br>new TargetDesperadoFirst: can Prioritise Camo yes<br>new TargetDesperadoLast: can Prioritise Camo yes<br>new TargetDesperadoClose: can Prioritise Camo yes<br>new TargetDesperadoStrong: can Prioritise Camo yes | camo ✓<br>new CritRollWithDistance: damage Multiplier 4 · chance 0.025 · bonus Per Distance 0.0025<br>new TargetDesperadoFirst: can Prioritise Camo yes<br>new TargetDesperadoLast: can Prioritise Camo yes<br>new TargetDesperadoClose: can Prioritise Camo yes<br>new TargetDesperadoStrong: can Prioritise Camo yes | new VagrantWeaponBehavior: no Towers Rate Bonus 0.45 · tower Range Bonus Reduction 0.09 · buff Locs Full Name BuffIconWanderer | new VigilanteTowerBehavior: lose Life Attack Speed Buff 0.6 · lose Life Range Buff 16 · lose Life Buff Duration Frames 900 · lose Life Buff Cooldown Frames 3600 · bloon Leak Value Modifier 2<br>new VagrantWeaponBehavior: no Towers Rate Bonus 0.45 · tower Range Bonus Reduction 0.09 · bloon In Range Attack Speed Buff 0.02 · max Bloon Attack Speed Buff 0.5 · buff Locs Full Name BuffIconWanderer |
| **3** Big Iron | camo ✓<br>new TargetDesperadoFirst: can Prioritise Camo yes<br>new TargetDesperadoLast: can Prioritise Camo yes<br>new TargetDesperadoClose: can Prioritise Camo yes<br>new TargetDesperadoStrong: can Prioritise Camo yes | camo ✓<br>new CritRollWithDistance: damage Multiplier 4 · chance 0.025 · bonus Per Distance 0.0025<br>new TargetDesperadoFirst: can Prioritise Camo yes<br>new TargetDesperadoLast: can Prioritise Camo yes<br>new TargetDesperadoClose: can Prioritise Camo yes<br>new TargetDesperadoStrong: can Prioritise Camo yes | new VagrantWeaponBehavior: no Towers Rate Bonus 0.45 · tower Range Bonus Reduction 0.09 · buff Locs Full Name BuffIconWanderer | new VigilanteTowerBehavior: lose Life Attack Speed Buff 0.6 · lose Life Range Buff 16 · lose Life Buff Duration Frames 900 · lose Life Buff Cooldown Frames 3600 · bloon Leak Value Modifier 2<br>new VagrantWeaponBehavior: no Towers Rate Bonus 0.45 · tower Range Bonus Reduction 0.09 · bloon In Range Attack Speed Buff 0.02 · max Bloon Attack Speed Buff 0.5 · buff Locs Full Name BuffIconWanderer |
| **4** Twin Sixes | camo ✓<br>new TargetDesperadoFirst: can Prioritise Camo yes<br>new TargetDesperadoLast: can Prioritise Camo yes<br>new TargetDesperadoClose: can Prioritise Camo yes<br>new TargetDesperadoStrong: can Prioritise Camo yes | camo ✓<br>new CritRollWithDistance: damage Multiplier 4 · chance 0.025 · bonus Per Distance 0.0025<br>new TargetDesperadoFirst: can Prioritise Camo yes<br>new TargetDesperadoLast: can Prioritise Camo yes<br>new TargetDesperadoClose: can Prioritise Camo yes<br>new TargetDesperadoStrong: can Prioritise Camo yes | new VagrantWeaponBehavior: no Towers Rate Bonus 0.45 · tower Range Bonus Reduction 0.09 · buff Locs Full Name BuffIconWanderer | new VigilanteTowerBehavior: lose Life Attack Speed Buff 0.6 · lose Life Range Buff 16 · lose Life Buff Duration Frames 900 · lose Life Buff Cooldown Frames 3600 · bloon Leak Value Modifier 2<br>new VagrantWeaponBehavior: no Towers Rate Bonus 0.45 · tower Range Bonus Reduction 0.09 · bloon In Range Attack Speed Buff 0.02 · max Bloon Attack Speed Buff 0.5 · buff Locs Full Name BuffIconWanderer |
| **5** The Blazing Sun | camo ✓<br>new TargetDesperadoFirst: can Prioritise Camo yes<br>new TargetDesperadoLast: can Prioritise Camo yes<br>new TargetDesperadoClose: can Prioritise Camo yes<br>new TargetDesperadoStrong: can Prioritise Camo yes | camo ✓<br>new CritRollWithDistance: damage Multiplier 4 · chance 0.025 · bonus Per Distance 0.0025<br>new TargetDesperadoFirst: can Prioritise Camo yes<br>new TargetDesperadoLast: can Prioritise Camo yes<br>new TargetDesperadoClose: can Prioritise Camo yes<br>new TargetDesperadoStrong: can Prioritise Camo yes | new VagrantWeaponBehavior: no Towers Rate Bonus 0.45 · tower Range Bonus Reduction 0.09 · buff Locs Full Name BuffIconWanderer | new VigilanteTowerBehavior: lose Life Attack Speed Buff 0.6 · lose Life Range Buff 16 · lose Life Buff Duration Frames 900 · lose Life Buff Cooldown Frames 3600 · bloon Leak Value Modifier 2<br>new VagrantWeaponBehavior: no Towers Rate Bonus 0.45 · tower Range Bonus Reduction 0.09 · bloon In Range Attack Speed Buff 0.02 · max Bloon Attack Speed Buff 0.5 · buff Locs Full Name BuffIconWanderer |

### Path 2 · Eagle Eye → Bullseye → Deadeye → Bounty Hunter → Golden Justice

| Tier | + Quickdraw (1-x-0) | + Standoff (2-x-0) | + Wanderer (0-x-1) | + Nomad (0-x-2) |
|---|---|---|---|---|
| **1** Eagle Eye | new BloonDistanceRateBonus: rate Bonus Per Range 0.01 · range Max 50 | new BloonDistanceRateBonus: rate Bonus Per Range 0.01 · range Max 50<br>new Standoff: max Rate Increase 0.6 · rate Decrease Per Bloon 0.1 | new VagrantWeaponBehavior: no Towers Rate Bonus 0.45 · tower Range Bonus Reduction 0.09 · buff Locs Full Name BuffIconWanderer | new VigilanteTowerBehavior: lose Life Attack Speed Buff 0.6 · lose Life Range Buff 16 · lose Life Buff Duration Frames 900 · lose Life Buff Cooldown Frames 3600 · bloon Leak Value Modifier 2<br>new VagrantWeaponBehavior: no Towers Rate Bonus 0.45 · tower Range Bonus Reduction 0.09 · bloon In Range Attack Speed Buff 0.02 · max Bloon Attack Speed Buff 0.5 · buff Locs Full Name BuffIconWanderer |
| **2** Bullseye | new BloonDistanceRateBonus: rate Bonus Per Range 0.01 · range Max 50 | new BloonDistanceRateBonus: rate Bonus Per Range 0.01 · range Max 50<br>new Standoff: max Rate Increase 0.6 · rate Decrease Per Bloon 0.1 | new VagrantWeaponBehavior: no Towers Rate Bonus 0.45 · tower Range Bonus Reduction 0.09 · buff Locs Full Name BuffIconWanderer | new VigilanteTowerBehavior: lose Life Attack Speed Buff 0.6 · lose Life Range Buff 16 · lose Life Buff Duration Frames 900 · lose Life Buff Cooldown Frames 3600 · bloon Leak Value Modifier 2<br>new VagrantWeaponBehavior: no Towers Rate Bonus 0.45 · tower Range Bonus Reduction 0.09 · bloon In Range Attack Speed Buff 0.02 · max Bloon Attack Speed Buff 0.5 · buff Locs Full Name BuffIconWanderer |
| **3** Deadeye | new BloonDistanceRateBonus: rate Bonus Per Range 0.01 · range Max 50 | new BloonDistanceRateBonus: rate Bonus Per Range 0.01 · range Max 50<br>new Standoff: max Rate Increase 0.6 · rate Decrease Per Bloon 0.1 | new VagrantWeaponBehavior: no Towers Rate Bonus 0.45 · tower Range Bonus Reduction 0.09 · buff Locs Full Name BuffIconWanderer<br>new VagrantWeaponBehavior: no Towers Rate Bonus 0.45 · tower Range Bonus Reduction 0.09 · buff Locs Full Name BuffIconWandererRifle | new VigilanteTowerBehavior: lose Life Attack Speed Buff 0.6 · lose Life Range Buff 16 · lose Life Buff Duration Frames 900 · lose Life Buff Cooldown Frames 3600 · bloon Leak Value Modifier 2<br>new VagrantWeaponBehavior: no Towers Rate Bonus 0.45 · tower Range Bonus Reduction 0.09 · bloon In Range Attack Speed Buff 0.02 · max Bloon Attack Speed Buff 0.5 · buff Locs Full Name BuffIconWanderer<br>new VagrantWeaponBehavior: no Towers Rate Bonus 0.45 · tower Range Bonus Reduction 0.09 · bloon In Range Attack Speed Buff 0.02 · max Bloon Attack Speed Buff 0.5 · buff Locs Full Name BuffIconWandererRifle |
| **4** Bounty Hunter | new BloonDistanceRateBonus: rate Bonus Per Range 0.01 · range Max 50 | new BloonDistanceRateBonus: rate Bonus Per Range 0.01 · range Max 50<br>new Standoff: max Rate Increase 0.6 · rate Decrease Per Bloon 0.1 | new VagrantWeaponBehavior: no Towers Rate Bonus 0.45 · tower Range Bonus Reduction 0.09 · buff Locs Full Name BuffIconWanderer<br>new VagrantWeaponBehavior: no Towers Rate Bonus 0.45 · tower Range Bonus Reduction 0.09 · buff Locs Full Name BuffIconWandererRifle<br>new VagrantWeaponBehavior: no Towers Rate Bonus 0.45 · tower Range Bonus Reduction 0.09 | new VigilanteTowerBehavior: lose Life Attack Speed Buff 0.6 · lose Life Range Buff 16 · lose Life Buff Duration Frames 900 · lose Life Buff Cooldown Frames 3600 · bloon Leak Value Modifier 2<br>new VagrantWeaponBehavior: no Towers Rate Bonus 0.45 · tower Range Bonus Reduction 0.09 · bloon In Range Attack Speed Buff 0.02 · max Bloon Attack Speed Buff 0.5 · buff Locs Full Name BuffIconWanderer<br>new VagrantWeaponBehavior: no Towers Rate Bonus 0.45 · tower Range Bonus Reduction 0.09 · bloon In Range Attack Speed Buff 0.02 · max Bloon Attack Speed Buff 0.5 · buff Locs Full Name BuffIconWandererRifle<br>new VagrantWeaponBehavior: no Towers Rate Bonus 0.45 · tower Range Bonus Reduction 0.09 · bloon In Range Attack Speed Buff 0.02 · max Bloon Attack Speed Buff 0.5 |
| **5** Golden Justice | new BloonDistanceRateBonus: rate Bonus Per Range 0.01 · range Max 50 | new BloonDistanceRateBonus: rate Bonus Per Range 0.01 · range Max 50<br>new Standoff: max Rate Increase 0.6 · rate Decrease Per Bloon 0.1 | new VagrantWeaponBehavior: no Towers Rate Bonus 0.45 · tower Range Bonus Reduction 0.09 · buff Locs Full Name BuffIconWanderer<br>new VagrantWeaponBehavior: no Towers Rate Bonus 0.45 · tower Range Bonus Reduction 0.09 · buff Locs Full Name BuffIconWandererRifle<br>new VagrantWeaponBehavior: no Towers Rate Bonus 0.45 · tower Range Bonus Reduction 0.09 | new VigilanteTowerBehavior: lose Life Attack Speed Buff 0.6 · lose Life Range Buff 16 · lose Life Buff Duration Frames 900 · lose Life Buff Cooldown Frames 3600 · bloon Leak Value Modifier 2<br>new VagrantWeaponBehavior: no Towers Rate Bonus 0.45 · tower Range Bonus Reduction 0.09 · bloon In Range Attack Speed Buff 0.02 · max Bloon Attack Speed Buff 0.5 · buff Locs Full Name BuffIconWanderer<br>new VagrantWeaponBehavior: no Towers Rate Bonus 0.45 · tower Range Bonus Reduction 0.09 · bloon In Range Attack Speed Buff 0.02 · max Bloon Attack Speed Buff 0.5 · buff Locs Full Name BuffIconWandererRifle<br>new VagrantWeaponBehavior: no Towers Rate Bonus 0.45 · tower Range Bonus Reduction 0.09 · bloon In Range Attack Speed Buff 0.02 · max Bloon Attack Speed Buff 0.5 |

### Path 3 · Wanderer → Nomad → Enforcer → Avenger → The Desert Phantom

| Tier | + Quickdraw (1-0-x) | + Standoff (2-0-x) | + Eagle Eye (0-1-x) | + Bullseye (0-2-x) |
|---|---|---|---|---|
| **1** Wanderer | new BloonDistanceRateBonus: rate Bonus Per Range 0.01 · range Max 50 | new BloonDistanceRateBonus: rate Bonus Per Range 0.01 · range Max 50<br>new Standoff: max Rate Increase 0.6 · rate Decrease Per Bloon 0.1 | camo ✓<br>new TargetDesperadoFirst: can Prioritise Camo yes<br>new TargetDesperadoLast: can Prioritise Camo yes<br>new TargetDesperadoClose: can Prioritise Camo yes<br>new TargetDesperadoStrong: can Prioritise Camo yes | camo ✓<br>new CritRollWithDistance: damage Multiplier 4 · chance 0.025 · bonus Per Distance 0.0025<br>new TargetDesperadoFirst: can Prioritise Camo yes<br>new TargetDesperadoLast: can Prioritise Camo yes<br>new TargetDesperadoClose: can Prioritise Camo yes<br>new TargetDesperadoStrong: can Prioritise Camo yes |
| **2** Nomad | new BloonDistanceRateBonus: rate Bonus Per Range 0.01 · range Max 50 | new BloonDistanceRateBonus: rate Bonus Per Range 0.01 · range Max 50<br>new Standoff: max Rate Increase 0.6 · rate Decrease Per Bloon 0.1 | camo ✓<br>new TargetDesperadoFirst: can Prioritise Camo yes<br>new TargetDesperadoLast: can Prioritise Camo yes<br>new TargetDesperadoClose: can Prioritise Camo yes<br>new TargetDesperadoStrong: can Prioritise Camo yes | camo ✓<br>new CritRollWithDistance: damage Multiplier 4 · chance 0.025 · bonus Per Distance 0.0025<br>new TargetDesperadoFirst: can Prioritise Camo yes<br>new TargetDesperadoLast: can Prioritise Camo yes<br>new TargetDesperadoClose: can Prioritise Camo yes<br>new TargetDesperadoStrong: can Prioritise Camo yes |
| **3** Enforcer | new BloonDistanceRateBonus: rate Bonus Per Range 0.01 · range Max 50 | new BloonDistanceRateBonus: rate Bonus Per Range 0.01 · range Max 50<br>new Standoff: max Rate Increase 0.6 · rate Decrease Per Bloon 0.1 | camo ✓<br>new TargetDesperadoFirst: can Prioritise Camo yes<br>new TargetDesperadoLast: can Prioritise Camo yes<br>new TargetDesperadoClose: can Prioritise Camo yes<br>new TargetDesperadoStrong: can Prioritise Camo yes<br>Attack (AttackShotgun): camo ✓ | camo ✓<br>new CritRollWithDistance: damage Multiplier 4 · chance 0.025 · bonus Per Distance 0.0025<br>new TargetDesperadoFirst: can Prioritise Camo yes<br>new TargetDesperadoLast: can Prioritise Camo yes<br>new TargetDesperadoClose: can Prioritise Camo yes<br>*… +2 more, see below* |
| **4** Avenger | new BloonDistanceRateBonus: rate Bonus Per Range 0.01 · range Max 50 | new BloonDistanceRateBonus: rate Bonus Per Range 0.01 · range Max 50<br>new Standoff: max Rate Increase 0.6 · rate Decrease Per Bloon 0.1 | camo ✓<br>new TargetDesperadoFirst: can Prioritise Camo yes<br>new TargetDesperadoLast: can Prioritise Camo yes<br>new TargetDesperadoClose: can Prioritise Camo yes<br>new TargetDesperadoStrong: can Prioritise Camo yes<br>*… +2 more, see below* | camo ✓<br>new CritRollWithDistance: damage Multiplier 4 · chance 0.025 · bonus Per Distance 0.0025<br>new TargetDesperadoFirst: can Prioritise Camo yes<br>new TargetDesperadoLast: can Prioritise Camo yes<br>new TargetDesperadoClose: can Prioritise Camo yes<br>*… +3 more, see below* |
| **5** The Desert Phantom | new BloonDistanceRateBonus: rate Bonus Per Range 0.01 · range Max 50<br>new Bonus damage (Ceramic): +10 damage vs Ceramic | new BloonDistanceRateBonus: rate Bonus Per Range 0.01 · range Max 50<br>new Standoff: max Rate Increase 0.6 · rate Decrease Per Bloon 0.1 | camo ✓<br>new TargetDesperadoFirst: can Prioritise Camo yes<br>new TargetDesperadoLast: can Prioritise Camo yes<br>new TargetDesperadoClose: can Prioritise Camo yes<br>new TargetDesperadoStrong: can Prioritise Camo yes<br>Attack (AttackShotgun): camo ✓ | camo ✓<br>new CritRollWithDistance: damage Multiplier 4 · chance 0.025 · bonus Per Distance 0.0025<br>new TargetDesperadoFirst: can Prioritise Camo yes<br>new TargetDesperadoLast: can Prioritise Camo yes<br>new TargetDesperadoClose: can Prioritise Camo yes<br>*… +2 more, see below* |

> [!abstract]- All changes of the long crosspaths · path 3
> **0-2-3** vs 0-0-3
> - camo ✓
> - new CritRollWithDistance: damage Multiplier 4 · chance 0.025 · bonus Per Distance 0.0025
> - new TargetDesperadoFirst: can Prioritise Camo yes
> - new TargetDesperadoLast: can Prioritise Camo yes
> - new TargetDesperadoClose: can Prioritise Camo yes
> - new TargetDesperadoStrong: can Prioritise Camo yes
> - Attack (AttackShotgun): camo ✓
>
> **0-1-4** vs 0-0-4
> - camo ✓
> - new TargetDesperadoFirst: can Prioritise Camo yes
> - new TargetDesperadoLast: can Prioritise Camo yes
> - new TargetDesperadoClose: can Prioritise Camo yes
> - new TargetDesperadoStrong: can Prioritise Camo yes
> - Attack (AttackShotgun): camo ✓
> - new Standoff: max Rate Increase 0.6 · rate Decrease Per Bloon 0.1
>
> **0-2-4** vs 0-0-4
> - camo ✓
> - new CritRollWithDistance: damage Multiplier 4 · chance 0.025 · bonus Per Distance 0.0025
> - new TargetDesperadoFirst: can Prioritise Camo yes
> - new TargetDesperadoLast: can Prioritise Camo yes
> - new TargetDesperadoClose: can Prioritise Camo yes
> - new TargetDesperadoStrong: can Prioritise Camo yes
> - Attack (AttackShotgun): camo ✓
> - new Standoff: max Rate Increase 0.6 · rate Decrease Per Bloon 0.1
>
> **0-2-5** vs 0-0-5
> - camo ✓
> - new CritRollWithDistance: damage Multiplier 4 · chance 0.025 · bonus Per Distance 0.0025
> - new TargetDesperadoFirst: can Prioritise Camo yes
> - new TargetDesperadoLast: can Prioritise Camo yes
> - new TargetDesperadoClose: can Prioritise Camo yes
> - new TargetDesperadoStrong: can Prioritise Camo yes
> - Attack (AttackShotgun): camo ✓
