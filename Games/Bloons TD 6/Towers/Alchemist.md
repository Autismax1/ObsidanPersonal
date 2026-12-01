---
tags:
  - btd6/tower
  - btd6/tower/magic
category: "Magic"
cost: 550
cost_hard: 595
range: 45
damage: 1
pierce: 15
cooldown: 2
camo: false
cant_damage: []
path_1:
  - Larger Potions
  - Acidic Mixture Dip
  - Berserker Brew
  - Stronger Stimulant
  - Permanent Brew
path_2:
  - Stronger Acid
  - Perishing Potions
  - Unstable Concoction
  - Transforming Tonic
  - Total Transformation
path_3:
  - Faster Throwing
  - Acid Pool
  - Lead to Gold
  - Rubber to Gold
  - Bloon Master Alchemist
paragon: ""
---

# Alchemist

[[Bloons TD 6]] › [[Towers]] · **Magic** · game data v57.4

> [!summary] At a glance
> *Harnessing powers of science and magic, splashes Bloons with acid, also brews various potions with different effects.*
> **Cost** **$550** · E $470 · H $595 · I $660 ([[Costs and XP|difficulty prices]])
> **Placed on** land · **Range** 45 · **Damage** 1 · **Pierce** 15 · **Cooldown** 2s · **Camo** ✗

%% col-start %%
%% col-break:50,b:blue-soft,sb:1,bc:blue %%
**Base stats** (0-0-0)
- **Tower** range 45
- **Attack** camo ✗ · attack Through Walls yes
  - **Weapon** cooldown 2s
    - **Projectile** pierce 1
      - **Splits into** fraction 1
        - **Projectile (AcidSplash)** pierce 15
          - **Damage** damage 1 · pops all types
          - **Applies to bloon** layers ∞ · lasts 4.05s
            - **Damage over time** damage 1 · pops all types · every 2
          - **AcidPool** lasts 0.05s · radius If Misses 7 · pierce 5
          - **Lifetime** lasts 7s
      - **Lifetime** lasts 5s
%% col-break:50,b:green-soft,sb:1,bc:green %%
**Upgrades** (Medium price, cumulative incl. tower)
- **Path 1** Larger Potions $250 → Acidic Mixture Dip $350 → Berserker Brew $1,400 → Stronger Stimulant $2,850 → Permanent Brew $48,000
  total for 500: $53,400
- **Path 2** Stronger Acid $250 → Perishing Potions $475 → Unstable Concoction $2,800 → Transforming Tonic $4,200 → Total Transformation $45,000
  total for 050: $53,275
- **Path 3** Faster Throwing $650 → Acid Pool $450 → Lead to Gold $1,000 → Rubber to Gold $2,750 → Bloon Master Alchemist $40,000
  total for 005: $45,400
%% col-end %%

Stats below are each tier on its own path (crosspaths change them further; the game shows those). Values: range in game units, cooldown in seconds between attacks, speed in units/s. Read [[Reading Stat Blocks]] for the terms.

## Path 1

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 1 · Larger Potions**
**$250** · E $215 · H $270 · I $300
Total $800 · XP to unlock 140
*Potions splash over more Bloons in a larger area.*
%% col-break:68 %%
**Changes** (100)
- **Attack › Weapon › Projectile › Splits into › Projectile (AcidSplash)**: pierce 15 → pierce 20
- **Attack › Weapon › Projectile › Splits into › Projectile (AcidSplash) › AcidPool**: radius If Misses 7 → radius If Misses 10.5 · pierce 5 → pierce 10
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 2 · Acidic Mixture Dip**
**$350** · E $300 · H $380 · I $420
Total $1,150 · XP to unlock 550
*Throws a helpful potion at nearby Monkeys that allows them to pop Lead Bloons and do extra damage to Ceramic and MOAB-class Bloons. Wears off after several attacks.*
%% col-break:68 %%
**Changes** (200)
- new **Attack (AcidicMixture)**: camo ✓ · attack Through Walls yes
- new **Attack (AcidicMixture) › Weapon**: cooldown 10s
- new **Attack (AcidicMixture) › Weapon › Projectile**: pierce 1
- new **Attack (AcidicMixture) › Weapon › Projectile › AddAcidicMixtureToProjectile**: cap 30
- new **Attack (AcidicMixture) › Weapon › Projectile › AddAcidicMixtureToProjectile › AcidicMixtureCheck**: max Count 10
- new **Attack (AcidicMixture) › Weapon › Projectile › AddAcidicMixtureToProjectile › Bonus damage (Ceramic)**: +1 damage vs Ceramic
- new **Attack (AcidicMixture) › Weapon › Projectile › AddAcidicMixtureToProjectile › Bonus damage (Moabs)**: +1 damage vs Moabs
- new **Attack (AcidicMixture) › Weapon › Projectile › AddAcidicMixtureToProjectile › Bonus damage (Lead,Fortified)**: +1 damage vs Lead,Fortified · must Include All Tags yes
- new **Attack (AcidicMixture) › Weapon › Projectile › Bonus damage (Ceramic)**: +1 damage vs Ceramic
- new **Attack (AcidicMixture) › Weapon › Projectile › Bonus damage (Moabs)**: +1 damage vs Moabs
- new **Attack (AcidicMixture) › Weapon › Projectile › Bonus damage (Lead,Fortified)**: +1 damage vs Lead,Fortified · must Include All Tags yes
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 3 · Berserker Brew**
**$1,400** · E $1,190 · H $1,510 · I $1,680
Total $2,550 · XP to unlock 2,250
*Throws special brew to a nearby Monkey giving it increased damage, range, and attack speed briefly. Multiple Monkeys can be buffed at once.*
%% col-break:68 %%
**Changes** (300)
- new **Attack (BeserkerBrewAttack)**: camo ✓ · attack Through Walls yes
- new **Attack (BeserkerBrewAttack) › Weapon**: cooldown 8s
- new **Attack (BeserkerBrewAttack) › Weapon › Projectile**: pierce 1
- new **Attack (BeserkerBrewAttack) › Weapon › Projectile › AddBerserkerBrewToProjectile**: cap 25 · lasts 5s · damage Up 1 · pierce Up 2 · rate Up 0.1 · range Up 0.1
- new **Attack (BeserkerBrewAttack) › Weapon › Projectile › AddBerserkerBrewToProjectile › BerserkerBrewCheck**: max Count 25

