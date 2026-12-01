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

> [!summary] At a glance
> *No Monkey claims to know the Desperado well, and no rumor matches the accuracy of the iron on that swaggering hip. Attacks in 2 shot bursts.*
> **Cost** **$300** · E $255 · H $325 · I $360 ([[Costs and XP|difficulty prices]])
> **Placed on** land · **Range** 60 · **Damage** 1 · **Pierce** 1 · **Cooldown** 1.2s · **Camo** ✗ · **Can't damage** Lead, Frozen ([[Damage and Immunities|types]])

%% col-start %%
%% col-break:50,b:blue-soft,sb:1,bc:blue %%
**Base stats** (0-0-0)
- **Tower** range 60
- **Attack** camo ✗
  - **Weapon** cooldown 1.2s
    - **Projectile** max pierce 1 · pierce 1
      - **Damage** damage 1 · can't damage Lead, Frozen
    - **BurstWeaponBehavior** every 0.1 · count 2
%% col-break:50,b:green-soft,sb:1,bc:green %%
**Upgrades** (Medium price, cumulative incl. tower)
- **Path 1** Quickdraw $200 → Standoff $200 → Big Iron $1,200 → Twin Sixes $5,800 → The Blazing Sun $16,500
  total for 500: $24,200
- **Path 2** Eagle Eye $150 → Bullseye $350 → Deadeye $3,000 → Bounty Hunter $6,000 → Golden Justice $42,000
  total for 050: $51,800
- **Path 3** Wanderer $220 → Nomad $280 → Enforcer $2,100 → Avenger $9,500 → The Desert Phantom $31,000
  total for 005: $43,400
%% col-end %%

Stats below are each tier on its own path (crosspaths change them further; the game shows those). Values: range in game units, cooldown in seconds between attacks, speed in units/s. Read [[Reading Stat Blocks]] for the terms.

## Path 1

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 1 · Quickdraw**
**$200** · E $170 · H $215 · I $240
Total $500 · XP to unlock 200
*Attacks faster the further Bloons are from Desperado.*
%% col-break:68 %%
**Changes** (100)
- new **Attack › Weapon › BloonDistanceRateBonus**: rate Bonus Per Range 0.01 · range Max 50
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 2 · Standoff**
**$200** · E $170 · H $215 · I $240
Total $700 · XP to unlock 450
*Attacks faster the fewer Bloons are in range.*
%% col-break:68 %%
**Changes** (200)
- new **Attack › Weapon › Standoff**: max Rate Increase 0.6 · rate Decrease Per Bloon 0.1
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 3 · Big Iron**
**$1,200** · E $1,020 · H $1,295 · I $1,440
Total $1,900 · XP to unlock 2,100
*Upgrades pistol to a 6-shot revolver that can pop Lead Bloons. Attacks even faster the fewer Bloons are in range.*
%% col-break:68 %%
**Changes** (300)
- **Attack › Weapon › Projectile › Damage**: damage 1 → damage 2 · ~~can't damage Lead, Frozen~~
- **Attack › Weapon › BurstWeaponBehavior**: count 2 → count 6
- **Attack › Weapon › Standoff**: max Rate Increase 0.6 → max Rate Increase 1.2 · rate Decrease Per Bloon 0.1 → rate Decrease Per Bloon 0.2

> [!abstract]- Full stats at 300
> - **Tower** range 60
> - **Attack** camo ✗
>   - **Weapon** cooldown 1.2s
>     - **Projectile** max pierce 1 · pierce 1
>       - **Damage** damage 2
>     - **BurstWeaponBehavior** every 0.1 · count 6
>     - **BloonDistanceRateBonus** rate Bonus Per Range 0.01 · range Max 50
>     - **Standoff** max Rate Increase 1.2 · rate Decrease Per Bloon 0.2
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 4 · Twin Sixes**
**$5,800** · E $4,930 · H $6,265 · I $6,960
Total $7,700 · XP to unlock 9,500
*Gains twin higher damage revolvers.*
%% col-break:68 %%
**Changes** (400)
- new **Attack › Weapon › Emission**: projectile Count 1 · rotate Projectile With Tower yes · spread Projectiles Across Markers yes
- **Attack › Weapon › Projectile › Damage**: damage 2 → damage 6
- **Attack › Weapon › BurstWeaponBehavior**: every 0.1 → every 0.05 · count 6 → count 12

> [!abstract]- Full stats at 400
> - **Tower** range 60
> - **Attack** camo ✗
>   - **Weapon** cooldown 1.2s
>     - **Emission** projectile Count 1 · rotate Projectile With Tower yes · spread Projectiles Across Markers yes
>     - **Projectile** max pierce 1 · pierce 1
>       - **Damage** damage 6
>     - **BurstWeaponBehavior** every 0.05 · count 12
>     - **BloonDistanceRateBonus** rate Bonus Per Range 0.01 · range Max 50
>     - **Standoff** max Rate Increase 1.2 · rate Decrease Per Bloon 0.2
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 5 · The Blazing Sun**
**$16,500** · E $14,025 · H $17,820 · I $19,800
Total $24,200 · XP to unlock 29,000
*They say Desperado shoots so fast them revolvers catch alight.*
%% col-break:68 %%
**Changes** (500)
- **Attack › Weapon**: cooldown 1.2s → cooldown 0.3s
- **Attack › Weapon › Projectile › Damage**: damage 6 → damage 20
- new **Attack › Weapon › Projectile › Bonus damage (Ceramic)**: +40 damage vs Ceramic
- new **Attack › Weapon › TheBlazingSun**: max Stacks 75 · stacks To Burn 50 · attack Speed Per Stack -0.01 · debuff Expires After Frames 53
- new **Attack › Weapon › TheBlazingSun › Applies to bloon**: layers ∞ · lasts 6.05s · apply Only If Damaged yes
- new **Attack › Weapon › TheBlazingSun › Applies to bloon › Damage over time**: damage 75 · can't damage Purple · every 1.5 · is Fire Based yes
- new **Attack › Weapon › TheBlazingSun › Projectile (BlazingSunAreaProjectile)**: pierce 8 · can Collision Be Blocked By Map Los yes
- new **Attack › Weapon › TheBlazingSun › Projectile (BlazingSunAreaProjectile) › Lifetime**: rounds 1 · lasts 0.1s
- new **Attack › Weapon › TheBlazingSun › Projectile (BlazingSunAreaProjectile) › Applies to bloon**: layers ∞ · lasts 12.05s · apply Only If Damaged yes
- new **Attack › Weapon › TheBlazingSun › Projectile (BlazingSunAreaProjectile) › Applies to bloon › Damage over time**: damage 75 · can't damage Purple · every 1.5 · is Fire Based yes