> [!abstract]- Full stats at 300
> - **Tower** range 45
> - **Attack** camo ✗ · attack Through Walls yes
>   - **Weapon** cooldown 2s
>     - **Projectile** pierce 1
>       - **Splits into** fraction 1
>         - **Projectile (AcidSplash)** pierce 20
>           - **Damage** damage 1 · pops all types
>           - **Applies to bloon** layers ∞ · lasts 4.05s
>             - **Damage over time** damage 1 · pops all types · every 2
>           - **AcidPool** lasts 0.05s · radius If Misses 10.5 · pierce 10
>           - **Lifetime** lasts 7s
>       - **Lifetime** lasts 5s
> - **Attack (AcidicMixture)** camo ✓ · attack Through Walls yes
>   - **Weapon** cooldown 10s
>     - **Projectile** pierce 1
>       - **AddAcidicMixtureToProjectile** cap 30
>         - **AcidicMixtureCheck** max Count 10
>         - **Bonus damage (Ceramic)** +1 damage vs Ceramic
>         - **Bonus damage (Moabs)** +1 damage vs Moabs
>         - **Bonus damage (Lead,Fortified)** +1 damage vs Lead,Fortified · must Include All Tags yes
>       - **Bonus damage (Ceramic)** +1 damage vs Ceramic
>       - **Bonus damage (Moabs)** +1 damage vs Moabs
>       - **Bonus damage (Lead,Fortified)** +1 damage vs Lead,Fortified · must Include All Tags yes
> - **Attack (BeserkerBrewAttack)** camo ✓ · attack Through Walls yes
>   - **Weapon** cooldown 8s
>     - **Projectile** pierce 1
>       - **AddBerserkerBrewToProjectile** cap 25 · lasts 5s · damage Up 1 · pierce Up 2 · rate Up 0.1 · range Up 0.1
>         - **BerserkerBrewCheck** max Count 25
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 4 · Stronger Stimulant**
**$2,850** · E $2,425 · H $3,080 · I $3,420
Total $5,400 · XP to unlock 10,000
*Extra strong berserker brew has even more powerful effect on the target. Lasts even longer.*
%% col-break:68 %%
**Changes** (400)
- **Attack (BeserkerBrewAttack) › Weapon › Projectile › AddBerserkerBrewToProjectile**: cap 25 → cap 40 · lasts 5s → lasts 12s · pierce Up 2 → pierce Up 3 · rate Up 0.1 → rate Up 0.15 · range Up 0.1 → range Up 0.15 · mutators To Remove BeserkerBrew · mutators To Remove List BeserkerBrew
- **Attack (BeserkerBrewAttack) › Weapon › Projectile › AddBerserkerBrewToProjectile › BerserkerBrewCheck**: max Count 25 → max Count 40

> [!abstract]- Full stats at 400
> - **Tower** range 45
> - **Attack** camo ✗ · attack Through Walls yes
>   - **Weapon** cooldown 2s
>     - **Projectile** pierce 1
>       - **Splits into** fraction 1
>         - **Projectile (AcidSplash)** pierce 20
>           - **Damage** damage 1 · pops all types
>           - **Applies to bloon** layers ∞ · lasts 4.05s
>             - **Damage over time** damage 1 · pops all types · every 2
>           - **AcidPool** lasts 0.05s · radius If Misses 10.5 · pierce 10
>           - **Lifetime** lasts 7s
>       - **Lifetime** lasts 5s
> - **Attack (AcidicMixture)** camo ✓ · attack Through Walls yes
>   - **Weapon** cooldown 10s
>     - **Projectile** pierce 1
>       - **AddAcidicMixtureToProjectile** cap 30
>         - **AcidicMixtureCheck** max Count 10
>         - **Bonus damage (Ceramic)** +1 damage vs Ceramic
>         - **Bonus damage (Moabs)** +1 damage vs Moabs
>         - **Bonus damage (Lead,Fortified)** +1 damage vs Lead,Fortified · must Include All Tags yes
>       - **Bonus damage (Ceramic)** +1 damage vs Ceramic
>       - **Bonus damage (Moabs)** +1 damage vs Moabs
>       - **Bonus damage (Lead,Fortified)** +1 damage vs Lead,Fortified · must Include All Tags yes
> - **Attack (BeserkerBrewAttack)** camo ✓ · attack Through Walls yes
>   - **Weapon** cooldown 8s
>     - **Projectile** pierce 1
>       - **AddBerserkerBrewToProjectile** cap 40 · lasts 12s · damage Up 1 · pierce Up 3 · rate Up 0.15 · range Up 0.15 · mutators To Remove BeserkerBrew · mutators To Remove List BeserkerBrew
>         - **BerserkerBrewCheck** max Count 40
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 5 · Permanent Brew**
**$48,000** · E $40,800 · H $51,840 · I $57,600
Total $53,400 · XP to unlock 30,000
*Berserker brew becomes PERMANENT on Monkeys who drink it.*
%% col-break:68 %%
**Changes** (500)
- new **LoadAlchemistBrewInfo › AddBerserkerBrewToProjectile**: cap ∞ · lasts -1s · damage Up 1 · pierce Up 3 · rate Up 0.15 · range Up 0.15 · mutators To Remove BeserkerBrew,BerserkerBrewBetter · mutators To Remove List BeserkerBrew, BerserkerBrewBetter
- new **LoadAlchemistBrewInfo › AddBerserkerBrewToProjectile › BerserkerBrewCheck**: max Count ∞
- new **LoadAlchemistBrewInfo › AddAcidicMixtureToProjectile**: cap ∞
- new **LoadAlchemistBrewInfo › AddAcidicMixtureToProjectile › AcidicMixtureCheck**: max Count ∞
- new **LoadAlchemistBrewInfo › AddAcidicMixtureToProjectile › Bonus damage (Ceramic)**: +1 damage vs Ceramic
- new **LoadAlchemistBrewInfo › AddAcidicMixtureToProjectile › Bonus damage (Moabs)**: +1 damage vs Moabs
- new **LoadAlchemistBrewInfo › AddAcidicMixtureToProjectile › Bonus damage (Lead,Fortified)**: +1 damage vs Lead,Fortified · must Include All Tags yes
- **Attack (AcidicMixture) › Weapon › Projectile › AddAcidicMixtureToProjectile**: cap 30 → cap ∞
- **Attack (AcidicMixture) › Weapon › Projectile › AddAcidicMixtureToProjectile › AcidicMixtureCheck**: max Count 10 → max Count ∞
- **Attack (BeserkerBrewAttack) › Weapon › Projectile › AddBerserkerBrewToProjectile**: cap 40 → cap ∞ · lasts 12s → lasts -1s · mutators To Remove BeserkerBrew → mutators To Remove BeserkerBrew,BerserkerBrewBetter · mutators To Remove List BeserkerBrew → mutators To Remove List BeserkerBrew, BerserkerBrewBetter
- **Attack (BeserkerBrewAttack) › Weapon › Projectile › AddBerserkerBrewToProjectile › BerserkerBrewCheck**: max Count 40 → max Count ∞

> [!abstract]- Full stats at 500
> - **Tower** range 45
>   - **AddBerserkerBrewToProjectile** cap ∞ · lasts -1s · damage Up 1 · pierce Up 3 · rate Up 0.15 · range Up 0.15 · mutators To Remove BeserkerBrew,BerserkerBrewBetter · mutators To Remove List BeserkerBrew, BerserkerBrewBetter
>     - **BerserkerBrewCheck** max Count ∞
>   - **AddAcidicMixtureToProjectile** cap ∞
>     - **AcidicMixtureCheck** max Count ∞
>     - **Bonus damage (Ceramic)** +1 damage vs Ceramic
>     - **Bonus damage (Moabs)** +1 damage vs Moabs
>     - **Bonus damage (Lead,Fortified)** +1 damage vs Lead,Fortified · must Include All Tags yes
> - **Attack** camo ✗ · attack Through Walls yes
>   - **Weapon** cooldown 2s
>     - **Projectile** pierce 1
>       - **Splits into** fraction 1
>         - **Projectile (AcidSplash)** pierce 20
>           - **Damage** damage 1 · pops all types
>           - **Applies to bloon** layers ∞ · lasts 4.05s
>             - **Damage over time** damage 1 · pops all types · every 2
>           - **AcidPool** lasts 0.05s · radius If Misses 10.5 · pierce 10
>           - **Lifetime** lasts 7s
>       - **Lifetime** lasts 5s
> - **Attack (AcidicMixture)** camo ✓ · attack Through Walls yes
>   - **Weapon** cooldown 10s
>     - **Projectile** pierce 1
>       - **AddAcidicMixtureToProjectile** cap ∞
>         - **AcidicMixtureCheck** max Count ∞
>         - **Bonus damage (Ceramic)** +1 damage vs Ceramic
>         - **Bonus damage (Moabs)** +1 damage vs Moabs
>         - **Bonus damage (Lead,Fortified)** +1 damage vs Lead,Fortified · must Include All Tags yes
>       - **Bonus damage (Ceramic)** +1 damage vs Ceramic
>       - **Bonus damage (Moabs)** +1 damage vs Moabs
>       - **Bonus damage (Lead,Fortified)** +1 damage vs Lead,Fortified · must Include All Tags yes
> - **Attack (BeserkerBrewAttack)** camo ✓ · attack Through Walls yes
>   - **Weapon** cooldown 8s
>     - **Projectile** pierce 1
>       - **AddBerserkerBrewToProjectile** cap ∞ · lasts -1s · damage Up 1 · pierce Up 3 · rate Up 0.15 · range Up 0.15 · mutators To Remove BeserkerBrew,BerserkerBrewBetter · mutators To Remove List BeserkerBrew, BerserkerBrewBetter
>         - **BerserkerBrewCheck** max Count ∞
%% col-end %%