> [!abstract]- Full stats at 500
> - **Tower** range 60
> - **Attack** camo ✗
>   - **Weapon** cooldown 0.3s
>     - **Emission** projectile Count 1 · rotate Projectile With Tower yes · spread Projectiles Across Markers yes
>     - **Projectile** max pierce 1 · pierce 1
>       - **Damage** damage 20
>       - **Bonus damage (Ceramic)** +40 damage vs Ceramic
>     - **BurstWeaponBehavior** every 0.05 · count 12
>     - **BloonDistanceRateBonus** rate Bonus Per Range 0.01 · range Max 50
>     - **Standoff** max Rate Increase 1.2 · rate Decrease Per Bloon 0.2
>     - **TheBlazingSun** max Stacks 75 · stacks To Burn 50 · attack Speed Per Stack -0.01 · debuff Expires After Frames 53
>       - **Applies to bloon** layers ∞ · lasts 6.05s · apply Only If Damaged yes
>         - **Damage over time** damage 75 · can't damage Purple · every 1.5 · is Fire Based yes
>       - **Projectile (BlazingSunAreaProjectile)** pierce 8 · can Collision Be Blocked By Map Los yes
>         - **Lifetime** rounds 1 · lasts 0.1s
>         - **Applies to bloon** layers ∞ · lasts 12.05s · apply Only If Damaged yes
>           - **Damage over time** damage 75 · can't damage Purple · every 1.5 · is Fire Based yes
%% col-end %%

## Path 2

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 1 · Eagle Eye**
**$150** · E $130 · H $160 · I $180
Total $450 · XP to unlock 200
*Desperado can see Camo Bloons.*
%% col-break:68 %%
**Changes** (010)
- **Attack**: camo ✗ → camo ✓
- new **Attack › TargetDesperadoFirst**: can Prioritise Camo yes
- new **Attack › TargetDesperadoLast**: can Prioritise Camo yes
- new **Attack › TargetDesperadoClose**: can Prioritise Camo yes
- new **Attack › TargetDesperadoStrong**: can Prioritise Camo yes
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 2 · Bullseye**
**$350** · E $300 · H $380 · I $420
Total $800 · XP to unlock 650
*Shots get a chance to Crit. Chance to Crit goes up when target Bloon is further away.*
%% col-break:68 %%
**Changes** (020)
- new **Attack › Weapon › CritRollWithDistance**: damage Multiplier 4 · chance 0.025 · bonus Per Distance 0.0025
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 3 · Deadeye**
**$3,000** · E $2,550 · H $3,240 · I $3,600
Total $3,800 · XP to unlock 3,750
*Take Aim ability: target Monkey gains improved range, accuracy, and Camo detection. Desperado gains a long range rifle to use against distant targets. Rifle shots excel against Fortified targets and can pop Lead Bloons.*
%% col-break:68 %%
**Changes** (030)
- **Tower**: range 60 → range 80
- **Attack**: range 40 · draw Range Circle yes · fixed Range yes
- **Attack › Weapon › Projectile › Damage**: damage 1 → damage 6 · ~~can't damage Lead, Frozen~~
- new **Attack › Filter › FilterIfAttackHasTarget**: attack Name AttackModel_AttackRifle_
- new **Attack (AttackRifle)**: camo ✓
- new **Attack (AttackRifle) › Weapon**: cooldown 1.59s
- new **Attack (AttackRifle) › Weapon › LineProjectileEmission**: effect At End Rate 0.4 · dont Use Tower Position yes · emit From Target yes · emit From Target Length 24
- new **Attack (AttackRifle) › Weapon › Projectile**: pierce 4
- new **Attack (AttackRifle) › Weapon › Projectile › Damage**: damage 10
- new **Attack (AttackRifle) › Weapon › Projectile › Bonus damage (Fortified)**: +10 damage vs Fortified
- new **Attack (AttackRifle) › Weapon › Projectile › Lifetime**: lasts 0.05s
- new **Attack (AttackRifle) › Weapon › CritRollWithDistance**: damage Multiplier 4 · chance 0.025 · bonus Per Distance 0.004
- new **Attack (AttackRifle) › TargetDesperadoFirst**: can Prioritise Camo yes
- new **Attack (AttackRifle) › TargetDesperadoLast**: can Prioritise Camo yes
- new **Attack (AttackRifle) › TargetDesperadoClose**: can Prioritise Camo yes
- new **Attack (AttackRifle) › TargetDesperadoStrong**: can Prioritise Camo yes
- new **Attack (AttackRifle) › AttackMinimumRange**: minimum Range 40
- new **Ability (Take Aim)**: cooldown 30s
- new **Ability (Take Aim) › TakeAim**: range Modifier 1.25 · spread Modifier 0.5 · mutator Priority 3