## Path 2

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 1 · Stronger Acid**
**$250** · E $215 · H $270 · I $300
Total $800 · XP to unlock 140
*Acid potions dissolve Bloons faster.*
%% col-break:68 %%
**Changes** (010)
- **Attack › Weapon › Projectile › Splits into › Projectile (AcidSplash) › Applies to bloon**: lasts 4.05s → lasts 4.55s
- **Attack › Weapon › Projectile › Splits into › Projectile (AcidSplash) › Applies to bloon › Damage over time**: every 2 → every 1.5
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 2 · Perishing Potions**
**$475** · E $405 · H $515 · I $570
Total $1,275 · XP to unlock 500
*Attack potions deal more damage to MOAB-class Bloons and strip Fortified off smaller Bloons. Buff potions last longer.*
%% col-break:68 %%
**Changes** (020)
- new **Attack › Weapon › Projectile › Splits into › Projectile (AcidSplash) › Bonus damage (Moabs)**: +4 damage vs Moabs
- new **Attack › Weapon › Projectile › Splits into › Projectile (AcidSplash) › Bonus damage (Moabs,Fortified)**: +15 damage vs Moabs,Fortified · must Include All Tags yes
- new **Attack › Weapon › Projectile › Splits into › Projectile (AcidSplash) › RemoveBloonModifiers**: cleanse Fortified yes · bloon Tag Exclude List Moabs
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 3 · Unstable Concoction**
**$2,800** · E $2,380 · H $3,025 · I $3,360
Total $4,075 · XP to unlock 2,500
*Coats MOAB-Class in an explosive substance that causes a large explosion when they are popped.*
%% col-break:68 %%
**Changes** (030)
- new **Attack (Unstable Concoction)**: camo ✗ · range 67.5 · attack Through Walls yes
- new **Attack (Unstable Concoction) › Weapon**: cooldown 6s
- new **Attack (Unstable Concoction) › Weapon › Projectile**: pierce 1
- new **Attack (Unstable Concoction) › Weapon › Projectile › Splits into**: fraction 1
- new **Attack (Unstable Concoction) › Weapon › Projectile › Splits into › Projectile (UnstableSplash)**: pierce 3
- new **Attack (Unstable Concoction) › Weapon › Projectile › Splits into › Projectile (UnstableSplash) › FilterMutatedTarget**: mutation Ids UnstableExplosion
- new **Attack (Unstable Concoction) › Weapon › Projectile › Splits into › Projectile (UnstableSplash) › Lifetime**: lasts 0.05s
- new **Attack (Unstable Concoction) › Weapon › Projectile › Splits into › Projectile (UnstableSplash) › Filter › FilterMutatedTarget**: mutation Ids UnstableExplosion
- new **Attack (Unstable Concoction) › Weapon › Projectile › Splits into › Projectile (UnstableSplash) › Applies to bloon**: layers 2 · lasts -1s
- new **Attack (Unstable Concoction) › Weapon › Projectile › Splits into › Projectile (UnstableSplash) › Applies to bloon › UnstableConcoctionSplash**: pierce Override -1 · default Bloon Dmg 4 · boss To Moab Dmg 1000 · default Moab Dmg 20
- new **Attack (Unstable Concoction) › Weapon › Projectile › Splits into › Projectile (UnstableSplash) › Applies to bloon › UnstableConcoctionSplash › Projectile (MoabExplode)**: pierce 50
- new **Attack (Unstable Concoction) › Weapon › Projectile › Splits into › Projectile (UnstableSplash) › Applies to bloon › UnstableConcoctionSplash › Projectile (MoabExplode) › Lifetime**: lasts 0.05s
- new **Attack (Unstable Concoction) › Weapon › Projectile › Splits into › Projectile (UnstableSplash) › Applies to bloon › UnstableConcoctionSplash › Projectile (MoabExplode) › CollideExtraPierceReduction (Moab)**: bloon Tag Moab · extra Amount 1
- new **Attack (Unstable Concoction) › Weapon › Projectile › Splits into › Projectile (UnstableSplash) › Applies to bloon › UnstableConcoctionSplash › Projectile (MoabExplode) › CollideExtraPierceReduction (Bfb)**: bloon Tag Bfb · extra Amount 1
- new **Attack (Unstable Concoction) › Weapon › Projectile › Splits into › Projectile (UnstableSplash) › Applies to bloon › UnstableConcoctionSplash › Projectile (MoabExplode) › CollideExtraPierceReduction (Zomg)**: bloon Tag Zomg · extra Amount 3
- new **Attack (Unstable Concoction) › Weapon › Projectile › Splits into › Projectile (UnstableSplash) › Applies to bloon › UnstableConcoctionSplash › Projectile (MoabExplode) › CollideExtraPierceReduction (Bad)**: bloon Tag Bad · extra Amount 9
- new **Attack (Unstable Concoction) › Weapon › Projectile › Splits into › Projectile (UnstableSplash) › Applies to bloon › UnstableConcoctionSplash › Projectile (MoabExplode) › CollideExtraPierceReduction (Ddt)**: bloon Tag Ddt · extra Amount 3
- new **Attack (Unstable Concoction) › Filter › FilterMutatedTarget**: mutation Ids UnstableExplosion

> [!abstract]- Full stats at 030
> - **Tower** range 45
> - **Attack** camo ✗ · attack Through Walls yes
>   - **Weapon** cooldown 2s
>     - **Projectile** pierce 1
>       - **Splits into** fraction 1
>         - **Projectile (AcidSplash)** pierce 15
>           - **Damage** damage 1 · pops all types
>           - **Applies to bloon** layers ∞ · lasts 4.55s
>             - **Damage over time** damage 1 · pops all types · every 1.5
>           - **Bonus damage (Moabs)** +4 damage vs Moabs
>           - **Bonus damage (Moabs,Fortified)** +15 damage vs Moabs,Fortified · must Include All Tags yes
>           - **RemoveBloonModifiers** cleanse Fortified yes · bloon Tag Exclude List Moabs
>           - **AcidPool** lasts 0.05s · radius If Misses 7 · pierce 5
>           - **Lifetime** lasts 7s
>       - **Lifetime** lasts 5s
> - **Attack (Unstable Concoction)** camo ✗ · range 67.5 · attack Through Walls yes
>   - **Weapon** cooldown 6s
>     - **Projectile** pierce 1
>       - **Splits into** fraction 1
>         - **Projectile (UnstableSplash)** pierce 3
>           - **FilterMutatedTarget** mutation Ids UnstableExplosion
>           - **Lifetime** lasts 0.05s
>             - **FilterMutatedTarget** mutation Ids UnstableExplosion
>           - **Applies to bloon** layers 2 · lasts -1s
>             - **UnstableConcoctionSplash** pierce Override -1 · default Bloon Dmg 4 · boss To Moab Dmg 1000 · default Moab Dmg 20
>               - **Projectile (MoabExplode)** pierce 50
>                 - **Lifetime** lasts 0.05s
>                 - **CollideExtraPierceReduction (Moab)** bloon Tag Moab · extra Amount 1
>                 - **CollideExtraPierceReduction (Bfb)** bloon Tag Bfb · extra Amount 1
>                 - **CollideExtraPierceReduction (Zomg)** bloon Tag Zomg · extra Amount 3
>                 - **CollideExtraPierceReduction (Bad)** bloon Tag Bad · extra Amount 9
>                 - **CollideExtraPierceReduction (Ddt)** bloon Tag Ddt · extra Amount 3
>     - **FilterMutatedTarget** mutation Ids UnstableExplosion
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 4 · Transforming Tonic**
**$4,200** · E $3,570 · H $4,535 · I $5,040
Total $8,275 · XP to unlock 10,000
*Transformation ability: Turns Alchemist into powerful attack Monster for 20 seconds.*
%% col-break:68 %%
**Changes** (040)
- new **Ability (Transforming Tonic)**: cooldown 60s
- new **Ability (Transforming Tonic) › Activates attack**: turn Off Existing yes · end On Defeat Screen yes · lasts 20s
- new **Ability (Transforming Tonic) › Activates attack › Attack (Transformed Attack)**: camo ✗ · range 45 · attack Through Walls yes
- new **Ability (Transforming Tonic) › Activates attack › Attack (Transformed Attack) › Weapon (Transformed Weapon)**: cooldown 0.03s
- new **Ability (Transforming Tonic) › Activates attack › Attack (Transformed Attack) › Weapon (Transformed Weapon) › ParallelEmission**: count 1
- new **Ability (Transforming Tonic) › Activates attack › Attack (Transformed Attack) › Weapon (Transformed Weapon) › Projectile (Transformed Projectile)**: pierce 6
- new **Ability (Transforming Tonic) › Activates attack › Attack (Transformed Attack) › Weapon (Transformed Weapon) › Projectile (Transformed Projectile) › Travel**: speed 280 · lasts 0.6s
- new **Ability (Transforming Tonic) › Activates attack › Attack (Transformed Attack) › Weapon (Transformed Weapon) › Projectile (Transformed Projectile) › Damage**: damage 3 · can't damage Purple
- new **Ability (Transforming Tonic) › IncreaseRange**: multiplier 1 · addative 27 · end On Defeat Screen yes
- removed **Attack (Unstable Concoction) › Weapon › Projectile › Splits into › Projectile (UnstableSplash) › FilterMutatedTarget**
- removed **Attack (Unstable Concoction) › Weapon › Projectile › Splits into › Projectile (UnstableSplash) › Filter › FilterMutatedTarget**

> [!abstract]- Full stats at 040
> - **Tower** range 45
> - **Attack** camo ✗ · attack Through Walls yes
>   - **Weapon** cooldown 2s
>     - **Projectile** pierce 1
>       - **Splits into** fraction 1
>         - **Projectile (AcidSplash)** pierce 15
>           - **Damage** damage 1 · pops all types
>           - **Applies to bloon** layers ∞ · lasts 4.55s
>             - **Damage over time** damage 1 · pops all types · every 1.5
>           - **Bonus damage (Moabs)** +4 damage vs Moabs
>           - **Bonus damage (Moabs,Fortified)** +15 damage vs Moabs,Fortified · must Include All Tags yes
>           - **RemoveBloonModifiers** cleanse Fortified yes · bloon Tag Exclude List Moabs
>           - **AcidPool** lasts 0.05s · radius If Misses 7 · pierce 5
>           - **Lifetime** lasts 7s
>       - **Lifetime** lasts 5s
> - **Attack (Unstable Concoction)** camo ✗ · range 67.5 · attack Through Walls yes
>   - **Weapon** cooldown 6s
>     - **Projectile** pierce 1
>       - **Splits into** fraction 1
>         - **Projectile (UnstableSplash)** pierce 3
>           - **Lifetime** lasts 0.05s
>           - **Applies to bloon** layers 2 · lasts -1s
>             - **UnstableConcoctionSplash** pierce Override -1 · default Bloon Dmg 4 · boss To Moab Dmg 1000 · default Moab Dmg 20
>               - **Projectile (MoabExplode)** pierce 50
>                 - **Lifetime** lasts 0.05s
>                 - **CollideExtraPierceReduction (Moab)** bloon Tag Moab · extra Amount 1
>                 - **CollideExtraPierceReduction (Bfb)** bloon Tag Bfb · extra Amount 1
>                 - **CollideExtraPierceReduction (Zomg)** bloon Tag Zomg · extra Amount 3
>                 - **CollideExtraPierceReduction (Bad)** bloon Tag Bad · extra Amount 9
>                 - **CollideExtraPierceReduction (Ddt)** bloon Tag Ddt · extra Amount 3
>     - **FilterMutatedTarget** mutation Ids UnstableExplosion
> - **Ability (Transforming Tonic)** cooldown 60s
>   - **Activates attack** turn Off Existing yes · end On Defeat Screen yes · lasts 20s
>     - **Attack (Transformed Attack)** camo ✗ · range 45 · attack Through Walls yes
>       - **Weapon (Transformed Weapon)** cooldown 0.03s
>         - **ParallelEmission** count 1
>         - **Projectile (Transformed Projectile)** pierce 6
>           - **Travel** speed 280 · lasts 0.6s
>           - **Damage** damage 3 · can't damage Purple
>   - **IncreaseRange** multiplier 1 · addative 27 · end On Defeat Screen yes
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 5 · Total Transformation**
**$45,000** · E $38,250 · H $48,600 · I $54,000
Total $53,275 · XP to unlock 28,000
*Transforms five Monkeys nearby into crazy attack monsters for 20 seconds.*
%% col-break:68 %%
**Changes** (050)
- new **Ability (Total Transforming Tonic)**: cooldown 40s
- new **Ability (Total Transforming Tonic) › MorphTower**: mutate All yes · max Tier 3 · max Cost ∞ · max Towers 5 · affect List DartMonkey,IceMonkey,BoomerangMonkey,EngineerMonkey,NinjaMonkey,Alchemist,Druid,SuperMonkey,WizardMonkey,Dartling,SniperMonkey,GlueGunner,Mermonkey,Desperado,Skywarden · affect List Array DartMonkey, IceMonkey, BoomerangMonkey, EngineerMonkey, NinjaMonkey, Alchemist, Druid, SuperMonkey, WizardMonkey, Dartling, SniperMonkey, GlueGunner, Mermonkey, Desperado, Skywarden · reset On Defeat Screen yes · ignore With Mutators MonkeyFanClub,MonkeyFanClubPlasma · ignore With Mutators List MonkeyFanClub, MonkeyFanClubPlasma · lasts 20s
- new **Ability (Total Transforming Tonic) › MorphTower › Tower (TransformedBaseMonkey)**: tower TransformedBaseMonkey
- new **Ability (Total Transforming Tonic) › Activates attack**: turn Off Existing yes · end On Defeat Screen yes · lasts 20s
- new **Ability (Total Transforming Tonic) › Activates attack › Attack (Transformed Attack)**: camo ✗ · range 45 · attack Through Walls yes
- new **Ability (Total Transforming Tonic) › Activates attack › Attack (Transformed Attack) › Weapon (Transformed Weapon)**: cooldown 0.03s
- new **Ability (Total Transforming Tonic) › Activates attack › Attack (Transformed Attack) › Weapon (Transformed Weapon) › ParallelEmission**: count 1
- new **Ability (Total Transforming Tonic) › Activates attack › Attack (Transformed Attack) › Weapon (Transformed Weapon) › Projectile (Transformed Projectile)**: pierce 6
- new **Ability (Total Transforming Tonic) › Activates attack › Attack (Transformed Attack) › Weapon (Transformed Weapon) › Projectile (Transformed Projectile) › Travel**: speed 280 · lasts 0.6s
- new **Ability (Total Transforming Tonic) › Activates attack › Attack (Transformed Attack) › Weapon (Transformed Weapon) › Projectile (Transformed Projectile) › Damage**: damage 3 · can't damage Purple
- new **Ability (Total Transforming Tonic) › IncreaseRange**: multiplier 1 · addative 27 · end On Defeat Screen yes
- removed **Ability (Transforming Tonic)**
- removed **Ability (Transforming Tonic) › Activates attack**
- removed **Ability (Transforming Tonic) › Activates attack › Attack (Transformed Attack)**
- removed **Ability (Transforming Tonic) › Activates attack › Attack (Transformed Attack) › Weapon (Transformed Weapon)**
- removed **Ability (Transforming Tonic) › Activates attack › Attack (Transformed Attack) › Weapon (Transformed Weapon) › ParallelEmission**
- removed **Ability (Transforming Tonic) › Activates attack › Attack (Transformed Attack) › Weapon (Transformed Weapon) › Projectile (Transformed Projectile)**
- removed **Ability (Transforming Tonic) › Activates attack › Attack (Transformed Attack) › Weapon (Transformed Weapon) › Projectile (Transformed Projectile) › Travel**
- removed **Ability (Transforming Tonic) › Activates attack › Attack (Transformed Attack) › Weapon (Transformed Weapon) › Projectile (Transformed Projectile) › Damage**
- removed **Ability (Transforming Tonic) › IncreaseRange**