> [!abstract]- Full stats at 030
> - **Tower** range 80
> - **Attack** camo ✓ · range 40 · draw Range Circle yes · fixed Range yes
>   - **Weapon** cooldown 1.2s
>     - **Projectile** max pierce 1 · pierce 1
>       - **Damage** damage 6
>     - **BurstWeaponBehavior** every 0.1 · count 2
>     - **CritRollWithDistance** damage Multiplier 4 · chance 0.025 · bonus Per Distance 0.0025
>     - **FilterIfAttackHasTarget** attack Name AttackModel_AttackRifle_
>   - **TargetDesperadoFirst** can Prioritise Camo yes
>   - **TargetDesperadoLast** can Prioritise Camo yes
>   - **TargetDesperadoClose** can Prioritise Camo yes
>   - **TargetDesperadoStrong** can Prioritise Camo yes
> - **Attack (AttackRifle)** camo ✓
>   - **Weapon** cooldown 1.59s
>     - **LineProjectileEmission** effect At End Rate 0.4 · dont Use Tower Position yes · emit From Target yes · emit From Target Length 24
>     - **Projectile** pierce 4
>       - **Damage** damage 10
>       - **Bonus damage (Fortified)** +10 damage vs Fortified
>       - **Lifetime** lasts 0.05s
>     - **CritRollWithDistance** damage Multiplier 4 · chance 0.025 · bonus Per Distance 0.004
>   - **TargetDesperadoFirst** can Prioritise Camo yes
>   - **TargetDesperadoLast** can Prioritise Camo yes
>   - **TargetDesperadoClose** can Prioritise Camo yes
>   - **TargetDesperadoStrong** can Prioritise Camo yes
>   - **AttackMinimumRange** minimum Range 40
> - **Ability (Take Aim)** cooldown 30s
>   - **TakeAim** range Modifier 1.25 · spread Modifier 0.5 · mutator Priority 3
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 4 · Bounty Hunter**
**$6,000** · E $5,100 · H $6,480 · I $7,200
Total $9,800 · XP to unlock 18,000
*Marked to Pop ability: Marks extra Bloons, then proceeds to attack all Marked Bloons. Marked Bloons take more damage and give more cash. All Desperados can target Marked Bloons.*
%% col-break:68 %%
**Changes** (040)
- new **BountyHunterZone**: is Global yes
- new **Attack › Weapon › Projectile › Bonus damage (Ceramic)**: +6 damage vs Ceramic
- **Attack › TargetDesperadoFirst**: can Target Marked yes
- **Attack › TargetDesperadoLast**: can Target Marked yes
- **Attack › TargetDesperadoClose**: can Target Marked yes
- **Attack › TargetDesperadoStrong**: can Target Marked yes
- **Attack (AttackRifle) › Weapon › LineProjectileEmission**: emit From Target Length 24 → emit From Target Length 36
- new **Attack (AttackRifle) › Weapon › Projectile › Bonus damage (Fortified, Ceramic)**: +10 damage vs Fortified, Ceramic
- **Attack (AttackRifle) › TargetDesperadoFirst**: can Target Marked yes
- **Attack (AttackRifle) › TargetDesperadoLast**: can Target Marked yes
- **Attack (AttackRifle) › TargetDesperadoClose**: can Target Marked yes
- **Attack (AttackRifle) › TargetDesperadoStrong**: can Target Marked yes
- new **Ability (TakeAim2)**: cooldown 30s
- new **Ability (TakeAim2) › TakeAim**: range Modifier 1.5 · spread Modifier 0.2 · immunities Granted Purple, Black, White · mutator Priority 4
- new **Attack (AttackMark)**: camo ✓
- new **Attack (AttackMark) › Weapon**: cooldown 6s
- new **Attack (AttackMark) › Weapon › Projectile**: max pierce 2 · pierce 2
- new **Attack (AttackMark) › Weapon › Projectile › Applies to bloon**: layers 1 · lasts ∞s · dont Remove On Bloon Degrade yes
- new **Attack (AttackMark) › Weapon › Projectile › Applies to bloon › DesperadoMark**: desperado Damage Multiplier 2 · pop Cash Multiplier 2
- new **Attack (AttackMark) › Weapon › WeaponRateMin**: min 3
- new **Attack (AttackMark) › Filter › FilterMutatedTarget**: mutation Ids DesperadoMark
- new **Attack (AttackMark) › TargetDesperadoFirst**: can Target Marked yes · can Prioritise Camo yes
- new **Attack (AttackMark) › TargetDesperadoLast**: can Target Marked yes · can Prioritise Camo yes
- new **Attack (AttackMark) › TargetDesperadoClose**: can Target Marked yes · can Prioritise Camo yes
- new **Attack (AttackMark) › TargetDesperadoStrong**: can Target Marked yes · can Prioritise Camo yes
- new **Ability (Marked To Pop)**: cooldown 45s
- new **Ability (Marked To Pop) › MarkedToPop**: marking Time Frames 120 · execution Time Max Frames 60
- new **Ability (Marked To Pop) › MarkedToPop › Attack (MarkingAttack)**: camo ✓ · range ∞
- new **Ability (Marked To Pop) › MarkedToPop › Attack (MarkingAttack) › Weapon**: cooldown 0.2s
- new **Ability (Marked To Pop) › MarkedToPop › Attack (MarkingAttack) › Weapon › Projectile**: max pierce 1 · pierce 1
- new **Ability (Marked To Pop) › MarkedToPop › Attack (MarkingAttack) › Weapon › Projectile › Applies to bloon**: layers 1 · lasts ∞s · dont Remove On Bloon Degrade yes
- new **Ability (Marked To Pop) › MarkedToPop › Attack (MarkingAttack) › Weapon › Projectile › Applies to bloon › DesperadoMark**: desperado Damage Multiplier 2 · pop Cash Multiplier 2
- new **Ability (Marked To Pop) › MarkedToPop › Attack (MarkingAttack) › Filter › FilterMutatedTarget**: mutation Ids DesperadoMark
- new **Ability (Marked To Pop) › MarkedToPop › Attack (MarkingAttack) › TargetDesperadoFirst**: can Target Marked yes · can Prioritise Camo yes
- new **Ability (Marked To Pop) › MarkedToPop › Attack (MarkingAttack) › TargetDesperadoLast**: can Target Marked yes · can Prioritise Camo yes
- new **Ability (Marked To Pop) › MarkedToPop › Attack (MarkingAttack) › TargetDesperadoClose**: can Target Marked yes · can Prioritise Camo yes
- new **Ability (Marked To Pop) › MarkedToPop › Attack (MarkingAttack) › TargetDesperadoStrong**: can Target Marked yes · can Prioritise Camo yes
- new **Ability (Marked To Pop) › MarkedToPop › Attack (ExecutionAttack)**: camo ✓ · range ∞
- new **Ability (Marked To Pop) › MarkedToPop › Attack (ExecutionAttack) › Weapon**: cooldown 0.05s
- new **Ability (Marked To Pop) › MarkedToPop › Attack (ExecutionAttack) › Weapon › Projectile**: max pierce 1 · pierce 1
- new **Ability (Marked To Pop) › MarkedToPop › Attack (ExecutionAttack) › Weapon › Projectile › Damage**: damage 30
- new **Ability (Marked To Pop) › MarkedToPop › Attack (ExecutionAttack) › Weapon › CritRollWithDistance**: damage Multiplier 4 · chance 0.025 · bonus Per Distance 0.0025
- new **Ability (Marked To Pop) › MarkedToPop › Attack (ExecutionAttack) › Filter › FilterMutatedTarget**: mutation Ids DesperadoMark · inverse yes
- new **Ability (Marked To Pop) › MarkedToPop › Attack (ExecutionAttack) › TargetDesperadoFirst**: can Target Marked yes · can Prioritise Camo yes
- new **Ability (Marked To Pop) › MarkedToPop › Attack (ExecutionAttack) › TargetDesperadoLast**: can Target Marked yes · can Prioritise Camo yes
- new **Ability (Marked To Pop) › MarkedToPop › Attack (ExecutionAttack) › TargetDesperadoClose**: can Target Marked yes · can Prioritise Camo yes
- new **Ability (Marked To Pop) › MarkedToPop › Attack (ExecutionAttack) › TargetDesperadoStrong**: can Target Marked yes · can Prioritise Camo yes
- removed **Attack (AttackRifle) › Weapon › Projectile › Bonus damage (Fortified)**
- removed **Ability (Take Aim)**
- removed **Ability (Take Aim) › TakeAim**