> [!abstract]- Full stats at 050
> - **Tower** range 45
> - **Attack** camo ✗ · attack Through Walls yes
>   - **Weapon** cooldown 2s
>     - **Projectile** pierce 1
>       - **Splits into** fraction 1
>         - **Projectile (AcidSplash)** pierce 15
>           - **Damage** damage 1 · pops all types
>           - **Applies to bloon** layers ∞ · lasts 4.55s
>             - **Damage over time** damage 1 · pops all types · every 1.5
>           - **Bonus damage (Moabs)** +4 damage vs Moabs
>           - **Bonus damage (Moabs,Fortified)** +15 damage vs Moabs,Fortified · must Include All Tags yes
>           - **RemoveBloonModifiers** cleanse Fortified yes · bloon Tag Exclude List Moabs
>           - **AcidPool** lasts 0.05s · radius If Misses 7 · pierce 5
>           - **Lifetime** lasts 7s
>       - **Lifetime** lasts 5s
> - **Attack (Unstable Concoction)** camo ✗ · range 67.5 · attack Through Walls yes
>   - **Weapon** cooldown 6s
>     - **Projectile** pierce 1
>       - **Splits into** fraction 1
>         - **Projectile (UnstableSplash)** pierce 3
>           - **Lifetime** lasts 0.05s
>           - **Applies to bloon** layers 2 · lasts -1s
>             - **UnstableConcoctionSplash** pierce Override -1 · default Bloon Dmg 4 · boss To Moab Dmg 1000 · default Moab Dmg 20
>               - **Projectile (MoabExplode)** pierce 50
>                 - **Lifetime** lasts 0.05s
>                 - **CollideExtraPierceReduction (Moab)** bloon Tag Moab · extra Amount 1
>                 - **CollideExtraPierceReduction (Bfb)** bloon Tag Bfb · extra Amount 1
>                 - **CollideExtraPierceReduction (Zomg)** bloon Tag Zomg · extra Amount 3
>                 - **CollideExtraPierceReduction (Bad)** bloon Tag Bad · extra Amount 9
>                 - **CollideExtraPierceReduction (Ddt)** bloon Tag Ddt · extra Amount 3
>     - **FilterMutatedTarget** mutation Ids UnstableExplosion
> - **Ability (Total Transforming Tonic)** cooldown 40s
>   - **MorphTower** mutate All yes · max Tier 3 · max Cost ∞ · max Towers 5 · affect List DartMonkey,IceMonkey,BoomerangMonkey,EngineerMonkey,NinjaMonkey,Alchemist,Druid,SuperMonkey,WizardMonkey,Dartling,SniperMonkey,GlueGunner,Mermonkey,Desperado,Skywarden · affect List Array DartMonkey, IceMonkey, BoomerangMonkey, EngineerMonkey, NinjaMonkey, Alchemist, Druid, SuperMonkey, WizardMonkey, Dartling, SniperMonkey, GlueGunner, Mermonkey, Desperado, Skywarden · reset On Defeat Screen yes · ignore With Mutators MonkeyFanClub,MonkeyFanClubPlasma · ignore With Mutators List MonkeyFanClub, MonkeyFanClubPlasma · lasts 20s
>     - **Tower (TransformedBaseMonkey)** tower TransformedBaseMonkey
>   - **Activates attack** turn Off Existing yes · end On Defeat Screen yes · lasts 20s
>     - **Attack (Transformed Attack)** camo ✗ · range 45 · attack Through Walls yes
>       - **Weapon (Transformed Weapon)** cooldown 0.03s
>         - **ParallelEmission** count 1
>         - **Projectile (Transformed Projectile)** pierce 6
>           - **Travel** speed 280 · lasts 0.6s
>           - **Damage** damage 3 · can't damage Purple
>   - **IncreaseRange** multiplier 1 · addative 27 · end On Defeat Screen yes
%% col-end %%

## Path 3

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 1 · Faster Throwing**
**$650** · E $555 · H $700 · I $780
Total $1,200 · XP to unlock 145
*Throws potions and attacks faster.*
%% col-break:68 %%
**Changes** (001)
- **Attack › Weapon**: cooldown 2s → cooldown 1.6s
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 2 · Acid Pool**
**$450** · E $385 · H $485 · I $540
Total $1,650 · XP to unlock 700
*Every few attacks spills an acid pool on the track, and if no Bloons are nearby Alchemist can drench nearby track with acid.*
%% col-break:68 %%
**Changes** (002)
- new **Attack › Weapon › Emission › AcidPoolEmission**: always Pool On Count 5
- new **Attack › Weapon › Emission › AcidPoolEmission #2**: always Pool On Count 5
- **Attack › Weapon › Projectile › Splits into › Projectile (AcidSplash) › AcidPool**: lifespan If Misses 6.95
- new **Attack › Weapon › Projectile › Splits into › Emission › AcidPoolEmission**: always Pool On Count 5
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 3 · Lead to Gold**
**$1,000** · E $850 · H $1,080 · I $1,200
Total $2,650 · XP to unlock 2,000
*Converts Lead Bloons to GOLD! Special solvents do extra damage to Lead Bloons, destroying them in one shot and generating cash.*
%% col-break:68 %%
**Changes** (003)
- new **Attack › Weapon › Projectile › Splits into › Projectile (AcidSplash) › Applies to bloon › Damage over time › Bonus damage (Lead, Ddt)**: +9 damage vs Lead, Ddt
- new **Attack › Weapon › Projectile › Splits into › Projectile (AcidSplash) › Bonus damage (Lead, Ddt)**: +9 damage vs Lead, Ddt
- new **Attack › Weapon › Projectile › Splits into › Projectile (AcidSplash) › Applies to bloon (LeadToGold)**: layers 1 · lasts -1s
- new **Attack › Weapon › Projectile › Splits into › Projectile (AcidSplash) › Applies to bloon (LeadToGold) › FilterWithTag**: tag Lead
- new **Attack › Weapon › Projectile › Splits into › Projectile (AcidSplash) › Applies to bloon (LeadToGold) › GiveCashOnPop**: flat Cash Amount 50 · lasts 1s · allow Double Cash yes