> [!abstract]- Full stats at 040
> - **Tower** range 80
> - **BountyHunterZone** is Global yes
> - **Attack** camo ✓ · range 40 · draw Range Circle yes · fixed Range yes
>   - **Weapon** cooldown 1.2s
>     - **Projectile** max pierce 1 · pierce 1
>       - **Damage** damage 6
>       - **Bonus damage (Ceramic)** +6 damage vs Ceramic
>     - **BurstWeaponBehavior** every 0.1 · count 2
>     - **CritRollWithDistance** damage Multiplier 4 · chance 0.025 · bonus Per Distance 0.0025
>     - **FilterIfAttackHasTarget** attack Name AttackModel_AttackRifle_
>   - **TargetDesperadoFirst** can Target Marked yes · can Prioritise Camo yes
>   - **TargetDesperadoLast** can Target Marked yes · can Prioritise Camo yes
>   - **TargetDesperadoClose** can Target Marked yes · can Prioritise Camo yes
>   - **TargetDesperadoStrong** can Target Marked yes · can Prioritise Camo yes
> - **Attack (AttackRifle)** camo ✓
>   - **Weapon** cooldown 1.59s
>     - **LineProjectileEmission** effect At End Rate 0.4 · dont Use Tower Position yes · emit From Target yes · emit From Target Length 36
>     - **Projectile** pierce 4
>       - **Damage** damage 10
>       - **Bonus damage (Fortified, Ceramic)** +10 damage vs Fortified, Ceramic
>       - **Lifetime** lasts 0.05s
>     - **CritRollWithDistance** damage Multiplier 4 · chance 0.025 · bonus Per Distance 0.004
>   - **TargetDesperadoFirst** can Target Marked yes · can Prioritise Camo yes
>   - **TargetDesperadoLast** can Target Marked yes · can Prioritise Camo yes
>   - **TargetDesperadoClose** can Target Marked yes · can Prioritise Camo yes
>   - **TargetDesperadoStrong** can Target Marked yes · can Prioritise Camo yes
>   - **AttackMinimumRange** minimum Range 40
> - **Ability (TakeAim2)** cooldown 30s
>   - **TakeAim** range Modifier 1.5 · spread Modifier 0.2 · immunities Granted Purple, Black, White · mutator Priority 4
> - **Attack (AttackMark)** camo ✓
>   - **Weapon** cooldown 6s
>     - **Projectile** max pierce 2 · pierce 2
>       - **Applies to bloon** layers 1 · lasts ∞s · dont Remove On Bloon Degrade yes
>         - **DesperadoMark** desperado Damage Multiplier 2 · pop Cash Multiplier 2
>     - **WeaponRateMin** min 3
>     - **FilterMutatedTarget** mutation Ids DesperadoMark
>   - **TargetDesperadoFirst** can Target Marked yes · can Prioritise Camo yes
>   - **TargetDesperadoLast** can Target Marked yes · can Prioritise Camo yes
>   - **TargetDesperadoClose** can Target Marked yes · can Prioritise Camo yes
>   - **TargetDesperadoStrong** can Target Marked yes · can Prioritise Camo yes
> - **Ability (Marked To Pop)** cooldown 45s
>   - **MarkedToPop** marking Time Frames 120 · execution Time Max Frames 60
>     - **Attack (MarkingAttack)** camo ✓ · range ∞
>       - **Weapon** cooldown 0.2s
>         - **Projectile** max pierce 1 · pierce 1
>           - **Applies to bloon** layers 1 · lasts ∞s · dont Remove On Bloon Degrade yes
>             - **DesperadoMark** desperado Damage Multiplier 2 · pop Cash Multiplier 2
>         - **FilterMutatedTarget** mutation Ids DesperadoMark
>       - **TargetDesperadoFirst** can Target Marked yes · can Prioritise Camo yes
>       - **TargetDesperadoLast** can Target Marked yes · can Prioritise Camo yes
>       - **TargetDesperadoClose** can Target Marked yes · can Prioritise Camo yes
>       - **TargetDesperadoStrong** can Target Marked yes · can Prioritise Camo yes
>     - **Attack (ExecutionAttack)** camo ✓ · range ∞
>       - **Weapon** cooldown 0.05s
>         - **Projectile** max pierce 1 · pierce 1
>           - **Damage** damage 30
>         - **CritRollWithDistance** damage Multiplier 4 · chance 0.025 · bonus Per Distance 0.0025
>         - **FilterMutatedTarget** mutation Ids DesperadoMark · inverse yes
>       - **TargetDesperadoFirst** can Target Marked yes · can Prioritise Camo yes
>       - **TargetDesperadoLast** can Target Marked yes · can Prioritise Camo yes
>       - **TargetDesperadoClose** can Target Marked yes · can Prioritise Camo yes
>       - **TargetDesperadoStrong** can Target Marked yes · can Prioritise Camo yes
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 5 · Golden Justice**
**$42,000** · E $35,700 · H $45,360 · I $50,400
Total $51,800 · XP to unlock 40,000
*They say Desperado's longarm can hit clean through an army of Bloons.*
%% col-break:68 %%
**Changes** (050)
- **Attack › Weapon › Projectile › Damage**: damage 6 → damage 24
- **Attack › Weapon › Projectile › Bonus damage (Ceramic)**: +6 damage vs Ceramic → +24 damage vs Ceramic
- new **Attack › Weapon › Projectile › On hit › Projectile (Explosion)**: pierce 8 · can Collision Be Blocked By Map Los yes
- new **Attack › Weapon › Projectile › On hit › Projectile (Explosion) › Damage**: damage 24
- new **Attack › Weapon › Projectile › On hit › Projectile (Explosion) › Lifetime**: rounds 1 · lasts 0.1s
- new **Attack › Weapon › Projectile › On hit › Projectile (Explosion) › Bonus damage (Ceramic)**: +24 damage vs Ceramic
- new **Attack › Weapon › Projectile › Applies to bloon**: layers 1 · lasts ∞s · dont Remove On Bloon Degrade yes
- new **Attack › Weapon › Projectile › Applies to bloon › DesperadoMark**: desperado Damage Multiplier 2 · pop Cash Multiplier 2
- **Attack › Weapon › CritRollWithDistance**: damage Multiplier 4 → damage Multiplier 8
- **Attack (AttackRifle) › Weapon**: cooldown 1.59s → cooldown 3.18s
- **Attack (AttackRifle) › Weapon › LineProjectileEmission**: display Length 86.23 · ~~effect At End Rate 0.4~~ · ~~emit From Target yes~~ · ~~emit From Target Length 36~~
- **Attack (AttackRifle) › Weapon › Projectile**: pierce 4 → pierce ∞
- **Attack (AttackRifle) › Weapon › Projectile › Damage**: damage 10 → damage 280
- **Attack (AttackRifle) › Weapon › Projectile › Bonus damage (Fortified, Ceramic)**: +10 damage vs Fortified, Ceramic → +280 damage vs Fortified, Ceramic
- **Attack (AttackRifle) › Weapon › CritRollWithDistance**: damage Multiplier 4 → damage Multiplier 8
- **Ability (TakeAim2) › TakeAim**: mutator Priority 4 → mutator Priority 5
- **Attack (AttackMark) › Weapon**: cooldown 6s → cooldown 3s
- **Attack (AttackMark) › Weapon › WeaponRateMin**: min 3 → min 1
- new **Ability (Marked To Pop2)**: cooldown 45s
- new **Ability (Marked To Pop2) › MarkedToPop**: marking Time Frames 120 · execution Time Max Frames 60
- new **Ability (Marked To Pop2) › MarkedToPop › Attack (MarkingAttack)**: camo ✓ · range ∞
- new **Ability (Marked To Pop2) › MarkedToPop › Attack (MarkingAttack) › Weapon**: cooldown 0.2s
- new **Ability (Marked To Pop2) › MarkedToPop › Attack (MarkingAttack) › Weapon › Projectile**: max pierce 1 · pierce 1
- new **Ability (Marked To Pop2) › MarkedToPop › Attack (MarkingAttack) › Weapon › Projectile › Applies to bloon**: layers 1 · lasts ∞s · dont Remove On Bloon Degrade yes
- new **Ability (Marked To Pop2) › MarkedToPop › Attack (MarkingAttack) › Weapon › Projectile › Applies to bloon › DesperadoMark**: desperado Damage Multiplier 2 · pop Cash Multiplier 2
- new **Ability (Marked To Pop2) › MarkedToPop › Attack (MarkingAttack) › Filter › FilterMutatedTarget**: mutation Ids DesperadoMark
- new **Ability (Marked To Pop2) › MarkedToPop › Attack (MarkingAttack) › TargetDesperadoFirst**: can Target Marked yes · can Prioritise Camo yes
- new **Ability (Marked To Pop2) › MarkedToPop › Attack (MarkingAttack) › TargetDesperadoLast**: can Target Marked yes · can Prioritise Camo yes
- new **Ability (Marked To Pop2) › MarkedToPop › Attack (MarkingAttack) › TargetDesperadoClose**: can Target Marked yes · can Prioritise Camo yes
- new **Ability (Marked To Pop2) › MarkedToPop › Attack (MarkingAttack) › TargetDesperadoStrong**: can Target Marked yes · can Prioritise Camo yes
- new **Ability (Marked To Pop2) › MarkedToPop › Attack (ExecutionAttack)**: camo ✓ · range ∞
- new **Ability (Marked To Pop2) › MarkedToPop › Attack (ExecutionAttack) › Weapon**: cooldown 0.05s
- new **Ability (Marked To Pop2) › MarkedToPop › Attack (ExecutionAttack) › Weapon › Projectile**: max pierce 1 · pierce 1
- new **Ability (Marked To Pop2) › MarkedToPop › Attack (ExecutionAttack) › Weapon › Projectile › Damage**: damage 300
- new **Ability (Marked To Pop2) › MarkedToPop › Attack (ExecutionAttack) › Weapon › CritRollWithDistance**: damage Multiplier 8 · chance 0.025 · bonus Per Distance 0.0025
- new **Ability (Marked To Pop2) › MarkedToPop › Attack (ExecutionAttack) › Filter › FilterMutatedTarget**: mutation Ids DesperadoMark · inverse yes
- new **Ability (Marked To Pop2) › MarkedToPop › Attack (ExecutionAttack) › TargetDesperadoFirst**: can Target Marked yes · can Prioritise Camo yes
- new **Ability (Marked To Pop2) › MarkedToPop › Attack (ExecutionAttack) › TargetDesperadoLast**: can Target Marked yes · can Prioritise Camo yes
- new **Ability (Marked To Pop2) › MarkedToPop › Attack (ExecutionAttack) › TargetDesperadoClose**: can Target Marked yes · can Prioritise Camo yes
- new **Ability (Marked To Pop2) › MarkedToPop › Attack (ExecutionAttack) › TargetDesperadoStrong**: can Target Marked yes · can Prioritise Camo yes
- removed **BountyHunterZone**
- removed **Ability (Marked To Pop)**
- removed **Ability (Marked To Pop) › MarkedToPop**
- removed **Ability (Marked To Pop) › MarkedToPop › Attack (MarkingAttack)**
- removed **Ability (Marked To Pop) › MarkedToPop › Attack (MarkingAttack) › Weapon**
- removed **Ability (Marked To Pop) › MarkedToPop › Attack (MarkingAttack) › Weapon › Projectile**
- removed **Ability (Marked To Pop) › MarkedToPop › Attack (MarkingAttack) › Weapon › Projectile › Applies to bloon**
- removed **Ability (Marked To Pop) › MarkedToPop › Attack (MarkingAttack) › Weapon › Projectile › Applies to bloon › DesperadoMark**
- removed **Ability (Marked To Pop) › MarkedToPop › Attack (MarkingAttack) › Filter › FilterMutatedTarget**
- removed **Ability (Marked To Pop) › MarkedToPop › Attack (MarkingAttack) › TargetDesperadoFirst**
- removed **Ability (Marked To Pop) › MarkedToPop › Attack (MarkingAttack) › TargetDesperadoLast**
- removed **Ability (Marked To Pop) › MarkedToPop › Attack (MarkingAttack) › TargetDesperadoClose**
- removed **Ability (Marked To Pop) › MarkedToPop › Attack (MarkingAttack) › TargetDesperadoStrong**
- removed **Ability (Marked To Pop) › MarkedToPop › Attack (ExecutionAttack)**
- removed **Ability (Marked To Pop) › MarkedToPop › Attack (ExecutionAttack) › Weapon**
- removed **Ability (Marked To Pop) › MarkedToPop › Attack (ExecutionAttack) › Weapon › Projectile**
- removed **Ability (Marked To Pop) › MarkedToPop › Attack (ExecutionAttack) › Weapon › Projectile › Damage**
- removed **Ability (Marked To Pop) › MarkedToPop › Attack (ExecutionAttack) › Weapon › CritRollWithDistance**
- removed **Ability (Marked To Pop) › MarkedToPop › Attack (ExecutionAttack) › Filter › FilterMutatedTarget**
- removed **Ability (Marked To Pop) › MarkedToPop › Attack (ExecutionAttack) › TargetDesperadoFirst**
- removed **Ability (Marked To Pop) › MarkedToPop › Attack (ExecutionAttack) › TargetDesperadoLast**
- removed **Ability (Marked To Pop) › MarkedToPop › Attack (ExecutionAttack) › TargetDesperadoClose**
- removed **Ability (Marked To Pop) › MarkedToPop › Attack (ExecutionAttack) › TargetDesperadoStrong**

> [!abstract]- Full stats at 050
> - **Tower** range 80
> - **Attack** camo ✓ · range 40 · draw Range Circle yes · fixed Range yes
>   - **Weapon** cooldown 1.2s
>     - **Projectile** max pierce 1 · pierce 1
>       - **Damage** damage 24
>       - **Bonus damage (Ceramic)** +24 damage vs Ceramic
>         - **Projectile (Explosion)** pierce 8 · can Collision Be Blocked By Map Los yes
>           - **Damage** damage 24
>           - **Lifetime** rounds 1 · lasts 0.1s
>           - **Bonus damage (Ceramic)** +24 damage vs Ceramic
>       - **Applies to bloon** layers 1 · lasts ∞s · dont Remove On Bloon Degrade yes
>         - **DesperadoMark** desperado Damage Multiplier 2 · pop Cash Multiplier 2
>     - **BurstWeaponBehavior** every 0.1 · count 2
>     - **CritRollWithDistance** damage Multiplier 8 · chance 0.025 · bonus Per Distance 0.0025
>     - **FilterIfAttackHasTarget** attack Name AttackModel_AttackRifle_
>   - **TargetDesperadoFirst** can Target Marked yes · can Prioritise Camo yes
>   - **TargetDesperadoLast** can Target Marked yes · can Prioritise Camo yes
>   - **TargetDesperadoClose** can Target Marked yes · can Prioritise Camo yes
>   - **TargetDesperadoStrong** can Target Marked yes · can Prioritise Camo yes
> - **Attack (AttackRifle)** camo ✓
>   - **Weapon** cooldown 3.18s
>     - **LineProjectileEmission** display Length 86.23 · dont Use Tower Position yes
>     - **Projectile** pierce ∞
>       - **Damage** damage 280
>       - **Bonus damage (Fortified, Ceramic)** +280 damage vs Fortified, Ceramic
>       - **Lifetime** lasts 0.05s
>     - **CritRollWithDistance** damage Multiplier 8 · chance 0.025 · bonus Per Distance 0.004
>   - **TargetDesperadoFirst** can Target Marked yes · can Prioritise Camo yes
>   - **TargetDesperadoLast** can Target Marked yes · can Prioritise Camo yes
>   - **TargetDesperadoClose** can Target Marked yes · can Prioritise Camo yes
>   - **TargetDesperadoStrong** can Target Marked yes · can Prioritise Camo yes
>   - **AttackMinimumRange** minimum Range 40
> - **Ability (TakeAim2)** cooldown 30s
>   - **TakeAim** range Modifier 1.5 · spread Modifier 0.2 · immunities Granted Purple, Black, White · mutator Priority 5
> - **Attack (AttackMark)** camo ✓
>   - **Weapon** cooldown 3s
>     - **Projectile** max pierce 2 · pierce 2
>       - **Applies to bloon** layers 1 · lasts ∞s · dont Remove On Bloon Degrade yes
>         - **DesperadoMark** desperado Damage Multiplier 2 · pop Cash Multiplier 2
>     - **WeaponRateMin** min 1
>     - **FilterMutatedTarget** mutation Ids DesperadoMark
>   - **TargetDesperadoFirst** can Target Marked yes · can Prioritise Camo yes
>   - **TargetDesperadoLast** can Target Marked yes · can Prioritise Camo yes
>   - **TargetDesperadoClose** can Target Marked yes · can Prioritise Camo yes
>   - **TargetDesperadoStrong** can Target Marked yes · can Prioritise Camo yes
> - **Ability (Marked To Pop2)** cooldown 45s
>   - **MarkedToPop** marking Time Frames 120 · execution Time Max Frames 60
>     - **Attack (MarkingAttack)** camo ✓ · range ∞
>       - **Weapon** cooldown 0.2s
>         - **Projectile** max pierce 1 · pierce 1
>           - **Applies to bloon** layers 1 · lasts ∞s · dont Remove On Bloon Degrade yes
>             - **DesperadoMark** desperado Damage Multiplier 2 · pop Cash Multiplier 2
>         - **FilterMutatedTarget** mutation Ids DesperadoMark
>       - **TargetDesperadoFirst** can Target Marked yes · can Prioritise Camo yes
>       - **TargetDesperadoLast** can Target Marked yes · can Prioritise Camo yes
>       - **TargetDesperadoClose** can Target Marked yes · can Prioritise Camo yes
>       - **TargetDesperadoStrong** can Target Marked yes · can Prioritise Camo yes
>     - **Attack (ExecutionAttack)** camo ✓ · range ∞
>       - **Weapon** cooldown 0.05s
>         - **Projectile** max pierce 1 · pierce 1
>           - **Damage** damage 300
>         - **CritRollWithDistance** damage Multiplier 8 · chance 0.025 · bonus Per Distance 0.0025
>         - **FilterMutatedTarget** mutation Ids DesperadoMark · inverse yes
>       - **TargetDesperadoFirst** can Target Marked yes · can Prioritise Camo yes
>       - **TargetDesperadoLast** can Target Marked yes · can Prioritise Camo yes
>       - **TargetDesperadoClose** can Target Marked yes · can Prioritise Camo yes
>       - **TargetDesperadoStrong** can Target Marked yes · can Prioritise Camo yes
%% col-end %%