> [!abstract]- Full stats at 003
> - **Tower** range 45
> - **Attack** camo ✗ · attack Through Walls yes
>   - **Weapon** cooldown 1.6s
>       - **AcidPoolEmission** always Pool On Count 5
>       - **AcidPoolEmission #2** always Pool On Count 5
>     - **Projectile** pierce 1
>       - **Splits into** fraction 1
>         - **Projectile (AcidSplash)** pierce 15
>           - **Damage** damage 1 · pops all types
>           - **Applies to bloon** layers ∞ · lasts 4.05s
>             - **Damage over time** damage 1 · pops all types · every 2
>               - **Bonus damage (Lead, Ddt)** +9 damage vs Lead, Ddt
>           - **AcidPool** lasts 0.05s · lifespan If Misses 6.95 · radius If Misses 7 · pierce 5
>           - **Lifetime** lasts 7s
>           - **Bonus damage (Lead, Ddt)** +9 damage vs Lead, Ddt
>           - **Applies to bloon (LeadToGold)** layers 1 · lasts -1s
>             - **FilterWithTag** tag Lead
>             - **GiveCashOnPop** flat Cash Amount 50 · lasts 1s · allow Double Cash yes
>           - **AcidPoolEmission** always Pool On Count 5
>       - **Lifetime** lasts 5s
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 4 · Rubber to Gold**
**$2,750** · E $2,340 · H $2,970 · I $3,300
Total $5,400 · XP to unlock 8,500
*Converts all Bloons partially into gold, disabling Bloon immunity and getting more cash per pop from affected Bloons.*
%% col-break:68 %%
**Changes** (004)
- new **Attack (RubberToGoldAttack)**: camo ✗ · attack Through Walls yes
- new **Attack (RubberToGoldAttack) › Weapon**: cooldown 2s
- new **Attack (RubberToGoldAttack) › Weapon › Projectile**: pierce ∞
- new **Attack (RubberToGoldAttack) › Weapon › Projectile › Splits into**: fraction 1
- new **Attack (RubberToGoldAttack) › Weapon › Projectile › Splits into › Projectile (RubberSplash)**: pierce 15
- new **Attack (RubberToGoldAttack) › Weapon › Projectile › Splits into › Projectile (RubberSplash) › FilterMutatedTarget**: mutation Ids RubberToGold
- new **Attack (RubberToGoldAttack) › Weapon › Projectile › Splits into › Projectile (RubberSplash) › FilterOutTag**: tag Bad
- new **Attack (RubberToGoldAttack) › Weapon › Projectile › Splits into › Projectile (RubberSplash) › Lifetime**: lasts 0.05s
- new **Attack (RubberToGoldAttack) › Weapon › Projectile › Splits into › Projectile (RubberSplash) › Filter › FilterMutatedTarget**: mutation Ids RubberToGold
- new **Attack (RubberToGoldAttack) › Weapon › Projectile › Splits into › Projectile (RubberSplash) › Filter › FilterOutTag**: tag Bad
- new **Attack (RubberToGoldAttack) › Weapon › Projectile › Splits into › Projectile (RubberSplash) › Applies to bloon**: layers ∞ · lasts 14s
- new **Attack (RubberToGoldAttack) › Weapon › Projectile › Splits into › Projectile (RubberSplash) › Applies to bloon › GiveCashOnPop**: cash Multiplier 1 · allow Double Cash yes
- new **Attack (RubberToGoldAttack) › Weapon › Projectile › Splits into › Projectile (RubberSplash) › RemoveBloonTypeModifier**: lasts 14s · layers ∞ · bloon Properties To Remove 15
- new **Attack (RubberToGoldAttack) › Filter › FilterMutatedTarget**: mutation Ids RubberToGold
- new **Attack (RubberToGoldAttack) › Filter › FilterOutTag**: tag Bad