## Path 3

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 1 · Wanderer**
**$220** · E $190 · H $235 · I $265
Total $520 · XP to unlock 150
*Wanderers work best with their own. Each weapon gains 5 fire rate buff stacks, but loses one for each non-Wanderer monkey in that weapon's radius.*
%% col-break:68 %%
**Changes** (001)
- new **Attack › Weapon › VagrantWeaponBehavior**: no Towers Rate Bonus 0.45 · tower Range Bonus Reduction 0.09 · buff Locs Full Name BuffIconWanderer
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 2 · Nomad**
**$280** · E $240 · H $300 · I $335
Total $800 · XP to unlock 600
*Attacks faster the more Bloons are in range. When lives are lost gets temporary range and attack speed increase, plus a small amount of cash if a Bloon leaked.*
%% col-break:68 %%
**Changes** (002)
- new **VigilanteTowerBehavior**: lose Life Attack Speed Buff 0.6 · lose Life Range Buff 16 · lose Life Buff Duration Frames 900 · lose Life Buff Cooldown Frames 3600 · bloon Leak Value Modifier 2
- **Attack › Weapon › VagrantWeaponBehavior**: bloon In Range Attack Speed Buff 0.02 · max Bloon Attack Speed Buff 0.5
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 3 · Enforcer**
**$2,100** · E $1,785 · H $2,270 · I $2,520
Total $2,900 · XP to unlock 3,000
*Uses a shotgun that can knock back Bloons when they get within close range.*
%% col-break:68 %%
**Changes** (003)
- **Attack › Weapon › Projectile › Damage**: damage 1 → damage 6
- new **Attack › Filter › FilterIfAttackHasTarget**: attack Name AttackModel_AttackShotgun_
- new **Attack (AttackShotgun)**: camo ✗ · range 36 · draw Range Circle yes
- new **Attack (AttackShotgun) › Weapon**: fire Between Rounds yes · cooldown 1.97s
- new **Attack (AttackShotgun) › Weapon › Emission**: spread 35° · count 3 · use Speed Multiplier yes · speed Multiplier Min 0.85 · speed Multiplier Max 1.15 · eject Point Randomness 5
- new **Attack (AttackShotgun) › Weapon › Projectile**: pierce 3
- new **Attack (AttackShotgun) › Weapon › Projectile › Damage**: damage 3 · can't damage Lead
- new **Attack (AttackShotgun) › Weapon › Projectile › Travel**: speed 300 · lasts 0.2s
- new **Attack (AttackShotgun) › Weapon › Projectile › Knockback**: lasts 0.2s
- new **Attack (AttackShotgun) › Weapon › VagrantWeaponBehavior**: no Towers Rate Bonus 0.45 · tower Range Bonus Reduction 0.09 · bloon In Range Attack Speed Buff 0.02 · max Bloon Attack Speed Buff 0.5 · buff Locs Full Name BuffIconWandererShotgun
- new **Attack (AttackShotgun) › Weapon › BurstWeaponBehavior**: every 0.2 · count 2 · always Empty Clip yes

> [!abstract]- Full stats at 003
> - **Tower** range 60
> - **VigilanteTowerBehavior** lose Life Attack Speed Buff 0.6 · lose Life Range Buff 16 · lose Life Buff Duration Frames 900 · lose Life Buff Cooldown Frames 3600 · bloon Leak Value Modifier 2
> - **Attack** camo ✗
>   - **Weapon** cooldown 1.2s
>     - **Projectile** max pierce 1 · pierce 1
>       - **Damage** damage 6 · can't damage Lead, Frozen
>     - **BurstWeaponBehavior** every 0.1 · count 2
>     - **VagrantWeaponBehavior** no Towers Rate Bonus 0.45 · tower Range Bonus Reduction 0.09 · bloon In Range Attack Speed Buff 0.02 · max Bloon Attack Speed Buff 0.5 · buff Locs Full Name BuffIconWanderer
>     - **FilterIfAttackHasTarget** attack Name AttackModel_AttackShotgun_
> - **Attack (AttackShotgun)** camo ✗ · range 36 · draw Range Circle yes
>   - **Weapon** fire Between Rounds yes · cooldown 1.97s
>     - **Emission** spread 35° · count 3 · use Speed Multiplier yes · speed Multiplier Min 0.85 · speed Multiplier Max 1.15 · eject Point Randomness 5
>     - **Projectile** pierce 3
>       - **Damage** damage 3 · can't damage Lead
>       - **Travel** speed 300 · lasts 0.2s
>       - **Knockback** lasts 0.2s
>     - **VagrantWeaponBehavior** no Towers Rate Bonus 0.45 · tower Range Bonus Reduction 0.09 · bloon In Range Attack Speed Buff 0.02 · max Bloon Attack Speed Buff 0.5 · buff Locs Full Name BuffIconWandererShotgun
>     - **BurstWeaponBehavior** every 0.2 · count 2 · always Empty Clip yes
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 4 · Avenger**
**$9,500** · E $8,075 · H $10,260 · I $11,400
Total $12,400 · XP to unlock 14,000
*Shotgun hits release shrapnel and can even knock back MOABs. When lives are lost, weaker Bloons only take 1 life each for a short time.*
%% col-break:68 %%
**Changes** (004)
- **VigilanteTowerBehavior**: one Health Highest Bloon Rainbow
- **Attack › Weapon › Projectile › Damage**: damage 6 → damage 18
- new **Attack › Weapon › Projectile › Bonus damage (Ceramic)**: +18 damage vs Ceramic
- **Attack (AttackShotgun) › Weapon › Projectile › Knockback**: moab Multiplier 1.5
- new **Attack (AttackShotgun) › Weapon › Projectile › EmitOnDamage › Projectile (Shrapnel)**: pierce 6
- new **Attack (AttackShotgun) › Weapon › Projectile › EmitOnDamage › Projectile (Shrapnel) › Damage**: damage 1 · can't damage Lead, Frozen
- new **Attack (AttackShotgun) › Weapon › Projectile › EmitOnDamage › Projectile (Shrapnel) › Travel**: speed 300 · lasts 0.1067s
- new **Attack (AttackShotgun) › Weapon › Projectile › EmitOnDamage › Emission**: spread 120° · count 3 · use Speed Multiplier yes · speed Multiplier Min 0.85 · speed Multiplier Max 1.15 · eject Point Randomness 5