> [!abstract]- Full stats at 004
> - **Tower** range 45
> - **Attack** camo ✗ · attack Through Walls yes
>   - **Weapon** cooldown 1.6s
>       - **AcidPoolEmission** always Pool On Count 5
>       - **AcidPoolEmission #2** always Pool On Count 5
>     - **Projectile** pierce 1
>       - **Splits into** fraction 1
>         - **Projectile (AcidSplash)** pierce 15
>           - **Damage** damage 1 · pops all types
>           - **Applies to bloon** layers ∞ · lasts 4.05s
>             - **Damage over time** damage 1 · pops all types · every 2
>               - **Bonus damage (Lead, Ddt)** +9 damage vs Lead, Ddt
>           - **AcidPool** lasts 0.05s · lifespan If Misses 6.95 · radius If Misses 7 · pierce 5
>           - **Lifetime** lasts 7s
>           - **Bonus damage (Lead, Ddt)** +9 damage vs Lead, Ddt
>           - **Applies to bloon (LeadToGold)** layers 1 · lasts -1s
>             - **FilterWithTag** tag Lead
>             - **GiveCashOnPop** flat Cash Amount 50 · lasts 1s · allow Double Cash yes
>           - **AcidPoolEmission** always Pool On Count 5
>       - **Lifetime** lasts 5s
> - **Attack (RubberToGoldAttack)** camo ✗ · attack Through Walls yes
>   - **Weapon** cooldown 2s
>     - **Projectile** pierce ∞
>       - **Splits into** fraction 1
>         - **Projectile (RubberSplash)** pierce 15
>           - **FilterMutatedTarget** mutation Ids RubberToGold
>           - **FilterOutTag** tag Bad
>           - **Lifetime** lasts 0.05s
>             - **FilterMutatedTarget** mutation Ids RubberToGold
>             - **FilterOutTag** tag Bad
>           - **Applies to bloon** layers ∞ · lasts 14s
>             - **GiveCashOnPop** cash Multiplier 1 · allow Double Cash yes
>           - **RemoveBloonTypeModifier** lasts 14s · layers ∞ · bloon Properties To Remove 15
>     - **FilterMutatedTarget** mutation Ids RubberToGold
>     - **FilterOutTag** tag Bad
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 5 · Bloon Master Alchemist**
**$40,000** · E $34,000 · H $43,200 · I $48,000
Total $45,400 · XP to unlock 24,000
*Secret shrink potion converts all affected Bloons to Red Bloons.*
%% col-break:68 %%
**Changes** (005)
- new **Attack (RubberToGoldAttack) › Filter › FilterMutatedTarget (rubberfilter)**: mutation Ids RubberToGold
- new **Attack (ShrinkPotion)**: camo ✗ · range 999 · attack Through Walls yes
- new **Attack (ShrinkPotion) › Weapon**: cooldown 10s
- new **Attack (ShrinkPotion) › Weapon › Projectile**: pierce 1
- new **Attack (ShrinkPotion) › Weapon › Projectile › Splits into**: fraction 1
- new **Attack (ShrinkPotion) › Weapon › Projectile › Splits into › Projectile (ShrinkSplash)**: pierce 200
- new **Attack (ShrinkPotion) › Weapon › Projectile › Splits into › Projectile (ShrinkSplash) › Lifetime**: lasts 0.05s
- new **Attack (ShrinkPotion) › Weapon › Projectile › Splits into › Projectile (ShrinkSplash) › MorphBloon**: bloon Id Red
- new **Attack (ShrinkPotion) › Weapon › Projectile › Splits into › Projectile (ShrinkSplash) › CollideExtraPierceReduction (MoabPierceReduction)**: bloon Tag Moab · extra Amount 19
- new **Attack (ShrinkPotion) › Weapon › Projectile › Splits into › Projectile (ShrinkSplash) › CollideExtraPierceReduction (BfbPierceReduction)**: bloon Tag Bfb · extra Amount 49
- new **Attack (ShrinkPotion) › Weapon › Projectile › Splits into › Projectile (ShrinkSplash) › CollideExtraPierceReduction (DdtPierceReduction)**: bloon Tag Ddt · extra Amount 49
- new **Attack (ShrinkPotion) › Weapon › Projectile › Splits into › Projectile (ShrinkSplash) › CollideExtraPierceReduction (ZomgPierceReduction)**: bloon Tag Zomg · extra Amount 99
- new **Attack (ShrinkPotion) › Filter › FilterOutTag**: tag Bad
- removed **Attack (RubberToGoldAttack) › Filter › FilterMutatedTarget**

> [!abstract]- Full stats at 005
> - **Tower** range 45
> - **Attack** camo ✗ · attack Through Walls yes
>   - **Weapon** cooldown 1.6s
>       - **AcidPoolEmission** always Pool On Count 5
>       - **AcidPoolEmission #2** always Pool On Count 5
>     - **Projectile** pierce 1
>       - **Splits into** fraction 1
>         - **Projectile (AcidSplash)** pierce 15
>           - **Damage** damage 1 · pops all types
>           - **Applies to bloon** layers ∞ · lasts 4.05s
>             - **Damage over time** damage 1 · pops all types · every 2
>               - **Bonus damage (Lead, Ddt)** +9 damage vs Lead, Ddt
>           - **AcidPool** lasts 0.05s · lifespan If Misses 6.95 · radius If Misses 7 · pierce 5
>           - **Lifetime** lasts 7s
>           - **Bonus damage (Lead, Ddt)** +9 damage vs Lead, Ddt
>           - **Applies to bloon (LeadToGold)** layers 1 · lasts -1s
>             - **FilterWithTag** tag Lead
>             - **GiveCashOnPop** flat Cash Amount 50 · lasts 1s · allow Double Cash yes
>           - **AcidPoolEmission** always Pool On Count 5
>       - **Lifetime** lasts 5s
> - **Attack (RubberToGoldAttack)** camo ✗ · attack Through Walls yes
>   - **Weapon** cooldown 2s
>     - **Projectile** pierce ∞
>       - **Splits into** fraction 1
>         - **Projectile (RubberSplash)** pierce 15
>           - **FilterMutatedTarget** mutation Ids RubberToGold
>           - **FilterOutTag** tag Bad
>           - **Lifetime** lasts 0.05s
>             - **FilterMutatedTarget** mutation Ids RubberToGold
>             - **FilterOutTag** tag Bad
>           - **Applies to bloon** layers ∞ · lasts 14s
>             - **GiveCashOnPop** cash Multiplier 1 · allow Double Cash yes
>           - **RemoveBloonTypeModifier** lasts 14s · layers ∞ · bloon Properties To Remove 15
>     - **FilterMutatedTarget (rubberfilter)** mutation Ids RubberToGold
>     - **FilterOutTag** tag Bad
> - **Attack (ShrinkPotion)** camo ✗ · range 999 · attack Through Walls yes
>   - **Weapon** cooldown 10s
>     - **Projectile** pierce 1
>       - **Splits into** fraction 1
>         - **Projectile (ShrinkSplash)** pierce 200
>           - **Lifetime** lasts 0.05s
>           - **MorphBloon** bloon Id Red
>           - **CollideExtraPierceReduction (MoabPierceReduction)** bloon Tag Moab · extra Amount 19
>           - **CollideExtraPierceReduction (BfbPierceReduction)** bloon Tag Bfb · extra Amount 49
>           - **CollideExtraPierceReduction (DdtPierceReduction)** bloon Tag Ddt · extra Amount 49
>           - **CollideExtraPierceReduction (ZomgPierceReduction)** bloon Tag Zomg · extra Amount 99
>     - **FilterOutTag** tag Bad
%% col-end %%