> [!abstract]- Full stats at 004
> - **Tower** range 60
> - **VigilanteTowerBehavior** lose Life Attack Speed Buff 0.6 · lose Life Range Buff 16 · lose Life Buff Duration Frames 900 · lose Life Buff Cooldown Frames 3600 · one Health Highest Bloon Rainbow · bloon Leak Value Modifier 2
> - **Attack** camo ✗
>   - **Weapon** cooldown 1.2s
>     - **Projectile** max pierce 1 · pierce 1
>       - **Damage** damage 18 · can't damage Lead, Frozen
>       - **Bonus damage (Ceramic)** +18 damage vs Ceramic
>     - **BurstWeaponBehavior** every 0.1 · count 2
>     - **VagrantWeaponBehavior** no Towers Rate Bonus 0.45 · tower Range Bonus Reduction 0.09 · bloon In Range Attack Speed Buff 0.02 · max Bloon Attack Speed Buff 0.5 · buff Locs Full Name BuffIconWanderer
>     - **FilterIfAttackHasTarget** attack Name AttackModel_AttackShotgun_
> - **Attack (AttackShotgun)** camo ✗ · range 36 · draw Range Circle yes
>   - **Weapon** fire Between Rounds yes · cooldown 1.97s
>     - **Emission** spread 35° · count 3 · use Speed Multiplier yes · speed Multiplier Min 0.85 · speed Multiplier Max 1.15 · eject Point Randomness 5
>     - **Projectile** pierce 3
>       - **Damage** damage 3 · can't damage Lead
>       - **Travel** speed 300 · lasts 0.2s
>       - **Knockback** moab Multiplier 1.5 · lasts 0.2s
>         - **Projectile (Shrapnel)** pierce 6
>           - **Damage** damage 1 · can't damage Lead, Frozen
>           - **Travel** speed 300 · lasts 0.1067s
>         - **Emission** spread 120° · count 3 · use Speed Multiplier yes · speed Multiplier Min 0.85 · speed Multiplier Max 1.15 · eject Point Randomness 5
>     - **VagrantWeaponBehavior** no Towers Rate Bonus 0.45 · tower Range Bonus Reduction 0.09 · bloon In Range Attack Speed Buff 0.02 · max Bloon Attack Speed Buff 0.5 · buff Locs Full Name BuffIconWandererShotgun
>     - **BurstWeaponBehavior** every 0.2 · count 2 · always Empty Clip yes
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 5 · The Desert Phantom**
**$31,000** · E $26,350 · H $33,480 · I $37,200
Total $43,400 · XP to unlock 29,000
*They say Desperado hits so hard it's like a mine blast.*
%% col-break:68 %%
**Changes** (005)
- **Attack › Weapon**: cooldown 1.2s → cooldown 0.6s
- **Attack › Weapon › Projectile › Damage**: damage 18 → damage 50
- **Attack › Weapon › Projectile › Bonus damage (Ceramic)**: +18 damage vs Ceramic → +50 damage vs Ceramic
- **Attack (AttackShotgun) › Weapon › Projectile › Damage**: damage 3 → damage 10
- **Attack (AttackShotgun) › Weapon › Projectile › Knockback**: moab Multiplier 1.5 → moab Multiplier 3
- **Attack (AttackShotgun) › Weapon › Projectile › EmitOnDamage › Projectile (Shrapnel) › Damage**: damage 1 → damage 3
- **Attack (AttackShotgun) › Weapon › Projectile › EmitOnDamage › Projectile (Shrapnel) › Travel**: lasts 0.1067s → lasts 0.2133s
- new **Attack (AttackShotgun) › Weapon › Projectile › EmitOnDamage › Projectile (Shrapnel) › Applies to bloon (DesertPhantomFireDot)**: layers ∞ · lasts 9.05s · cascade Mutators yes · apply Only If Damaged yes
- new **Attack (AttackShotgun) › Weapon › Projectile › EmitOnDamage › Projectile (Shrapnel) › Applies to bloon (DesertPhantomFireDot) › Damage over time**: damage 10 · can't damage Purple · every 1.5 · is Fire Based yes
- new **Attack (AttackShotgun) › Weapon › Projectile › EmitOnDamage › Projectile (Shrapnel) › Applies to bloon (DesertPhantomFireDot) › Damage over time › Bonus damage (Ceramic)**: +10 damage vs Ceramic
- new **Attack (AttackShotgun) › Weapon › Projectile › EmitOnDamage › Projectile (Shrapnel) › Applies to bloon (DesertPhantomFireExplode)**: layers ∞ · lasts 4.55s · cascade Mutators yes · apply Only If Damaged yes
- new **Attack (AttackShotgun) › Weapon › Projectile › EmitOnDamage › Projectile (Shrapnel) › Applies to bloon (DesertPhantomFireExplode) › EmitOnDestroy › Projectile (Explosion)**: max pierce 3 · pierce 3 · can Collision Be Blocked By Map Los yes
- new **Attack (AttackShotgun) › Weapon › Projectile › EmitOnDamage › Projectile (Shrapnel) › Applies to bloon (DesertPhantomFireExplode) › EmitOnDestroy › Projectile (Explosion) › Damage**: damage 5 · can't damage Purple
- new **Attack (AttackShotgun) › Weapon › Projectile › EmitOnDamage › Projectile (Shrapnel) › Applies to bloon (DesertPhantomFireExplode) › EmitOnDestroy › Projectile (Explosion) › Lifetime**: rounds 1 · lasts 0.1s
- new **Attack (AttackShotgun) › Weapon › Projectile › EmitOnDamage › Projectile (Shrapnel) › Applies to bloon (DesertPhantomFireExplode) › EmitOnDestroy › Projectile (Explosion) › Bonus damage (Ceramic)**: +15 damage vs Ceramic
- new **Attack (AttackShotgun) › Weapon › Projectile › Bonus damage (Moabs)**: +40 damage vs Moabs

> [!abstract]- Full stats at 005
> - **Tower** range 60
> - **VigilanteTowerBehavior** lose Life Attack Speed Buff 0.6 · lose Life Range Buff 16 · lose Life Buff Duration Frames 900 · lose Life Buff Cooldown Frames 3600 · one Health Highest Bloon Rainbow · bloon Leak Value Modifier 2
> - **Attack** camo ✗
>   - **Weapon** cooldown 0.6s
>     - **Projectile** max pierce 1 · pierce 1
>       - **Damage** damage 50 · can't damage Lead, Frozen
>       - **Bonus damage (Ceramic)** +50 damage vs Ceramic
>     - **BurstWeaponBehavior** every 0.1 · count 2
>     - **VagrantWeaponBehavior** no Towers Rate Bonus 0.45 · tower Range Bonus Reduction 0.09 · bloon In Range Attack Speed Buff 0.02 · max Bloon Attack Speed Buff 0.5 · buff Locs Full Name BuffIconWanderer
>     - **FilterIfAttackHasTarget** attack Name AttackModel_AttackShotgun_
> - **Attack (AttackShotgun)** camo ✗ · range 36 · draw Range Circle yes
>   - **Weapon** fire Between Rounds yes · cooldown 1.97s
>     - **Emission** spread 35° · count 3 · use Speed Multiplier yes · speed Multiplier Min 0.85 · speed Multiplier Max 1.15 · eject Point Randomness 5
>     - **Projectile** pierce 3
>       - **Damage** damage 10 · can't damage Lead
>       - **Travel** speed 300 · lasts 0.2s
>       - **Knockback** moab Multiplier 3 · lasts 0.2s
>         - **Projectile (Shrapnel)** pierce 6
>           - **Damage** damage 3 · can't damage Lead, Frozen
>           - **Travel** speed 300 · lasts 0.2133s
>           - **Applies to bloon (DesertPhantomFireDot)** layers ∞ · lasts 9.05s · cascade Mutators yes · apply Only If Damaged yes
>             - **Damage over time** damage 10 · can't damage Purple · every 1.5 · is Fire Based yes
>               - **Bonus damage (Ceramic)** +10 damage vs Ceramic
>           - **Applies to bloon (DesertPhantomFireExplode)** layers ∞ · lasts 4.55s · cascade Mutators yes · apply Only If Damaged yes
>               - **Projectile (Explosion)** max pierce 3 · pierce 3 · can Collision Be Blocked By Map Los yes
>                 - **Damage** damage 5 · can't damage Purple
>                 - **Lifetime** rounds 1 · lasts 0.1s
>                 - **Bonus damage (Ceramic)** +15 damage vs Ceramic
>         - **Emission** spread 120° · count 3 · use Speed Multiplier yes · speed Multiplier Min 0.85 · speed Multiplier Max 1.15 · eject Point Randomness 5
>       - **Bonus damage (Moabs)** +40 damage vs Moabs
>     - **VagrantWeaponBehavior** no Towers Rate Bonus 0.45 · tower Range Bonus Reduction 0.09 · bloon In Range Attack Speed Buff 0.02 · max Bloon Attack Speed Buff 0.5 · buff Locs Full Name BuffIconWandererShotgun
>     - **BurstWeaponBehavior** every 0.2 · count 2 · always Empty Clip yes
%% col-end %%
