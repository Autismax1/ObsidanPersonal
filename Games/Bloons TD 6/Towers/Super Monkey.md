---
tags:
  - btd6/tower
  - btd6/tower/magic
category: "Magic"
cost: 2500
cost_hard: 2700
range: 50
damage: 1
pierce: 1
cooldown: 0.045
camo: false
cant_damage:
  - Lead
  - Frozen
path_1:
  - Laser Blasts
  - Plasma Blasts
  - Sun Avatar
  - Sun Temple
  - True Sun God
path_2:
  - Super Range
  - Epic Range
  - Robo Monkey
  - Tech Terror
  - The Anti-Bloon
path_3:
  - Knockback
  - Ultravision
  - Dark Knight
  - Dark Champion
  - Legend of the Night
paragon: ""
---

# Super Monkey

[[Bloons TD 6]] › [[Towers]] · **Magic** · game data v57.4

> [!summary] At a glance
> *Throws hundreds of darts at hypersonic speed with a huge attack range.*
> **Cost** **$2,500** · E $2,125 · H $2,700 · I $3,000 ([[Costs and XP|difficulty prices]])
> **Placed on** land · **Range** 50 · **Damage** 1 · **Pierce** 1 · **Cooldown** 0.045s · **Camo** ✗ · **Can't damage** Lead, Frozen ([[Damage and Immunities|types]])

%% col-start %%
%% col-break:50,b:blue-soft,sb:1,bc:blue %%
**Base stats** (0-0-0)
- **Tower** range 50
- **Attack** camo ✗
  - **Weapon** cooldown 0.045s
    - **RandomArcEmission** count 1 · random Angle 8 · start Offset 1
    - **Projectile** pierce 1
      - **Travel** speed 250 · lasts 0.6s
      - **Damage** damage 1 · can't damage Lead, Frozen
%% col-break:50,b:green-soft,sb:1,bc:green %%
**Upgrades** (Medium price, cumulative incl. tower)
- **Path 1** Laser Blasts $2,000 → Plasma Blasts $2,500 → Sun Avatar $20,000 → Sun Temple $100,000 → True Sun God $500,000
  total for 500: $627,000
- **Path 2** Super Range $1,500 → Epic Range $1,900 → Robo Monkey $7,500 → Tech Terror $25,000 → The Anti-Bloon $70,000
  total for 050: $108,400
- **Path 3** Knockback $3,000 → Ultravision $1,200 → Dark Knight $5,600 → Dark Champion $55,555 → Legend of the Night $165,650
  total for 005: $233,505
%% col-end %%

Stats below are each tier on its own path (crosspaths change them further; the game shows those). Values: range in game units, cooldown in seconds between attacks, speed in units/s. Read [[Reading Stat Blocks]] for the terms.

## Path 1

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 1 · Laser Blasts**
**$2,000** · E $1,700 · H $2,160 · I $2,400
Total $4,500 · XP to unlock 500
*Shoots powerful blasts of laser instead of darts.*
%% col-break:68 %%
**Changes** (100)
- **Attack › Weapon › Projectile**: pierce 1 → pierce 2
- **Attack › Weapon › Projectile › Damage**: can't damage Lead, Frozen → can't damage Lead, Purple
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 2 · Plasma Blasts**
**$2,500** · E $2,125 · H $2,700 · I $3,000
Total $7,000 · XP to unlock 2,200
*Plasma vaporizes almost everything it touches.*
%% col-break:68 %%
**Changes** (200)
- **Attack › Weapon**: cooldown 0.045s → cooldown 0.03s
- **Attack › Weapon › Projectile › Damage**: can't damage Lead, Purple → can't damage Purple
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 3 · Sun Avatar**
**$20,000** · E $17,000 · H $21,600 · I $24,000
Total $27,000 · XP to unlock 7,000
*Channels power from the core of the Sun.*
%% col-break:68 %%
**Changes** (300)
- **Attack › Weapon › RandomArcEmission**: spread 30° · count 1 → count 3
- **Attack › Weapon › Projectile**: pierce 2 → pierce 6
- **Attack › Weapon › Projectile › Travel**: speed 250 → speed 500

> [!abstract]- Full stats at 300
> - **Tower** range 50
> - **Attack** camo ✗
>   - **Weapon** cooldown 0.03s
>     - **RandomArcEmission** spread 30° · count 3 · random Angle 8 · start Offset 1
>     - **Projectile** pierce 6
>       - **Travel** speed 500 · lasts 0.6s
>       - **Damage** damage 1 · can't damage Purple
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 4 · Sun Temple**
**$100,000** · E $85,000 · H $108,000 · I $120,000
Total $127,000 · XP to unlock 50,000
*Tower sacrifices enhance and modify the Temple's attacks.*
%% col-break:68 %%
**Changes** (400)
- **Tower**: range 50 → range 65
- **Attack**: attack Through Walls yes
- **Attack › Weapon**: cooldown 0.03s → cooldown 0.05s
- **Attack › Weapon › RandomArcEmission**: count 3 → count 1 · ~~spread 30°~~
- **Attack › Weapon › Projectile**: pierce 6 → pierce 20
- new **Attack › Weapon › Projectile › Wind**: distance Max ∞ · speed Multiplier 1
- **Attack › Weapon › Projectile › Damage**: damage 1 → damage 5 · ~~can't damage Purple~~
- new **MonkeyTemple**: tower Group Count 3 · upgrade Animation 2 · weapon Delay 4 · temple Id Temple · hero Overlap YAdjustment 7
- new **TempleTowerMutatorGroupTierOne (Primary_10001) › AddAttackTowerMutator**: lasts -1s
- new **TempleTowerMutatorGroupTierOne (Primary_10001) › AddAttackTowerMutator › CheckTempleUnderLevel**: temple Type Temple
- new **TempleTowerMutatorGroupTierOne (Primary_10001) › AddAttackTowerMutator › Attack (GoldenGlaives)**: camo ✗ · range 65 · attack Through Walls yes
- new **TempleTowerMutatorGroupTierOne (Primary_10001) › AddAttackTowerMutator › Attack (GoldenGlaives) › Weapon**: cooldown 1.3s
- new **TempleTowerMutatorGroupTierOne (Primary_10001) › AddAttackTowerMutator › Attack (GoldenGlaives) › Weapon › Projectile**: pierce 50
- new **TempleTowerMutatorGroupTierOne (Primary_10001) › AddAttackTowerMutator › Attack (GoldenGlaives) › Weapon › Projectile › Bounces to new target**: distance 150 · max Bounces ∞
- new **TempleTowerMutatorGroupTierOne (Primary_10001) › AddAttackTowerMutator › Attack (GoldenGlaives) › Weapon › Projectile › Damage**: damage 50
- new **TempleTowerMutatorGroupTierOne (Primary_10001) › AddAttackTowerMutator › Attack (GoldenGlaives) › Weapon › Projectile › FollowPath**: path 0, 0, 0, 4.663, 17.84, 0, 7.93, 33.93, 0, 9.912, 48.33, 0, 10.73, 61.09, 0, 10.48, 72.27, 0, 9.297, 81.92, 0, 7.284, 90.08, 0, 4.556, 96.81, 0, 1.228, 102.2, 0, -2.588, 106.2, 0, -6.777, 109, 0, -11.22, 110.5, 0, -15.82, 110.9, 0, -20.44, 110.1, 0, -24.99, 108.3, 0, -29.34, 105.5, 0, -33.37, 101.7, 0, -36.99, 97.06, 0, -40.07, 91.52, 0, -42.49, 85.19, 0, -44.16, 78.1, 0, -44.94, 70.31, 0, -44.73, 61.89, 0, -43.42, 52.87, 0, -40.88, 43.3, 0, -37.01, 33.25, 0, -31.7, 22.77, 0, -24.82, 11.9, 0, -16.27, 0.7, 0 · destroy At End Of Path yes · speed 250
- new **TempleTowerMutatorGroupTierOne (Primary_10001) › AddAttackTowerMutator › Attack (GoldenGlaives) › Weapon › Projectile › Travel**: speed 250 · lasts 2s
- new **TempleTowerMutatorGroupTierOne (Primary_15001) › ReloadTimeTowerMutator**: multiplier 0.1 · lasts -1s
- new **TempleTowerMutatorGroupTierOne (Primary_15001) › ReloadTimeTowerMutator › CheckTempleUnderLevel**: temple Type Temple
- new **TempleTowerMutatorGroupTierOne (Primary_20001) › AddAttackTowerMutator**: lasts -1s
- new **TempleTowerMutatorGroupTierOne (Primary_20001) › AddAttackTowerMutator › CheckTempleUnderLevel**: temple Type Temple
- new **TempleTowerMutatorGroupTierOne (Primary_20001) › AddAttackTowerMutator › Attack (GoldenGlaivesV2)**: camo ✗ · range 65 · attack Through Walls yes
- new **TempleTowerMutatorGroupTierOne (Primary_20001) › AddAttackTowerMutator › Attack (GoldenGlaivesV2) › Weapon**: cooldown 0.8s
- new **TempleTowerMutatorGroupTierOne (Primary_20001) › AddAttackTowerMutator › Attack (GoldenGlaivesV2) › Weapon › Projectile**: pierce 50
- new **TempleTowerMutatorGroupTierOne (Primary_20001) › AddAttackTowerMutator › Attack (GoldenGlaivesV2) › Weapon › Projectile › Bounces to new target**: distance 150 · max Bounces ∞
- new **TempleTowerMutatorGroupTierOne (Primary_20001) › AddAttackTowerMutator › Attack (GoldenGlaivesV2) › Weapon › Projectile › Damage**: damage 100
- new **TempleTowerMutatorGroupTierOne (Primary_20001) › AddAttackTowerMutator › Attack (GoldenGlaivesV2) › Weapon › Projectile › FollowPath**: path 0, 0, 0, 4.663, 17.84, 0, 7.93, 33.93, 0, 9.912, 48.33, 0, 10.73, 61.09, 0, 10.48, 72.27, 0, 9.297, 81.92, 0, 7.284, 90.08, 0, 4.556, 96.81, 0, 1.228, 102.2, 0, -2.588, 106.2, 0, -6.777, 109, 0, -11.22, 110.5, 0, -15.82, 110.9, 0, -20.44, 110.1, 0, -24.99, 108.3, 0, -29.34, 105.5, 0, -33.37, 101.7, 0, -36.99, 97.06, 0, -40.07, 91.52, 0, -42.49, 85.19, 0, -44.16, 78.1, 0, -44.94, 70.31, 0, -44.73, 61.89, 0, -43.42, 52.87, 0, -40.88, 43.3, 0, -37.01, 33.25, 0, -31.7, 22.77, 0, -24.82, 11.9, 0, -16.27, 0.7, 0 · destroy At End Of Path yes · speed 250
- new **TempleTowerMutatorGroupTierOne (Primary_20001) › AddAttackTowerMutator › Attack (GoldenGlaivesV2) › Weapon › Projectile › Travel**: speed 250 · lasts 2s
- new **TempleTowerMutatorGroupTierOne (Primary_25001) › ReloadTimeTowerMutator**: multiplier 0.2 · lasts -1s
- new **TempleTowerMutatorGroupTierOne (Primary_25001) › ReloadTimeTowerMutator › CheckTempleUnderLevel**: temple Type Temple
- new **TempleTowerMutatorGroupTierOne (Primary_30001) › AddAttackTowerMutator**: lasts -1s
- new **TempleTowerMutatorGroupTierOne (Primary_30001) › AddAttackTowerMutator › CheckTempleUnderLevel**: temple Type Temple
- new **TempleTowerMutatorGroupTierOne (Primary_30001) › AddAttackTowerMutator › Attack (BladeShooter)**: camo ✗ · range 65 · attack Through Walls yes
- new **TempleTowerMutatorGroupTierOne (Primary_30001) › AddAttackTowerMutator › Attack (BladeShooter) › Weapon**: cooldown 2s
- new **TempleTowerMutatorGroupTierOne (Primary_30001) › AddAttackTowerMutator › Attack (BladeShooter) › Weapon › Emission**: spread 360° · count 8
- new **TempleTowerMutatorGroupTierOne (Primary_30001) › AddAttackTowerMutator › Attack (BladeShooter) › Weapon › Projectile**: pierce 100
- new **TempleTowerMutatorGroupTierOne (Primary_30001) › AddAttackTowerMutator › Attack (BladeShooter) › Weapon › Projectile › Damage**: damage 100
- new **TempleTowerMutatorGroupTierOne (Primary_30001) › AddAttackTowerMutator › Attack (BladeShooter) › Weapon › Projectile › Travel**: speed 160 · lasts 2.188s
- new **TempleTowerMutatorGroupTierOne (Primary_35001) › ReloadTimeTowerMutator**: multiplier 0.3 · lasts -1s
- new **TempleTowerMutatorGroupTierOne (Primary_35001) › ReloadTimeTowerMutator › CheckTempleUnderLevel**: temple Type Temple
- new **TempleTowerMutatorGroupTierOne (Primary_40001) › AddAttackTowerMutator**: lasts -1s
- new **TempleTowerMutatorGroupTierOne (Primary_40001) › AddAttackTowerMutator › Attack (GoldenGlaivesV3)**: camo ✗ · range 65 · attack Through Walls yes
- new **TempleTowerMutatorGroupTierOne (Primary_40001) › AddAttackTowerMutator › Attack (GoldenGlaivesV3) › Weapon**: cooldown 0.5s
- new **TempleTowerMutatorGroupTierOne (Primary_40001) › AddAttackTowerMutator › Attack (GoldenGlaivesV3) › Weapon › Projectile**: pierce 50
- new **TempleTowerMutatorGroupTierOne (Primary_40001) › AddAttackTowerMutator › Attack (GoldenGlaivesV3) › Weapon › Projectile › Bounces to new target**: distance 150 · max Bounces ∞
- new **TempleTowerMutatorGroupTierOne (Primary_40001) › AddAttackTowerMutator › Attack (GoldenGlaivesV3) › Weapon › Projectile › Damage**: damage 150
- new **TempleTowerMutatorGroupTierOne (Primary_40001) › AddAttackTowerMutator › Attack (GoldenGlaivesV3) › Weapon › Projectile › FollowPath**: path 0, 0, 0, 4.663, 17.84, 0, 7.93, 33.93, 0, 9.912, 48.33, 0, 10.73, 61.09, 0, 10.48, 72.27, 0, 9.297, 81.92, 0, 7.284, 90.08, 0, 4.556, 96.81, 0, 1.228, 102.2, 0, -2.588, 106.2, 0, -6.777, 109, 0, -11.22, 110.5, 0, -15.82, 110.9, 0, -20.44, 110.1, 0, -24.99, 108.3, 0, -29.34, 105.5, 0, -33.37, 101.7, 0, -36.99, 97.06, 0, -40.07, 91.52, 0, -42.49, 85.19, 0, -44.16, 78.1, 0, -44.94, 70.31, 0, -44.73, 61.89, 0, -43.42, 52.87, 0, -40.88, 43.3, 0, -37.01, 33.25, 0, -31.7, 22.77, 0, -24.82, 11.9, 0, -16.27, 0.7, 0 · destroy At End Of Path yes · speed 250
- new **TempleTowerMutatorGroupTierOne (Primary_40001) › AddAttackTowerMutator › Attack (GoldenGlaivesV3) › Weapon › Projectile › Travel**: speed 250 · lasts 2s
- new **TempleTowerMutatorGroupTierOne (Primary_45001) › ReloadTimeTowerMutator**: multiplier 0.4 · lasts -1s
- new **TempleTowerMutatorGroupTierOne (Primary_50001) › AddAttackTowerMutator**: lasts -1s
- new **TempleTowerMutatorGroupTierOne (Primary_50001) › AddAttackTowerMutator › Attack (BladeShooterV2)**: camo ✗ · range 65 · attack Through Walls yes
- new **TempleTowerMutatorGroupTierOne (Primary_50001) › AddAttackTowerMutator › Attack (BladeShooterV2) › Weapon**: cooldown 1.5s
- new **TempleTowerMutatorGroupTierOne (Primary_50001) › AddAttackTowerMutator › Attack (BladeShooterV2) › Weapon › Emission**: spread 360° · count 8
- new **TempleTowerMutatorGroupTierOne (Primary_50001) › AddAttackTowerMutator › Attack (BladeShooterV2) › Weapon › Projectile**: pierce 200
- new **TempleTowerMutatorGroupTierOne (Primary_50001) › AddAttackTowerMutator › Attack (BladeShooterV2) › Weapon › Projectile › Damage**: damage 250
- new **TempleTowerMutatorGroupTierOne (Primary_50001) › AddAttackTowerMutator › Attack (BladeShooterV2) › Weapon › Projectile › Travel**: speed 160 · lasts 2.188s
- new **TempleTowerMutatorGroupTierOne (Military_10001) › AddAttackTowerMutator**: lasts -1s
- new **TempleTowerMutatorGroupTierOne (Military_10001) › AddAttackTowerMutator › CheckTempleUnderLevel**: temple Type Temple
- new **TempleTowerMutatorGroupTierOne (Military_10001) › AddAttackTowerMutator › Attack (BallisticMissile)**: camo ✗ · range ∞ · attack Through Walls yes
- new **TempleTowerMutatorGroupTierOne (Military_10001) › AddAttackTowerMutator › Attack (BallisticMissile) › Weapon**: cooldown 12s
- new **TempleTowerMutatorGroupTierOne (Military_10001) › AddAttackTowerMutator › Attack (BallisticMissile) › Weapon › Projectile**: max pierce 1 · pierce 1
- new **TempleTowerMutatorGroupTierOne (Military_10001) › AddAttackTowerMutator › Attack (BallisticMissile) › Weapon › Projectile › Travel**: speed 270 · lasts 7.407s
- new **TempleTowerMutatorGroupTierOne (Military_10001) › AddAttackTowerMutator › Attack (BallisticMissile) › Weapon › Projectile › Seeking**: distance ∞ · track New Targets yes · max Seek Angle 180 · turn Rate 360
- new **TempleTowerMutatorGroupTierOne (Military_10001) › AddAttackTowerMutator › Attack (BallisticMissile) › Weapon › Projectile › On hit › Projectile (Explosion)**: pierce 40
- new **TempleTowerMutatorGroupTierOne (Military_10001) › AddAttackTowerMutator › Attack (BallisticMissile) › Weapon › Projectile › On hit › Projectile (Explosion) › Lifetime**: lasts 0.05s
- new **TempleTowerMutatorGroupTierOne (Military_10001) › AddAttackTowerMutator › Attack (BallisticMissile) › Weapon › Projectile › On hit › Projectile (Explosion) › Damage**: damage 1
- new **TempleTowerMutatorGroupTierOne (Military_10001) › AddAttackTowerMutator › Attack (BallisticMissile) › Weapon › Projectile › On hit › Projectile (Explosion) › Bonus damage (Moabs)**: +1999 damage vs Moabs
- new **TempleTowerMutatorGroupTierOne (Military_10001) › AddAttackTowerMutator › Attack (BallisticMissile) › Filter › FilterWithTag**: moab Tag yes · tag Moabs · has Moab Tag yes
- new **TempleTowerMutatorGroupTierOne (Military_10001) › AddAttackTowerMutator › Attack (BallisticMissile) › AttackMinimumRange**: minimum Range 100
- new **TempleTowerMutatorGroupTierOne (Military_15001) › DamageTowerMutator**: damage 2 · lasts -1s
- new **TempleTowerMutatorGroupTierOne (Military_15001) › ProjectileSpeedTowerMutator**: speed Modifier 0.12 · lasts -1s
- new **TempleTowerMutatorGroupTierOne (Military_15001) › ProjectileSpeedTowerMutator › CheckTempleUnderLevel**: temple Type Temple
- new **TempleTowerMutatorGroupTierOne (Military_20001) › AddAttackTowerMutator**: lasts -1s
- new **TempleTowerMutatorGroupTierOne (Military_20001) › AddAttackTowerMutator › CheckTempleUnderLevel**: temple Type Temple
- new **TempleTowerMutatorGroupTierOne (Military_20001) › AddAttackTowerMutator › Attack (BallisticMissileV2)**: camo ✗ · range ∞ · attack Through Walls yes
- new **TempleTowerMutatorGroupTierOne (Military_20001) › AddAttackTowerMutator › Attack (BallisticMissileV2) › Weapon**: cooldown 6s
- new **TempleTowerMutatorGroupTierOne (Military_20001) › AddAttackTowerMutator › Attack (BallisticMissileV2) › Weapon › Projectile**: max pierce 1 · pierce 1
- new **TempleTowerMutatorGroupTierOne (Military_20001) › AddAttackTowerMutator › Attack (BallisticMissileV2) › Weapon › Projectile › Travel**: speed 270 · lasts 7.407s
- new **TempleTowerMutatorGroupTierOne (Military_20001) › AddAttackTowerMutator › Attack (BallisticMissileV2) › Weapon › Projectile › Seeking**: distance ∞ · track New Targets yes · max Seek Angle 180 · turn Rate 360
- new **TempleTowerMutatorGroupTierOne (Military_20001) › AddAttackTowerMutator › Attack (BallisticMissileV2) › Weapon › Projectile › On hit › Projectile (Explosion)**: pierce 40
- new **TempleTowerMutatorGroupTierOne (Military_20001) › AddAttackTowerMutator › Attack (BallisticMissileV2) › Weapon › Projectile › On hit › Projectile (Explosion) › Lifetime**: lasts 0.05s
- new **TempleTowerMutatorGroupTierOne (Military_20001) › AddAttackTowerMutator › Attack (BallisticMissileV2) › Weapon › Projectile › On hit › Projectile (Explosion) › Damage**: damage 1
- new **TempleTowerMutatorGroupTierOne (Military_20001) › AddAttackTowerMutator › Attack (BallisticMissileV2) › Weapon › Projectile › On hit › Projectile (Explosion) › Bonus damage (Moabs)**: +1999 damage vs Moabs
- new **TempleTowerMutatorGroupTierOne (Military_20001) › AddAttackTowerMutator › Attack (BallisticMissileV2) › Filter › FilterWithTag**: moab Tag yes · tag Moabs · has Moab Tag yes
- new **TempleTowerMutatorGroupTierOne (Military_20001) › AddAttackTowerMutator › Attack (BallisticMissileV2) › AttackMinimumRange**: minimum Range 100
- new **TempleTowerMutatorGroupTierOne (Military_25001) › DamageTowerMutator**: damage 2 · lasts -1s
- new **TempleTowerMutatorGroupTierOne (Military_25001) › ProjectileSpeedTowerMutator**: speed Modifier 0.24 · lasts -1s
- new **TempleTowerMutatorGroupTierOne (Military_25001) › ProjectileSpeedTowerMutator › CheckTempleUnderLevel**: temple Type Temple
- new **TempleTowerMutatorGroupTierOne (Military_30001) › AddAttackTowerMutator**: lasts -1s
- new **TempleTowerMutatorGroupTierOne (Military_30001) › AddAttackTowerMutator › CheckTempleUnderLevel**: temple Type Temple
- new **TempleTowerMutatorGroupTierOne (Military_30001) › AddAttackTowerMutator › Attack (PlaneSpawner1)**: camo ✓ · attack Through Walls yes
- new **TempleTowerMutatorGroupTierOne (Military_30001) › AddAttackTowerMutator › Attack (PlaneSpawner1) › Weapon**: fire Between Rounds yes · cooldown 2s
- new **TempleTowerMutatorGroupTierOne (Military_30001) › AddAttackTowerMutator › Attack (PlaneSpawner1) › Weapon › Projectile › Travel**: lasts NaNs
- new **TempleTowerMutatorGroupTierOne (Military_30001) › AddAttackTowerMutator › Attack (PlaneSpawner1) › Weapon › Projectile › CreateTower**: height 250 · position At Target yes
- new **TempleTowerMutatorGroupTierOne (Military_30001) › AddAttackTowerMutator › Attack (PlaneSpawner1) › Weapon › Projectile › CreateTower › Tower (SpectreA)**: tower SpectreA
- new **TempleTowerMutatorGroupTierOne (Military_30001) › AddAttackTowerMutator › Attack (PlaneSpawner1) › Weapon › SubTowerFilter**: base Sub Tower Id SpectreA · base Sub Tower Ids SpectreA · max Number Of Sub Towers 1 · check For Pre Existing yes
- new **TempleTowerMutatorGroupTierOne (Military_35001) › DamageTowerMutator**: damage 2 · lasts -1s
- new **TempleTowerMutatorGroupTierOne (Military_35001) › ProjectileSpeedTowerMutator**: speed Modifier 0.36 · lasts -1s
- new **TempleTowerMutatorGroupTierOne (Military_35001) › ProjectileSpeedTowerMutator › CheckTempleUnderLevel**: temple Type Temple
- new **TempleTowerMutatorGroupTierOne (Military_40001) › AddAttackTowerMutator**: lasts -1s
- new **TempleTowerMutatorGroupTierOne (Military_40001) › AddAttackTowerMutator › Attack (BallisticMissileV3)**: camo ✗ · range ∞ · attack Through Walls yes
- new **TempleTowerMutatorGroupTierOne (Military_40001) › AddAttackTowerMutator › Attack (BallisticMissileV3) › Weapon**: cooldown 3s
- new **TempleTowerMutatorGroupTierOne (Military_40001) › AddAttackTowerMutator › Attack (BallisticMissileV3) › Weapon › Projectile**: max pierce 1 · pierce 1
- new **TempleTowerMutatorGroupTierOne (Military_40001) › AddAttackTowerMutator › Attack (BallisticMissileV3) › Weapon › Projectile › Travel**: speed 270 · lasts 7.407s
- new **TempleTowerMutatorGroupTierOne (Military_40001) › AddAttackTowerMutator › Attack (BallisticMissileV3) › Weapon › Projectile › Seeking**: distance ∞ · track New Targets yes · max Seek Angle 180 · turn Rate 360
- new **TempleTowerMutatorGroupTierOne (Military_40001) › AddAttackTowerMutator › Attack (BallisticMissileV3) › Weapon › Projectile › On hit › Projectile (Explosion)**: pierce 40
- new **TempleTowerMutatorGroupTierOne (Military_40001) › AddAttackTowerMutator › Attack (BallisticMissileV3) › Weapon › Projectile › On hit › Projectile (Explosion) › Lifetime**: lasts 0.05s
- new **TempleTowerMutatorGroupTierOne (Military_40001) › AddAttackTowerMutator › Attack (BallisticMissileV3) › Weapon › Projectile › On hit › Projectile (Explosion) › Damage**: damage 1
- new **TempleTowerMutatorGroupTierOne (Military_40001) › AddAttackTowerMutator › Attack (BallisticMissileV3) › Weapon › Projectile › On hit › Projectile (Explosion) › Bonus damage (Moabs)**: +1999 damage vs Moabs
- new **TempleTowerMutatorGroupTierOne (Military_40001) › AddAttackTowerMutator › Attack (BallisticMissileV3) › Filter › FilterWithTag**: moab Tag yes · tag Moabs · has Moab Tag yes
- new **TempleTowerMutatorGroupTierOne (Military_40001) › AddAttackTowerMutator › Attack (BallisticMissileV3) › AttackMinimumRange**: minimum Range 100
- new **TempleTowerMutatorGroupTierOne (Military_45001) › DamageTowerMutator**: damage 4 · lasts -1s
- new **TempleTowerMutatorGroupTierOne (Military_45001) › ProjectileSpeedTowerMutator**: speed Modifier 0.5 · lasts -1s
- new **TempleTowerMutatorGroupTierOne (Military_50001) › AddAttackTowerMutator**: lasts -1s
- new **TempleTowerMutatorGroupTierOne (Military_50001) › AddAttackTowerMutator › Attack (PlaneSpawner2)**: camo ✓ · attack Through Walls yes
- new **TempleTowerMutatorGroupTierOne (Military_50001) › AddAttackTowerMutator › Attack (PlaneSpawner2) › Weapon**: fire Between Rounds yes · cooldown 2s
- new **TempleTowerMutatorGroupTierOne (Military_50001) › AddAttackTowerMutator › Attack (PlaneSpawner2) › Weapon › Projectile › Travel**: lasts NaNs
- new **TempleTowerMutatorGroupTierOne (Military_50001) › AddAttackTowerMutator › Attack (PlaneSpawner2) › Weapon › Projectile › CreateTower**: height 250 · position At Target yes
- new **TempleTowerMutatorGroupTierOne (Military_50001) › AddAttackTowerMutator › Attack (PlaneSpawner2) › Weapon › Projectile › CreateTower › Tower (SpectreVA)**: tower SpectreVA
- new **TempleTowerMutatorGroupTierOne (Military_50001) › AddAttackTowerMutator › Attack (PlaneSpawner2) › Weapon › SubTowerFilter**: base Sub Tower Id SpectreVA · base Sub Tower Ids SpectreVA · max Number Of Sub Towers 2 · check For Pre Existing yes
- new **TempleTowerMutatorGroupTierOne (Magic_10001) › AddAttackTowerMutator**: lasts -1s
- new **TempleTowerMutatorGroupTierOne (Magic_10001) › AddAttackTowerMutator › CheckTempleUnderLevel**: temple Type Temple
- new **TempleTowerMutatorGroupTierOne (Magic_10001) › AddAttackTowerMutator › Attack (ArcaneBlast)**: camo ✗ · range 65 · attack Through Walls yes
- new **TempleTowerMutatorGroupTierOne (Magic_10001) › AddAttackTowerMutator › Attack (ArcaneBlast) › Weapon (Right)**: cooldown 2s
- new **TempleTowerMutatorGroupTierOne (Magic_10001) › AddAttackTowerMutator › Attack (ArcaneBlast) › Weapon (Right) › SingleEmmisionTowardsTarget**: offset 40
- new **TempleTowerMutatorGroupTierOne (Magic_10001) › AddAttackTowerMutator › Attack (ArcaneBlast) › Weapon (Right) › Projectile**: pierce 15
- new **TempleTowerMutatorGroupTierOne (Magic_10001) › AddAttackTowerMutator › Attack (ArcaneBlast) › Weapon (Right) › Projectile › Damage**: damage 40
- new **TempleTowerMutatorGroupTierOne (Magic_10001) › AddAttackTowerMutator › Attack (ArcaneBlast) › Weapon (Right) › Projectile › Travel**: speed 200 · lasts 1.6s
- new **TempleTowerMutatorGroupTierOne (Magic_10001) › AddAttackTowerMutator › Attack (ArcaneBlast) › Weapon (Right) › Projectile › Seeking**: distance ∞ · track New Targets yes · max Seek Angle 180 · turn Rate 620
- new **TempleTowerMutatorGroupTierOne (Magic_10001) › AddAttackTowerMutator › Attack (ArcaneBlast) › Weapon (Left)**: cooldown 2s
- new **TempleTowerMutatorGroupTierOne (Magic_10001) › AddAttackTowerMutator › Attack (ArcaneBlast) › Weapon (Left) › SingleEmmisionTowardsTarget**: offset -40
- new **TempleTowerMutatorGroupTierOne (Magic_10001) › AddAttackTowerMutator › Attack (ArcaneBlast) › Weapon (Left) › Projectile**: pierce 15
- new **TempleTowerMutatorGroupTierOne (Magic_10001) › AddAttackTowerMutator › Attack (ArcaneBlast) › Weapon (Left) › Projectile › Damage**: damage 40
- new **TempleTowerMutatorGroupTierOne (Magic_10001) › AddAttackTowerMutator › Attack (ArcaneBlast) › Weapon (Left) › Projectile › Travel**: speed 200 · lasts 1.6s
- new **TempleTowerMutatorGroupTierOne (Magic_10001) › AddAttackTowerMutator › Attack (ArcaneBlast) › Weapon (Left) › Projectile › Seeking**: distance ∞ · track New Targets yes · max Seek Angle 180 · turn Rate 620
- new **TempleTowerMutatorGroupTierOne (Magic_10001) › AddAttackTowerMutator › Attack (ArcaneBlast) › Weapon (Right (1))**: cooldown 2s
- new **TempleTowerMutatorGroupTierOne (Magic_10001) › AddAttackTowerMutator › Attack (ArcaneBlast) › Weapon (Right (1)) › SingleEmmisionTowardsTarget**: offset 80
- new **TempleTowerMutatorGroupTierOne (Magic_10001) › AddAttackTowerMutator › Attack (ArcaneBlast) › Weapon (Right (1)) › Projectile**: pierce 15
- new **TempleTowerMutatorGroupTierOne (Magic_10001) › AddAttackTowerMutator › Attack (ArcaneBlast) › Weapon (Right (1)) › Projectile › Damage**: damage 40
- new **TempleTowerMutatorGroupTierOne (Magic_10001) › AddAttackTowerMutator › Attack (ArcaneBlast) › Weapon (Right (1)) › Projectile › Travel**: speed 200 · lasts 1.6s
- new **TempleTowerMutatorGroupTierOne (Magic_10001) › AddAttackTowerMutator › Attack (ArcaneBlast) › Weapon (Right (1)) › Projectile › Seeking**: distance ∞ · track New Targets yes · max Seek Angle 180 · turn Rate 620
- new **TempleTowerMutatorGroupTierOne (Magic_10001) › AddAttackTowerMutator › Attack (ArcaneBlast) › Weapon (Left (1))**: cooldown 2s
- new **TempleTowerMutatorGroupTierOne (Magic_10001) › AddAttackTowerMutator › Attack (ArcaneBlast) › Weapon (Left (1)) › SingleEmmisionTowardsTarget**: offset -80
- new **TempleTowerMutatorGroupTierOne (Magic_10001) › AddAttackTowerMutator › Attack (ArcaneBlast) › Weapon (Left (1)) › Projectile**: pierce 15
- new **TempleTowerMutatorGroupTierOne (Magic_10001) › AddAttackTowerMutator › Attack (ArcaneBlast) › Weapon (Left (1)) › Projectile › Damage**: damage 40
- new **TempleTowerMutatorGroupTierOne (Magic_10001) › AddAttackTowerMutator › Attack (ArcaneBlast) › Weapon (Left (1)) › Projectile › Travel**: speed 200 · lasts 1.6s
- new **TempleTowerMutatorGroupTierOne (Magic_10001) › AddAttackTowerMutator › Attack (ArcaneBlast) › Weapon (Left (1)) › Projectile › Seeking**: distance ∞ · track New Targets yes · max Seek Angle 180 · turn Rate 620
- new **TempleTowerMutatorGroupTierOne (Magic_15001) › PierceTowerMutator**: pierce 5 · lasts -1s
- new **TempleTowerMutatorGroupTierOne (Magic_15001) › ProjectileSizeTowerMutator**: size Modifier 0.15 · asset Size Modifier 0.075 · lasts -1s
- new **TempleTowerMutatorGroupTierOne (Magic_15001) › ProjectileSizeTowerMutator › CheckTempleUnderLevel**: temple Type Temple
- new **TempleTowerMutatorGroupTierOne (Magic_20001) › WindChanceTowerMutator**: wind Chance 0.1 · lasts -1s
- new **TempleTowerMutatorGroupTierOne (Magic_20001) › WindChanceTowerMutator › CheckTempleUnderLevel**: temple Type Temple
- new **TempleTowerMutatorGroupTierOne (Magic_20001) › AddAttackTowerMutator**: lasts -1s
- new **TempleTowerMutatorGroupTierOne (Magic_20001) › AddAttackTowerMutator › CheckTempleUnderLevel**: temple Type Temple
- new **TempleTowerMutatorGroupTierOne (Magic_20001) › AddAttackTowerMutator › Attack (StormBlast)**: camo ✓ · range 65 · attack Through Walls yes
- new **TempleTowerMutatorGroupTierOne (Magic_20001) › AddAttackTowerMutator › Attack (StormBlast) › Weapon**: cooldown 5s
- new **TempleTowerMutatorGroupTierOne (Magic_20001) › AddAttackTowerMutator › Attack (StormBlast) › Weapon › Projectile**: pierce 100
- new **TempleTowerMutatorGroupTierOne (Magic_20001) › AddAttackTowerMutator › Attack (StormBlast) › Weapon › Projectile › FilterOutTag (Projectile)**: tag Bfb
- new **TempleTowerMutatorGroupTierOne (Magic_20001) › AddAttackTowerMutator › Attack (StormBlast) › Weapon › Projectile › FilterOutTag (Projectile) #2**: tag Ddt
- new **TempleTowerMutatorGroupTierOne (Magic_20001) › AddAttackTowerMutator › Attack (StormBlast) › Weapon › Projectile › FilterOutTag (Projectile) #3**: tag Zomg
- new **TempleTowerMutatorGroupTierOne (Magic_20001) › AddAttackTowerMutator › Attack (StormBlast) › Weapon › Projectile › FilterOutTag (Projectile) #4**: tag Bad
- new **TempleTowerMutatorGroupTierOne (Magic_20001) › AddAttackTowerMutator › Attack (StormBlast) › Weapon › Projectile › FilterOutTag (Projectile) #5**: tag Boss
- new **TempleTowerMutatorGroupTierOne (Magic_20001) › AddAttackTowerMutator › Attack (StormBlast) › Weapon › Projectile › Wind**: distance Min 33 · distance Max ∞ · chance 1 · affect Moab yes · speed Multiplier 1
- new **TempleTowerMutatorGroupTierOne (Magic_20001) › AddAttackTowerMutator › Attack (StormBlast) › Weapon › Projectile › Filter › FilterOutTag (Projectile)**: tag Bfb
- new **TempleTowerMutatorGroupTierOne (Magic_20001) › AddAttackTowerMutator › Attack (StormBlast) › Weapon › Projectile › Filter › FilterOutTag (Projectile) #2**: tag Ddt
- new **TempleTowerMutatorGroupTierOne (Magic_20001) › AddAttackTowerMutator › Attack (StormBlast) › Weapon › Projectile › Filter › FilterOutTag (Projectile) #3**: tag Zomg
- new **TempleTowerMutatorGroupTierOne (Magic_20001) › AddAttackTowerMutator › Attack (StormBlast) › Weapon › Projectile › Filter › FilterOutTag (Projectile) #4**: tag Bad
- new **TempleTowerMutatorGroupTierOne (Magic_20001) › AddAttackTowerMutator › Attack (StormBlast) › Weapon › Projectile › Filter › FilterOutTag (Projectile) #5**: tag Boss
- new **TempleTowerMutatorGroupTierOne (Magic_20001) › AddAttackTowerMutator › Attack (StormBlast) › Weapon › Projectile › RemoveMutatorsFromBloon (RemoveGlue)**: key Glue · keys Glue
- new **TempleTowerMutatorGroupTierOne (Magic_20001) › AddAttackTowerMutator › Attack (StormBlast) › Weapon › Projectile › RemoveMutatorsFromBloon (RemoveIce)**: key Ice · keys Ice
- new **TempleTowerMutatorGroupTierOne (Magic_20001) › AddAttackTowerMutator › Attack (StormBlast) › Weapon › Projectile › Lifetime**: lasts 0.05s
- new **TempleTowerMutatorGroupTierOne (Magic_20001) › AddAttackTowerMutator › Attack (StormBlast) › Weapon › Projectile › RemoveBloonModifiers**: cleanse Camo yes
- new **TempleTowerMutatorGroupTierOne (Magic_25001) › PierceTowerMutator**: pierce 5 · lasts -1s
- new **TempleTowerMutatorGroupTierOne (Magic_25001) › ProjectileSizeTowerMutator**: size Modifier 0.3 · asset Size Modifier 0.15 · lasts -1s
- new **TempleTowerMutatorGroupTierOne (Magic_25001) › ProjectileSizeTowerMutator › CheckTempleUnderLevel**: temple Type Temple
- new **TempleTowerMutatorGroupTierOne (Magic_30001) › AddAttackTowerMutator**: lasts -1s
- new **TempleTowerMutatorGroupTierOne (Magic_30001) › AddAttackTowerMutator › CheckTempleUnderLevel**: temple Type Temple
- new **TempleTowerMutatorGroupTierOne (Magic_30001) › AddAttackTowerMutator › Attack (ArcaneBlastV2)**: camo ✗ · range 65 · attack Through Walls yes
- new **TempleTowerMutatorGroupTierOne (Magic_30001) › AddAttackTowerMutator › Attack (ArcaneBlastV2) › Weapon (Right)**: cooldown 2s
- new **TempleTowerMutatorGroupTierOne (Magic_30001) › AddAttackTowerMutator › Attack (ArcaneBlastV2) › Weapon (Right) › SingleEmmisionTowardsTarget**: offset 40
- new **TempleTowerMutatorGroupTierOne (Magic_30001) › AddAttackTowerMutator › Attack (ArcaneBlastV2) › Weapon (Right) › Projectile**: pierce 15
- new **TempleTowerMutatorGroupTierOne (Magic_30001) › AddAttackTowerMutator › Attack (ArcaneBlastV2) › Weapon (Right) › Projectile › Damage**: damage 60
- new **TempleTowerMutatorGroupTierOne (Magic_30001) › AddAttackTowerMutator › Attack (ArcaneBlastV2) › Weapon (Right) › Projectile › Travel**: speed 200 · lasts 1.6s
- new **TempleTowerMutatorGroupTierOne (Magic_30001) › AddAttackTowerMutator › Attack (ArcaneBlastV2) › Weapon (Right) › Projectile › Seeking**: distance ∞ · track New Targets yes · max Seek Angle 180 · turn Rate 620
- new **TempleTowerMutatorGroupTierOne (Magic_30001) › AddAttackTowerMutator › Attack (ArcaneBlastV2) › Weapon (Left)**: cooldown 2s
- new **TempleTowerMutatorGroupTierOne (Magic_30001) › AddAttackTowerMutator › Attack (ArcaneBlastV2) › Weapon (Left) › SingleEmmisionTowardsTarget**: offset -40
- new **TempleTowerMutatorGroupTierOne (Magic_30001) › AddAttackTowerMutator › Attack (ArcaneBlastV2) › Weapon (Left) › Projectile**: pierce 15
- new **TempleTowerMutatorGroupTierOne (Magic_30001) › AddAttackTowerMutator › Attack (ArcaneBlastV2) › Weapon (Left) › Projectile › Damage**: damage 60
- new **TempleTowerMutatorGroupTierOne (Magic_30001) › AddAttackTowerMutator › Attack (ArcaneBlastV2) › Weapon (Left) › Projectile › Travel**: speed 200 · lasts 1.6s
- new **TempleTowerMutatorGroupTierOne (Magic_30001) › AddAttackTowerMutator › Attack (ArcaneBlastV2) › Weapon (Left) › Projectile › Seeking**: distance ∞ · track New Targets yes · max Seek Angle 180 · turn Rate 620
- new **TempleTowerMutatorGroupTierOne (Magic_30001) › AddAttackTowerMutator › Attack (ArcaneBlastV2) › Weapon (Right (1))**: cooldown 2s
- new **TempleTowerMutatorGroupTierOne (Magic_30001) › AddAttackTowerMutator › Attack (ArcaneBlastV2) › Weapon (Right (1)) › SingleEmmisionTowardsTarget**: offset 80
- new **TempleTowerMutatorGroupTierOne (Magic_30001) › AddAttackTowerMutator › Attack (ArcaneBlastV2) › Weapon (Right (1)) › Projectile**: pierce 15
- new **TempleTowerMutatorGroupTierOne (Magic_30001) › AddAttackTowerMutator › Attack (ArcaneBlastV2) › Weapon (Right (1)) › Projectile › Damage**: damage 60
- new **TempleTowerMutatorGroupTierOne (Magic_30001) › AddAttackTowerMutator › Attack (ArcaneBlastV2) › Weapon (Right (1)) › Projectile › Travel**: speed 200 · lasts 1.6s
- new **TempleTowerMutatorGroupTierOne (Magic_30001) › AddAttackTowerMutator › Attack (ArcaneBlastV2) › Weapon (Right (1)) › Projectile › Seeking**: distance ∞ · track New Targets yes · max Seek Angle 180 · turn Rate 620
- new **TempleTowerMutatorGroupTierOne (Magic_30001) › AddAttackTowerMutator › Attack (ArcaneBlastV2) › Weapon (Left (1))**: cooldown 2s
- new **TempleTowerMutatorGroupTierOne (Magic_30001) › AddAttackTowerMutator › Attack (ArcaneBlastV2) › Weapon (Left (1)) › SingleEmmisionTowardsTarget**: offset -80
- new **TempleTowerMutatorGroupTierOne (Magic_30001) › AddAttackTowerMutator › Attack (ArcaneBlastV2) › Weapon (Left (1)) › Projectile**: pierce 15
- new **TempleTowerMutatorGroupTierOne (Magic_30001) › AddAttackTowerMutator › Attack (ArcaneBlastV2) › Weapon (Left (1)) › Projectile › Damage**: damage 60
- new **TempleTowerMutatorGroupTierOne (Magic_30001) › AddAttackTowerMutator › Attack (ArcaneBlastV2) › Weapon (Left (1)) › Projectile › Travel**: speed 200 · lasts 1.6s
- new **TempleTowerMutatorGroupTierOne (Magic_30001) › AddAttackTowerMutator › Attack (ArcaneBlastV2) › Weapon (Left (1)) › Projectile › Seeking**: distance ∞ · track New Targets yes · max Seek Angle 180 · turn Rate 620
- new **TempleTowerMutatorGroupTierOne (Magic_35001) › WindChanceTowerMutator**: wind Chance 0.2 · lasts -1s
- new **TempleTowerMutatorGroupTierOne (Magic_35001) › AddAttackTowerMutator**: lasts -1s
- new **TempleTowerMutatorGroupTierOne (Magic_35001) › AddAttackTowerMutator › Attack (StormBlastV2)**: camo ✓ · range 65 · attack Through Walls yes
- new **TempleTowerMutatorGroupTierOne (Magic_35001) › AddAttackTowerMutator › Attack (StormBlastV2) › Weapon**: cooldown 5s
- new **TempleTowerMutatorGroupTierOne (Magic_35001) › AddAttackTowerMutator › Attack (StormBlastV2) › Weapon › Projectile**: pierce 100
- new **TempleTowerMutatorGroupTierOne (Magic_35001) › AddAttackTowerMutator › Attack (StormBlastV2) › Weapon › Projectile › FilterOutTag (Projectile)**: tag Zomg
- new **TempleTowerMutatorGroupTierOne (Magic_35001) › AddAttackTowerMutator › Attack (StormBlastV2) › Weapon › Projectile › FilterOutTag (Projectile) #2**: tag Bad
- new **TempleTowerMutatorGroupTierOne (Magic_35001) › AddAttackTowerMutator › Attack (StormBlastV2) › Weapon › Projectile › FilterOutTag (Projectile) #3**: tag Boss
- new **TempleTowerMutatorGroupTierOne (Magic_35001) › AddAttackTowerMutator › Attack (StormBlastV2) › Weapon › Projectile › FilterOutTag (Projectile) #4**: tag Mad
- new **TempleTowerMutatorGroupTierOne (Magic_35001) › AddAttackTowerMutator › Attack (StormBlastV2) › Weapon › Projectile › Wind**: distance Min 33 · distance Max ∞ · chance 1 · affect Moab yes · speed Multiplier 1
- new **TempleTowerMutatorGroupTierOne (Magic_35001) › AddAttackTowerMutator › Attack (StormBlastV2) › Weapon › Projectile › Filter › FilterOutTag (Projectile)**: tag Zomg
- new **TempleTowerMutatorGroupTierOne (Magic_35001) › AddAttackTowerMutator › Attack (StormBlastV2) › Weapon › Projectile › Filter › FilterOutTag (Projectile) #2**: tag Bad
- new **TempleTowerMutatorGroupTierOne (Magic_35001) › AddAttackTowerMutator › Attack (StormBlastV2) › Weapon › Projectile › Filter › FilterOutTag (Projectile) #3**: tag Boss
- new **TempleTowerMutatorGroupTierOne (Magic_35001) › AddAttackTowerMutator › Attack (StormBlastV2) › Weapon › Projectile › Filter › FilterOutTag (Projectile) #4**: tag Mad
- new **TempleTowerMutatorGroupTierOne (Magic_35001) › AddAttackTowerMutator › Attack (StormBlastV2) › Weapon › Projectile › RemoveMutatorsFromBloon (RemoveGlue)**: key Glue · keys Glue
- new **TempleTowerMutatorGroupTierOne (Magic_35001) › AddAttackTowerMutator › Attack (StormBlastV2) › Weapon › Projectile › RemoveMutatorsFromBloon (RemoveIce)**: key Ice · keys Ice
- new **TempleTowerMutatorGroupTierOne (Magic_35001) › AddAttackTowerMutator › Attack (StormBlastV2) › Weapon › Projectile › Lifetime**: lasts 0.05s
- new **TempleTowerMutatorGroupTierOne (Magic_35001) › AddAttackTowerMutator › Attack (StormBlastV2) › Weapon › Projectile › CollideExtraPierceReduction (Bfb)**: bloon Tag Bfb · extra Amount 4
- new **TempleTowerMutatorGroupTierOne (Magic_35001) › AddAttackTowerMutator › Attack (StormBlastV2) › Weapon › Projectile › CollideExtraPierceReduction (Ddt)**: bloon Tag Ddt · extra Amount 4
- new **TempleTowerMutatorGroupTierOne (Magic_35001) › AddAttackTowerMutator › Attack (StormBlastV2) › Weapon › Projectile › RemoveBloonModifiers**: cleanse Camo yes
- new **TempleTowerMutatorGroupTierOne (Magic_40001) › AddAttackTowerMutator**: lasts -1s
- new **TempleTowerMutatorGroupTierOne (Magic_40001) › AddAttackTowerMutator › Attack (ArcaneBlastV3)**: camo ✗ · range 65 · attack Through Walls yes
- new **TempleTowerMutatorGroupTierOne (Magic_40001) › AddAttackTowerMutator › Attack (ArcaneBlastV3) › Weapon (Right)**: cooldown 2s
- new **TempleTowerMutatorGroupTierOne (Magic_40001) › AddAttackTowerMutator › Attack (ArcaneBlastV3) › Weapon (Right) › SingleEmmisionTowardsTarget**: offset 40
- new **TempleTowerMutatorGroupTierOne (Magic_40001) › AddAttackTowerMutator › Attack (ArcaneBlastV3) › Weapon (Right) › Projectile**: pierce 15
- new **TempleTowerMutatorGroupTierOne (Magic_40001) › AddAttackTowerMutator › Attack (ArcaneBlastV3) › Weapon (Right) › Projectile › Damage**: damage 80
- new **TempleTowerMutatorGroupTierOne (Magic_40001) › AddAttackTowerMutator › Attack (ArcaneBlastV3) › Weapon (Right) › Projectile › Travel**: speed 200 · lasts 1.6s
- new **TempleTowerMutatorGroupTierOne (Magic_40001) › AddAttackTowerMutator › Attack (ArcaneBlastV3) › Weapon (Right) › Projectile › Seeking**: distance ∞ · track New Targets yes · max Seek Angle 180 · turn Rate 620
- new **TempleTowerMutatorGroupTierOne (Magic_40001) › AddAttackTowerMutator › Attack (ArcaneBlastV3) › Weapon (Left)**: cooldown 2s
- new **TempleTowerMutatorGroupTierOne (Magic_40001) › AddAttackTowerMutator › Attack (ArcaneBlastV3) › Weapon (Left) › SingleEmmisionTowardsTarget**: offset -40
- new **TempleTowerMutatorGroupTierOne (Magic_40001) › AddAttackTowerMutator › Attack (ArcaneBlastV3) › Weapon (Left) › Projectile**: pierce 15
- new **TempleTowerMutatorGroupTierOne (Magic_40001) › AddAttackTowerMutator › Attack (ArcaneBlastV3) › Weapon (Left) › Projectile › Damage**: damage 80
- new **TempleTowerMutatorGroupTierOne (Magic_40001) › AddAttackTowerMutator › Attack (ArcaneBlastV3) › Weapon (Left) › Projectile › Travel**: speed 200 · lasts 1.6s
- new **TempleTowerMutatorGroupTierOne (Magic_40001) › AddAttackTowerMutator › Attack (ArcaneBlastV3) › Weapon (Left) › Projectile › Seeking**: distance ∞ · track New Targets yes · max Seek Angle 180 · turn Rate 620
- new **TempleTowerMutatorGroupTierOne (Magic_40001) › AddAttackTowerMutator › Attack (ArcaneBlastV3) › Weapon (Right (1))**: cooldown 2s
- new **TempleTowerMutatorGroupTierOne (Magic_40001) › AddAttackTowerMutator › Attack (ArcaneBlastV3) › Weapon (Right (1)) › SingleEmmisionTowardsTarget**: offset 80
- new **TempleTowerMutatorGroupTierOne (Magic_40001) › AddAttackTowerMutator › Attack (ArcaneBlastV3) › Weapon (Right (1)) › Projectile**: pierce 15
- new **TempleTowerMutatorGroupTierOne (Magic_40001) › AddAttackTowerMutator › Attack (ArcaneBlastV3) › Weapon (Right (1)) › Projectile › Damage**: damage 80
- new **TempleTowerMutatorGroupTierOne (Magic_40001) › AddAttackTowerMutator › Attack (ArcaneBlastV3) › Weapon (Right (1)) › Projectile › Travel**: speed 200 · lasts 1.6s
- new **TempleTowerMutatorGroupTierOne (Magic_40001) › AddAttackTowerMutator › Attack (ArcaneBlastV3) › Weapon (Right (1)) › Projectile › Seeking**: distance ∞ · track New Targets yes · max Seek Angle 180 · turn Rate 620
- new **TempleTowerMutatorGroupTierOne (Magic_40001) › AddAttackTowerMutator › Attack (ArcaneBlastV3) › Weapon (Left (1))**: cooldown 2s
- new **TempleTowerMutatorGroupTierOne (Magic_40001) › AddAttackTowerMutator › Attack (ArcaneBlastV3) › Weapon (Left (1)) › SingleEmmisionTowardsTarget**: offset -80
- new **TempleTowerMutatorGroupTierOne (Magic_40001) › AddAttackTowerMutator › Attack (ArcaneBlastV3) › Weapon (Left (1)) › Projectile**: pierce 15
- new **TempleTowerMutatorGroupTierOne (Magic_40001) › AddAttackTowerMutator › Attack (ArcaneBlastV3) › Weapon (Left (1)) › Projectile › Damage**: damage 80
- new **TempleTowerMutatorGroupTierOne (Magic_40001) › AddAttackTowerMutator › Attack (ArcaneBlastV3) › Weapon (Left (1)) › Projectile › Travel**: speed 200 · lasts 1.6s
- new **TempleTowerMutatorGroupTierOne (Magic_40001) › AddAttackTowerMutator › Attack (ArcaneBlastV3) › Weapon (Left (1)) › Projectile › Seeking**: distance ∞ · track New Targets yes · max Seek Angle 180 · turn Rate 620
- new **TempleTowerMutatorGroupTierOne (Magic_40001) › AddAttackTowerMutator › Attack (ArcaneBlastV3) › Weapon (Right (2))**: cooldown 2s
- new **TempleTowerMutatorGroupTierOne (Magic_40001) › AddAttackTowerMutator › Attack (ArcaneBlastV3) › Weapon (Right (2)) › SingleEmmisionTowardsTarget**: offset 120
- new **TempleTowerMutatorGroupTierOne (Magic_40001) › AddAttackTowerMutator › Attack (ArcaneBlastV3) › Weapon (Right (2)) › Projectile**: pierce 15
- new **TempleTowerMutatorGroupTierOne (Magic_40001) › AddAttackTowerMutator › Attack (ArcaneBlastV3) › Weapon (Right (2)) › Projectile › Damage**: damage 80
- new **TempleTowerMutatorGroupTierOne (Magic_40001) › AddAttackTowerMutator › Attack (ArcaneBlastV3) › Weapon (Right (2)) › Projectile › Travel**: speed 200 · lasts 1.6s
- new **TempleTowerMutatorGroupTierOne (Magic_40001) › AddAttackTowerMutator › Attack (ArcaneBlastV3) › Weapon (Right (2)) › Projectile › Seeking**: distance ∞ · track New Targets yes · max Seek Angle 180 · turn Rate 620
- new **TempleTowerMutatorGroupTierOne (Magic_40001) › AddAttackTowerMutator › Attack (ArcaneBlastV3) › Weapon (Left (2))**: cooldown 2s
- new **TempleTowerMutatorGroupTierOne (Magic_40001) › AddAttackTowerMutator › Attack (ArcaneBlastV3) › Weapon (Left (2)) › SingleEmmisionTowardsTarget**: offset -120
- new **TempleTowerMutatorGroupTierOne (Magic_40001) › AddAttackTowerMutator › Attack (ArcaneBlastV3) › Weapon (Left (2)) › Projectile**: pierce 15
- new **TempleTowerMutatorGroupTierOne (Magic_40001) › AddAttackTowerMutator › Attack (ArcaneBlastV3) › Weapon (Left (2)) › Projectile › Damage**: damage 80
- new **TempleTowerMutatorGroupTierOne (Magic_40001) › AddAttackTowerMutator › Attack (ArcaneBlastV3) › Weapon (Left (2)) › Projectile › Travel**: speed 200 · lasts 1.6s
- new **TempleTowerMutatorGroupTierOne (Magic_40001) › AddAttackTowerMutator › Attack (ArcaneBlastV3) › Weapon (Left (2)) › Projectile › Seeking**: distance ∞ · track New Targets yes · max Seek Angle 180 · turn Rate 620
- new **TempleTowerMutatorGroupTierOne (Magic_45001) › PierceTowerMutator**: pierce 10 · lasts -1s
- new **TempleTowerMutatorGroupTierOne (Magic_45001) › ProjectileSizeTowerMutator**: size Modifier 0.45 · asset Size Modifier 0.225 · lasts -1s
- new **TempleTowerMutatorGroupTierOne (Magic_50001) › AddAttackTowerMutator**: lasts -1s
- new **TempleTowerMutatorGroupTierOne (Magic_50001) › AddAttackTowerMutator › Attack (AvatarSpawner)**: camo ✓ · range 65 · attack Through Walls yes
- new **TempleTowerMutatorGroupTierOne (Magic_50001) › AddAttackTowerMutator › Attack (AvatarSpawner) › Weapon**: cooldown 30s
- new **TempleTowerMutatorGroupTierOne (Magic_50001) › AddAttackTowerMutator › Attack (AvatarSpawner) › Weapon › Projectile**: pierce 1
- new **TempleTowerMutatorGroupTierOne (Magic_50001) › AddAttackTowerMutator › Attack (AvatarSpawner) › Weapon › Projectile › CreateTower**: position At Target yes · use Parent Target Priority yes
- new **TempleTowerMutatorGroupTierOne (Magic_50001) › AddAttackTowerMutator › Attack (AvatarSpawner) › Weapon › Projectile › CreateTower › Tower (SunAvatarMini)**: tower SunAvatarMini
- new **TempleTowerMutatorGroupTierOne (Magic_50001) › AddAttackTowerMutator › Attack (AvatarSpawner) › Weapon › Projectile › Lifetime**: lasts 0.05s
- new **TempleTowerMutatorGroupTierOne (Magic_50001) › AddAttackTowerMutator › Attack (AvatarSpawner) › Weapon › WeaponRateMin**: min 30
- new **TempleTowerMutatorGroupTierOne (Magic_50001) › AddAttackTowerMutator › Attack (AvatarSpawner) › RandomPosition**: min Distance 12 · max Distance 65 · target Radius 6 · point Distance 2 · dont Use Tower Position yes · area Type Land · use Inverted yes
- new **TempleTowerMutatorGroupTierOne (Support_10001) › RangeTowerMutator**: range Increase 5 · lasts -1s
- new **TempleTowerMutatorGroupTierOne (Support_10001) › AddBehaviorToTowerMutator**: lasts -1s
- new **TempleTowerMutatorGroupTierOne (Support_10001) › AddBehaviorToTowerMutator › CheckTempleUnderLevel**: temple Type Temple
- new **TempleTowerMutatorGroupTierOne (Support_10001) › AddBehaviorToTowerMutator › PerRoundCashBonusTower**: cash Per Round 500 · lasts 1s · distribute Cash yes
- new **TempleTowerMutatorGroupTierOne (Support_15001) › AddBehaviorToTowerMutator (15001)**: lasts -1s
- new **TempleTowerMutatorGroupTierOne (Support_15001) › AddBehaviorToTowerMutator (15001) › BonusCashZone**: multiplier 1.5 · stack Name TempleBonusCash · group Name Temple · stack Limit 1
- new **TempleTowerMutatorGroupTierOne (Support_15001) › AddBehaviorToTowerMutator (15001_EndOfRoundCash)**: lasts -1s
- new **TempleTowerMutatorGroupTierOne (Support_15001) › AddBehaviorToTowerMutator (15001_EndOfRoundCash) › CheckTempleUnderLevel**: temple Type Temple
- new **TempleTowerMutatorGroupTierOne (Support_15001) › AddBehaviorToTowerMutator (15001_EndOfRoundCash) › PerRoundCashBonusTower**: cash Per Round 2000 · lasts 1s · distribute Cash yes
- new **TempleTowerMutatorGroupTierOne (Support_20001) › AddBehaviorToTowerMutator**: lasts -1s
- new **TempleTowerMutatorGroupTierOne (Support_20001) › AddBehaviorToTowerMutator › Attack speed buff**: multiplier 0.9
- new **TempleTowerMutatorGroupTierOne (Support_25001) › AddBehaviorToTowerMutator**: lasts -1s
- new **TempleTowerMutatorGroupTierOne (Support_25001) › AddBehaviorToTowerMutator › CheckTempleUnderLevel**: temple Type Temple
- new **TempleTowerMutatorGroupTierOne (Support_25001) › AddBehaviorToTowerMutator › Discount**: max Stack Size 1 · discount Multiplier 0.1 · stack Limit 1 · stack Name TempleDiscountZoneMinor
- new **TempleTowerMutatorGroupTierOne (Support_30001) › AddBehaviorToTowerMutator (30001_PierceZone)**: lasts -1s
- new **TempleTowerMutatorGroupTierOne (Support_30001) › AddBehaviorToTowerMutator (30001_PierceZone) › Pierce buff**: pierce 3
- new **TempleTowerMutatorGroupTierOne (Support_30001) › AddBehaviorToTowerMutator (30001)**: lasts -1s
- new **TempleTowerMutatorGroupTierOne (Support_30001) › AddBehaviorToTowerMutator (30001) › Range buff**: multiplier 0.2
- new **TempleTowerMutatorGroupTierOne (Support_35001) › AddBehaviorToTowerMutator**: lasts -1s
- new **TempleTowerMutatorGroupTierOne (Support_35001) › AddBehaviorToTowerMutator › Damage buff**: increase 1
- new **TempleTowerMutatorGroupTierOne (Support_40001) › AddBehaviorToTowerMutator (40001)**: lasts -1s
- new **TempleTowerMutatorGroupTierOne (Support_40001) › AddBehaviorToTowerMutator (40001) › Attack speed buff**: multiplier 0.9
- new **TempleTowerMutatorGroupTierOne (Support_40001) › AddBehaviorToTowerMutator (40001_EndOfRoundCash)**: lasts -1s
- new **TempleTowerMutatorGroupTierOne (Support_40001) › AddBehaviorToTowerMutator (40001_EndOfRoundCash) › PerRoundCashBonusTower**: cash Per Round 5000 · lasts 1s · distribute Cash yes
- new **TempleTowerMutatorGroupTierOne (Support_45001) › AddBehaviorToTowerMutator**: lasts -1s
- new **TempleTowerMutatorGroupTierOne (Support_45001) › AddBehaviorToTowerMutator › Discount**: max Stack Size 1 · discount Multiplier 0.2 · stack Limit 1 · stack Name TempleDiscountZoneMajor
- new **TempleTowerMutatorGroupTierOne (Support_50001) › AddBehaviorToTowerMutator**: lasts -1s
- new **TempleTowerMutatorGroupTierOne (Support_50001) › AddBehaviorToTowerMutator › Damage buff**: increase 1

> [!abstract]- Full stats at 400
> - **Tower** range 65
> - **Attack** camo ✗ · attack Through Walls yes
>   - **Weapon** cooldown 0.05s
>     - **RandomArcEmission** count 1 · random Angle 8 · start Offset 1
>     - **Projectile** pierce 20
>       - **Travel** speed 500 · lasts 0.6s
>       - **Wind** distance Max ∞ · speed Multiplier 1
>       - **Damage** damage 5
> - **MonkeyTemple** tower Group Count 3 · upgrade Animation 2 · weapon Delay 4 · temple Id Temple · hero Overlap YAdjustment 7
>   - **AddAttackTowerMutator** lasts -1s
>     - **CheckTempleUnderLevel** temple Type Temple
>     - **Attack (GoldenGlaives)** camo ✗ · range 65 · attack Through Walls yes
>       - **Weapon** cooldown 1.3s
>         - **Projectile** pierce 50
>           - **Bounces to new target** distance 150 · max Bounces ∞
>           - **Damage** damage 50
>           - **FollowPath** path 0, 0, 0, 4.663, 17.84, 0, 7.93, 33.93, 0, 9.912, 48.33, 0, 10.73, 61.09, 0, 10.48, 72.27, 0, 9.297, 81.92, 0, 7.284, 90.08, 0, 4.556, 96.81, 0, 1.228, 102.2, 0, -2.588, 106.2, 0, -6.777, 109, 0, -11.22, 110.5, 0, -15.82, 110.9, 0, -20.44, 110.1, 0, -24.99, 108.3, 0, -29.34, 105.5, 0, -33.37, 101.7, 0, -36.99, 97.06, 0, -40.07, 91.52, 0, -42.49, 85.19, 0, -44.16, 78.1, 0, -44.94, 70.31, 0, -44.73, 61.89, 0, -43.42, 52.87, 0, -40.88, 43.3, 0, -37.01, 33.25, 0, -31.7, 22.77, 0, -24.82, 11.9, 0, -16.27, 0.7, 0 · destroy At End Of Path yes · speed 250
>           - **Travel** speed 250 · lasts 2s
>   - **ReloadTimeTowerMutator** multiplier 0.1 · lasts -1s
>     - **CheckTempleUnderLevel** temple Type Temple
>   - **AddAttackTowerMutator** lasts -1s
>     - **CheckTempleUnderLevel** temple Type Temple
>     - **Attack (GoldenGlaivesV2)** camo ✗ · range 65 · attack Through Walls yes
>       - **Weapon** cooldown 0.8s
>         - **Projectile** pierce 50
>           - **Bounces to new target** distance 150 · max Bounces ∞
>           - **Damage** damage 100
>           - **FollowPath** path 0, 0, 0, 4.663, 17.84, 0, 7.93, 33.93, 0, 9.912, 48.33, 0, 10.73, 61.09, 0, 10.48, 72.27, 0, 9.297, 81.92, 0, 7.284, 90.08, 0, 4.556, 96.81, 0, 1.228, 102.2, 0, -2.588, 106.2, 0, -6.777, 109, 0, -11.22, 110.5, 0, -15.82, 110.9, 0, -20.44, 110.1, 0, -24.99, 108.3, 0, -29.34, 105.5, 0, -33.37, 101.7, 0, -36.99, 97.06, 0, -40.07, 91.52, 0, -42.49, 85.19, 0, -44.16, 78.1, 0, -44.94, 70.31, 0, -44.73, 61.89, 0, -43.42, 52.87, 0, -40.88, 43.3, 0, -37.01, 33.25, 0, -31.7, 22.77, 0, -24.82, 11.9, 0, -16.27, 0.7, 0 · destroy At End Of Path yes · speed 250
>           - **Travel** speed 250 · lasts 2s
>   - **ReloadTimeTowerMutator** multiplier 0.2 · lasts -1s
>     - **CheckTempleUnderLevel** temple Type Temple
>   - **AddAttackTowerMutator** lasts -1s
>     - **CheckTempleUnderLevel** temple Type Temple
>     - **Attack (BladeShooter)** camo ✗ · range 65 · attack Through Walls yes
>       - **Weapon** cooldown 2s
>         - **Emission** spread 360° · count 8
>         - **Projectile** pierce 100
>           - **Damage** damage 100
>           - **Travel** speed 160 · lasts 2.188s
>   - **ReloadTimeTowerMutator** multiplier 0.3 · lasts -1s
>     - **CheckTempleUnderLevel** temple Type Temple
>   - **AddAttackTowerMutator** lasts -1s
>     - **Attack (GoldenGlaivesV3)** camo ✗ · range 65 · attack Through Walls yes
>       - **Weapon** cooldown 0.5s
>         - **Projectile** pierce 50
>           - **Bounces to new target** distance 150 · max Bounces ∞
>           - **Damage** damage 150
>           - **FollowPath** path 0, 0, 0, 4.663, 17.84, 0, 7.93, 33.93, 0, 9.912, 48.33, 0, 10.73, 61.09, 0, 10.48, 72.27, 0, 9.297, 81.92, 0, 7.284, 90.08, 0, 4.556, 96.81, 0, 1.228, 102.2, 0, -2.588, 106.2, 0, -6.777, 109, 0, -11.22, 110.5, 0, -15.82, 110.9, 0, -20.44, 110.1, 0, -24.99, 108.3, 0, -29.34, 105.5, 0, -33.37, 101.7, 0, -36.99, 97.06, 0, -40.07, 91.52, 0, -42.49, 85.19, 0, -44.16, 78.1, 0, -44.94, 70.31, 0, -44.73, 61.89, 0, -43.42, 52.87, 0, -40.88, 43.3, 0, -37.01, 33.25, 0, -31.7, 22.77, 0, -24.82, 11.9, 0, -16.27, 0.7, 0 · destroy At End Of Path yes · speed 250
>           - **Travel** speed 250 · lasts 2s
>   - **ReloadTimeTowerMutator** multiplier 0.4 · lasts -1s
>   - **AddAttackTowerMutator** lasts -1s
>     - **Attack (BladeShooterV2)** camo ✗ · range 65 · attack Through Walls yes
>       - **Weapon** cooldown 1.5s
>         - **Emission** spread 360° · count 8
>         - **Projectile** pierce 200
>           - **Damage** damage 250
>           - **Travel** speed 160 · lasts 2.188s
>   - **AddAttackTowerMutator** lasts -1s
>     - **CheckTempleUnderLevel** temple Type Temple
>     - **Attack (BallisticMissile)** camo ✗ · range ∞ · attack Through Walls yes
>       - **Weapon** cooldown 12s
>         - **Projectile** max pierce 1 · pierce 1
>           - **Travel** speed 270 · lasts 7.407s
>           - **Seeking** distance ∞ · track New Targets yes · max Seek Angle 180 · turn Rate 360
>             - **Projectile (Explosion)** pierce 40
>               - **Lifetime** lasts 0.05s
>               - **Damage** damage 1
>               - **Bonus damage (Moabs)** +1999 damage vs Moabs
>         - **FilterWithTag** moab Tag yes · tag Moabs · has Moab Tag yes
>       - **AttackMinimumRange** minimum Range 100
>   - **DamageTowerMutator** damage 2 · lasts -1s
>   - **ProjectileSpeedTowerMutator** speed Modifier 0.12 · lasts -1s
>     - **CheckTempleUnderLevel** temple Type Temple
>   - **AddAttackTowerMutator** lasts -1s
>     - **CheckTempleUnderLevel** temple Type Temple
>     - **Attack (BallisticMissileV2)** camo ✗ · range ∞ · attack Through Walls yes
>       - **Weapon** cooldown 6s
>         - **Projectile** max pierce 1 · pierce 1
>           - **Travel** speed 270 · lasts 7.407s
>           - **Seeking** distance ∞ · track New Targets yes · max Seek Angle 180 · turn Rate 360
>             - **Projectile (Explosion)** pierce 40
>               - **Lifetime** lasts 0.05s
>               - **Damage** damage 1
>               - **Bonus damage (Moabs)** +1999 damage vs Moabs
>         - **FilterWithTag** moab Tag yes · tag Moabs · has Moab Tag yes
>       - **AttackMinimumRange** minimum Range 100
>   - **DamageTowerMutator** damage 2 · lasts -1s
>   - **ProjectileSpeedTowerMutator** speed Modifier 0.24 · lasts -1s
>     - **CheckTempleUnderLevel** temple Type Temple
>   - **AddAttackTowerMutator** lasts -1s
>     - **CheckTempleUnderLevel** temple Type Temple
>     - **Attack (PlaneSpawner1)** camo ✓ · attack Through Walls yes
>       - **Weapon** fire Between Rounds yes · cooldown 2s
>           - **Travel** lasts NaNs
>           - **CreateTower** height 250 · position At Target yes
>             - **Tower (SpectreA)** tower SpectreA
>         - **SubTowerFilter** base Sub Tower Id SpectreA · base Sub Tower Ids SpectreA · max Number Of Sub Towers 1 · check For Pre Existing yes
>   - **DamageTowerMutator** damage 2 · lasts -1s
>   - **ProjectileSpeedTowerMutator** speed Modifier 0.36 · lasts -1s
>     - **CheckTempleUnderLevel** temple Type Temple
>   - **AddAttackTowerMutator** lasts -1s
>     - **Attack (BallisticMissileV3)** camo ✗ · range ∞ · attack Through Walls yes
>       - **Weapon** cooldown 3s
>         - **Projectile** max pierce 1 · pierce 1
>           - **Travel** speed 270 · lasts 7.407s
>           - **Seeking** distance ∞ · track New Targets yes · max Seek Angle 180 · turn Rate 360
>             - **Projectile (Explosion)** pierce 40
>               - **Lifetime** lasts 0.05s
>               - **Damage** damage 1
>               - **Bonus damage (Moabs)** +1999 damage vs Moabs
>         - **FilterWithTag** moab Tag yes · tag Moabs · has Moab Tag yes
>       - **AttackMinimumRange** minimum Range 100
>   - **DamageTowerMutator** damage 4 · lasts -1s
>   - **ProjectileSpeedTowerMutator** speed Modifier 0.5 · lasts -1s
>   - **AddAttackTowerMutator** lasts -1s
>     - **Attack (PlaneSpawner2)** camo ✓ · attack Through Walls yes
>       - **Weapon** fire Between Rounds yes · cooldown 2s
>           - **Travel** lasts NaNs
>           - **CreateTower** height 250 · position At Target yes
>             - **Tower (SpectreVA)** tower SpectreVA
>         - **SubTowerFilter** base Sub Tower Id SpectreVA · base Sub Tower Ids SpectreVA · max Number Of Sub Towers 2 · check For Pre Existing yes
>   - **AddAttackTowerMutator** lasts -1s
>     - **CheckTempleUnderLevel** temple Type Temple
>     - **Attack (ArcaneBlast)** camo ✗ · range 65 · attack Through Walls yes
>       - **Weapon (Right)** cooldown 2s
>         - **SingleEmmisionTowardsTarget** offset 40
>         - **Projectile** pierce 15
>           - **Damage** damage 40
>           - **Travel** speed 200 · lasts 1.6s
>           - **Seeking** distance ∞ · track New Targets yes · max Seek Angle 180 · turn Rate 620
>       - **Weapon (Left)** cooldown 2s
>         - **SingleEmmisionTowardsTarget** offset -40
>         - **Projectile** pierce 15
>           - **Damage** damage 40
>           - **Travel** speed 200 · lasts 1.6s
>           - **Seeking** distance ∞ · track New Targets yes · max Seek Angle 180 · turn Rate 620
>       - **Weapon (Right (1))** cooldown 2s
>         - **SingleEmmisionTowardsTarget** offset 80
>         - **Projectile** pierce 15
>           - **Damage** damage 40
>           - **Travel** speed 200 · lasts 1.6s
>           - **Seeking** distance ∞ · track New Targets yes · max Seek Angle 180 · turn Rate 620
>       - **Weapon (Left (1))** cooldown 2s
>         - **SingleEmmisionTowardsTarget** offset -80
>         - **Projectile** pierce 15
>           - **Damage** damage 40
>           - **Travel** speed 200 · lasts 1.6s
>           - **Seeking** distance ∞ · track New Targets yes · max Seek Angle 180 · turn Rate 620
>   - **PierceTowerMutator** pierce 5 · lasts -1s
>   - **ProjectileSizeTowerMutator** size Modifier 0.15 · asset Size Modifier 0.075 · lasts -1s
>     - **CheckTempleUnderLevel** temple Type Temple
>   - **WindChanceTowerMutator** wind Chance 0.1 · lasts -1s
>     - **CheckTempleUnderLevel** temple Type Temple
>   - **AddAttackTowerMutator** lasts -1s
>     - **CheckTempleUnderLevel** temple Type Temple
>     - **Attack (StormBlast)** camo ✓ · range 65 · attack Through Walls yes
>       - **Weapon** cooldown 5s
>         - **Projectile** pierce 100
>           - **FilterOutTag (Projectile)** tag Bfb
>           - **FilterOutTag (Projectile) #2** tag Ddt
>           - **FilterOutTag (Projectile) #3** tag Zomg
>           - **FilterOutTag (Projectile) #4** tag Bad
>           - **FilterOutTag (Projectile) #5** tag Boss
>           - **Wind** distance Min 33 · distance Max ∞ · chance 1 · affect Moab yes · speed Multiplier 1
>             - **FilterOutTag (Projectile)** tag Bfb
>             - **FilterOutTag (Projectile) #2** tag Ddt
>             - **FilterOutTag (Projectile) #3** tag Zomg
>             - **FilterOutTag (Projectile) #4** tag Bad
>             - **FilterOutTag (Projectile) #5** tag Boss
>           - **RemoveMutatorsFromBloon (RemoveGlue)** key Glue · keys Glue
>           - **RemoveMutatorsFromBloon (RemoveIce)** key Ice · keys Ice
>           - **Lifetime** lasts 0.05s
>           - **RemoveBloonModifiers** cleanse Camo yes
>   - **PierceTowerMutator** pierce 5 · lasts -1s
>   - **ProjectileSizeTowerMutator** size Modifier 0.3 · asset Size Modifier 0.15 · lasts -1s
>     - **CheckTempleUnderLevel** temple Type Temple
>   - **AddAttackTowerMutator** lasts -1s
>     - **CheckTempleUnderLevel** temple Type Temple
>     - **Attack (ArcaneBlastV2)** camo ✗ · range 65 · attack Through Walls yes
>       - **Weapon (Right)** cooldown 2s
>         - **SingleEmmisionTowardsTarget** offset 40
>         - **Projectile** pierce 15
>           - **Damage** damage 60
>           - **Travel** speed 200 · lasts 1.6s
>           - **Seeking** distance ∞ · track New Targets yes · max Seek Angle 180 · turn Rate 620
>       - **Weapon (Left)** cooldown 2s
>         - **SingleEmmisionTowardsTarget** offset -40
>         - **Projectile** pierce 15
>           - **Damage** damage 60
>           - **Travel** speed 200 · lasts 1.6s
>           - **Seeking** distance ∞ · track New Targets yes · max Seek Angle 180 · turn Rate 620
>       - **Weapon (Right (1))** cooldown 2s
>         - **SingleEmmisionTowardsTarget** offset 80
>         - **Projectile** pierce 15
>           - **Damage** damage 60
>           - **Travel** speed 200 · lasts 1.6s
>           - **Seeking** distance ∞ · track New Targets yes · max Seek Angle 180 · turn Rate 620
>       - **Weapon (Left (1))** cooldown 2s
>         - **SingleEmmisionTowardsTarget** offset -80
>         - **Projectile** pierce 15
>           - **Damage** damage 60
>           - **Travel** speed 200 · lasts 1.6s
>           - **Seeking** distance ∞ · track New Targets yes · max Seek Angle 180 · turn Rate 620
>   - **WindChanceTowerMutator** wind Chance 0.2 · lasts -1s
>   - **AddAttackTowerMutator** lasts -1s
>     - **Attack (StormBlastV2)** camo ✓ · range 65 · attack Through Walls yes
>       - **Weapon** cooldown 5s
>         - **Projectile** pierce 100
>           - **FilterOutTag (Projectile)** tag Zomg
>           - **FilterOutTag (Projectile) #2** tag Bad
>           - **FilterOutTag (Projectile) #3** tag Boss
>           - **FilterOutTag (Projectile) #4** tag Mad
>           - **Wind** distance Min 33 · distance Max ∞ · chance 1 · affect Moab yes · speed Multiplier 1
>             - **FilterOutTag (Projectile)** tag Zomg
>             - **FilterOutTag (Projectile) #2** tag Bad
>             - **FilterOutTag (Projectile) #3** tag Boss
>             - **FilterOutTag (Projectile) #4** tag Mad
>           - **RemoveMutatorsFromBloon (RemoveGlue)** key Glue · keys Glue
>           - **RemoveMutatorsFromBloon (RemoveIce)** key Ice · keys Ice
>           - **Lifetime** lasts 0.05s
>           - **CollideExtraPierceReduction (Bfb)** bloon Tag Bfb · extra Amount 4
>           - **CollideExtraPierceReduction (Ddt)** bloon Tag Ddt · extra Amount 4
>           - **RemoveBloonModifiers** cleanse Camo yes
>   - **AddAttackTowerMutator** lasts -1s
>     - **Attack (ArcaneBlastV3)** camo ✗ · range 65 · attack Through Walls yes
>       - **Weapon (Right)** cooldown 2s
>         - **SingleEmmisionTowardsTarget** offset 40
>         - **Projectile** pierce 15
>           - **Damage** damage 80
>           - **Travel** speed 200 · lasts 1.6s
>           - **Seeking** distance ∞ · track New Targets yes · max Seek Angle 180 · turn Rate 620
>       - **Weapon (Left)** cooldown 2s
>         - **SingleEmmisionTowardsTarget** offset -40
>         - **Projectile** pierce 15
>           - **Damage** damage 80
>           - **Travel** speed 200 · lasts 1.6s
>           - **Seeking** distance ∞ · track New Targets yes · max Seek Angle 180 · turn Rate 620
>       - **Weapon (Right (1))** cooldown 2s
>         - **SingleEmmisionTowardsTarget** offset 80
>         - **Projectile** pierce 15
>           - **Damage** damage 80
>           - **Travel** speed 200 · lasts 1.6s
>           - **Seeking** distance ∞ · track New Targets yes · max Seek Angle 180 · turn Rate 620
>       - **Weapon (Left (1))** cooldown 2s
>         - **SingleEmmisionTowardsTarget** offset -80
>         - **Projectile** pierce 15
>           - **Damage** damage 80
>           - **Travel** speed 200 · lasts 1.6s
>           - **Seeking** distance ∞ · track New Targets yes · max Seek Angle 180 · turn Rate 620
>       - **Weapon (Right (2))** cooldown 2s
>         - **SingleEmmisionTowardsTarget** offset 120
>         - **Projectile** pierce 15
>           - **Damage** damage 80
>           - **Travel** speed 200 · lasts 1.6s
>           - **Seeking** distance ∞ · track New Targets yes · max Seek Angle 180 · turn Rate 620
>       - **Weapon (Left (2))** cooldown 2s
>         - **SingleEmmisionTowardsTarget** offset -120
>         - **Projectile** pierce 15
>           - **Damage** damage 80
>           - **Travel** speed 200 · lasts 1.6s
>           - **Seeking** distance ∞ · track New Targets yes · max Seek Angle 180 · turn Rate 620
>   - **PierceTowerMutator** pierce 10 · lasts -1s
>   - **ProjectileSizeTowerMutator** size Modifier 0.45 · asset Size Modifier 0.225 · lasts -1s
>   - **AddAttackTowerMutator** lasts -1s
>     - **Attack (AvatarSpawner)** camo ✓ · range 65 · attack Through Walls yes
>       - **Weapon** cooldown 30s
>         - **Projectile** pierce 1
>           - **CreateTower** position At Target yes · use Parent Target Priority yes
>             - **Tower (SunAvatarMini)** tower SunAvatarMini
>           - **Lifetime** lasts 0.05s
>         - **WeaponRateMin** min 30
>       - **RandomPosition** min Distance 12 · max Distance 65 · target Radius 6 · point Distance 2 · dont Use Tower Position yes · area Type Land · use Inverted yes
>   - **RangeTowerMutator** range Increase 5 · lasts -1s
>   - **AddBehaviorToTowerMutator** lasts -1s
>     - **CheckTempleUnderLevel** temple Type Temple
>     - **PerRoundCashBonusTower** cash Per Round 500 · lasts 1s · distribute Cash yes
>   - **AddBehaviorToTowerMutator (15001)** lasts -1s
>     - **BonusCashZone** multiplier 1.5 · stack Name TempleBonusCash · group Name Temple · stack Limit 1
>   - **AddBehaviorToTowerMutator (15001_EndOfRoundCash)** lasts -1s
>     - **CheckTempleUnderLevel** temple Type Temple
>     - **PerRoundCashBonusTower** cash Per Round 2000 · lasts 1s · distribute Cash yes
>   - **AddBehaviorToTowerMutator** lasts -1s
>     - **Attack speed buff** multiplier 0.9
>   - **AddBehaviorToTowerMutator** lasts -1s
>     - **CheckTempleUnderLevel** temple Type Temple
>     - **Discount** max Stack Size 1 · discount Multiplier 0.1 · stack Limit 1 · stack Name TempleDiscountZoneMinor
>   - **AddBehaviorToTowerMutator (30001_PierceZone)** lasts -1s
>     - **Pierce buff** pierce 3
>   - **AddBehaviorToTowerMutator (30001)** lasts -1s
>     - **Range buff** multiplier 0.2
>   - **AddBehaviorToTowerMutator** lasts -1s
>     - **Damage buff** increase 1
>   - **AddBehaviorToTowerMutator (40001)** lasts -1s
>     - **Attack speed buff** multiplier 0.9
>   - **AddBehaviorToTowerMutator (40001_EndOfRoundCash)** lasts -1s
>     - **PerRoundCashBonusTower** cash Per Round 5000 · lasts 1s · distribute Cash yes
>   - **AddBehaviorToTowerMutator** lasts -1s
>     - **Discount** max Stack Size 1 · discount Multiplier 0.2 · stack Limit 1 · stack Name TempleDiscountZoneMajor
>   - **AddBehaviorToTowerMutator** lasts -1s
>     - **Damage buff** increase 1
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 5 · True Sun God**
**$500,000** · E $425,000 · H $540,000 · I $600,000
Total $627,000 · XP to unlock 150,000
*Tremble before the AWESOME power of the TRUE Sun God!!*
%% col-break:68 %%
**Changes** (500)
- **Attack › Weapon › Projectile › Travel**: lasts 0.6s → lasts 0.3s
- **Attack › Weapon › Projectile › Damage**: damage 5 → damage 15
- **MonkeyTemple**: tower Group Count 3 → tower Group Count 4 · upgrade Animation 2 → upgrade Animation 3 · weapon Delay 4 → weapon Delay 5 · temple Id Temple → temple Id TrueTemple · transformation Animation 2 · transformation Weapon Delay 5
- new **TempleTowerMutatorGroupTierTwo (Primary_10001) › AddAttackTowerMutator**: lasts -1s
- new **TempleTowerMutatorGroupTierTwo (Primary_10001) › AddAttackTowerMutator › CheckTempleUnderLevel**: temple Type TrueTemple
- new **TempleTowerMutatorGroupTierTwo (Primary_10001) › AddAttackTowerMutator › Attack (TrueGoldenGlaives)**: camo ✗ · range 65 · attack Through Walls yes
- new **TempleTowerMutatorGroupTierTwo (Primary_10001) › AddAttackTowerMutator › Attack (TrueGoldenGlaives) › Weapon**: cooldown 1.3s
- new **TempleTowerMutatorGroupTierTwo (Primary_10001) › AddAttackTowerMutator › Attack (TrueGoldenGlaives) › Weapon › Projectile**: pierce 50
- new **TempleTowerMutatorGroupTierTwo (Primary_10001) › AddAttackTowerMutator › Attack (TrueGoldenGlaives) › Weapon › Projectile › Bounces to new target**: distance 150 · max Bounces ∞
- new **TempleTowerMutatorGroupTierTwo (Primary_10001) › AddAttackTowerMutator › Attack (TrueGoldenGlaives) › Weapon › Projectile › Damage**: damage 50
- new **TempleTowerMutatorGroupTierTwo (Primary_10001) › AddAttackTowerMutator › Attack (TrueGoldenGlaives) › Weapon › Projectile › FollowPath**: path 0, 0, 0, -4.663, 17.84, 0, -7.93, 33.93, 0, -9.912, 48.33, 0, -10.73, 61.09, 0, -10.48, 72.27, 0, -9.297, 81.92, 0, -7.284, 90.08, 0, -4.556, 96.81, 0, -1.228, 102.2, 0, 2.588, 106.2, 0, 6.777, 109, 0, 11.22, 110.5, 0, 15.82, 110.9, 0, 20.44, 110.1, 0, 24.99, 108.3, 0, 29.34, 105.5, 0, 33.37, 101.7, 0, 36.99, 97.06, 0, 40.07, 91.52, 0, 42.49, 85.19, 0, 44.16, 78.1, 0, 44.94, 70.31, 0, 44.73, 61.89, 0, 43.42, 52.87, 0, 40.88, 43.3, 0, 37.01, 33.25, 0, 31.7, 22.77, 0, 24.82, 11.9, 0, 16.27, 0.7, 0 · destroy At End Of Path yes · speed 250
- new **TempleTowerMutatorGroupTierTwo (Primary_10001) › AddAttackTowerMutator › Attack (TrueGoldenGlaives) › Weapon › Projectile › Travel**: speed 250 · lasts 2s
- new **TempleTowerMutatorGroupTierTwo (Primary_15001) › ReloadTimeTowerMutator**: multiplier 0.1 · lasts -1s
- new **TempleTowerMutatorGroupTierTwo (Primary_15001) › ReloadTimeTowerMutator › CheckTempleUnderLevel**: temple Type TrueTemple
- new **TempleTowerMutatorGroupTierTwo (Primary_20001) › AddAttackTowerMutator**: lasts -1s
- new **TempleTowerMutatorGroupTierTwo (Primary_20001) › AddAttackTowerMutator › CheckTempleUnderLevel**: temple Type TrueTemple
- new **TempleTowerMutatorGroupTierTwo (Primary_20001) › AddAttackTowerMutator › Attack (TrueGoldenGlaivesV2)**: camo ✗ · range 65 · attack Through Walls yes
- new **TempleTowerMutatorGroupTierTwo (Primary_20001) › AddAttackTowerMutator › Attack (TrueGoldenGlaivesV2) › Weapon**: cooldown 0.8s
- new **TempleTowerMutatorGroupTierTwo (Primary_20001) › AddAttackTowerMutator › Attack (TrueGoldenGlaivesV2) › Weapon › Projectile**: pierce 50
- new **TempleTowerMutatorGroupTierTwo (Primary_20001) › AddAttackTowerMutator › Attack (TrueGoldenGlaivesV2) › Weapon › Projectile › Bounces to new target**: distance 150 · max Bounces ∞
- new **TempleTowerMutatorGroupTierTwo (Primary_20001) › AddAttackTowerMutator › Attack (TrueGoldenGlaivesV2) › Weapon › Projectile › Damage**: damage 100
- new **TempleTowerMutatorGroupTierTwo (Primary_20001) › AddAttackTowerMutator › Attack (TrueGoldenGlaivesV2) › Weapon › Projectile › FollowPath**: path 0, 0, 0, -4.663, 17.84, 0, -7.93, 33.93, 0, -9.912, 48.33, 0, -10.73, 61.09, 0, -10.48, 72.27, 0, -9.297, 81.92, 0, -7.284, 90.08, 0, -4.556, 96.81, 0, -1.228, 102.2, 0, 2.588, 106.2, 0, 6.777, 109, 0, 11.22, 110.5, 0, 15.82, 110.9, 0, 20.44, 110.1, 0, 24.99, 108.3, 0, 29.34, 105.5, 0, 33.37, 101.7, 0, 36.99, 97.06, 0, 40.07, 91.52, 0, 42.49, 85.19, 0, 44.16, 78.1, 0, 44.94, 70.31, 0, 44.73, 61.89, 0, 43.42, 52.87, 0, 40.88, 43.3, 0, 37.01, 33.25, 0, 31.7, 22.77, 0, 24.82, 11.9, 0, 16.27, 0.7, 0 · destroy At End Of Path yes · speed 250
- new **TempleTowerMutatorGroupTierTwo (Primary_20001) › AddAttackTowerMutator › Attack (TrueGoldenGlaivesV2) › Weapon › Projectile › Travel**: speed 250 · lasts 2s
- new **TempleTowerMutatorGroupTierTwo (Primary_25001) › ReloadTimeTowerMutator**: multiplier 0.2 · lasts -1s
- new **TempleTowerMutatorGroupTierTwo (Primary_25001) › ReloadTimeTowerMutator › CheckTempleUnderLevel**: temple Type TrueTemple
- new **TempleTowerMutatorGroupTierTwo (Primary_30001) › AddAttackTowerMutator**: lasts -1s
- new **TempleTowerMutatorGroupTierTwo (Primary_30001) › AddAttackTowerMutator › CheckTempleUnderLevel**: temple Type TrueTemple
- new **TempleTowerMutatorGroupTierTwo (Primary_30001) › AddAttackTowerMutator › Attack (TrueBladeShooter)**: camo ✗ · range 65 · attack Through Walls yes
- new **TempleTowerMutatorGroupTierTwo (Primary_30001) › AddAttackTowerMutator › Attack (TrueBladeShooter) › Weapon**: cooldown 2s
- new **TempleTowerMutatorGroupTierTwo (Primary_30001) › AddAttackTowerMutator › Attack (TrueBladeShooter) › Weapon › Emission**: spread 360° · offset 22.5 · count 8
- new **TempleTowerMutatorGroupTierTwo (Primary_30001) › AddAttackTowerMutator › Attack (TrueBladeShooter) › Weapon › Projectile**: pierce 100
- new **TempleTowerMutatorGroupTierTwo (Primary_30001) › AddAttackTowerMutator › Attack (TrueBladeShooter) › Weapon › Projectile › Damage**: damage 100
- new **TempleTowerMutatorGroupTierTwo (Primary_30001) › AddAttackTowerMutator › Attack (TrueBladeShooter) › Weapon › Projectile › Travel**: speed 160 · lasts 3.125s
- new **TempleTowerMutatorGroupTierTwo (Primary_35001) › ReloadTimeTowerMutator**: multiplier 0.3 · lasts -1s
- new **TempleTowerMutatorGroupTierTwo (Primary_35001) › ReloadTimeTowerMutator › CheckTempleUnderLevel**: temple Type TrueTemple
- new **TempleTowerMutatorGroupTierTwo (Primary_40001) › AddAttackTowerMutator**: lasts -1s
- new **TempleTowerMutatorGroupTierTwo (Primary_40001) › AddAttackTowerMutator › Attack (TrueGoldenGlaivesV3)**: camo ✗ · range 65 · attack Through Walls yes
- new **TempleTowerMutatorGroupTierTwo (Primary_40001) › AddAttackTowerMutator › Attack (TrueGoldenGlaivesV3) › Weapon**: cooldown 0.5s
- new **TempleTowerMutatorGroupTierTwo (Primary_40001) › AddAttackTowerMutator › Attack (TrueGoldenGlaivesV3) › Weapon › Projectile**: pierce 50
- new **TempleTowerMutatorGroupTierTwo (Primary_40001) › AddAttackTowerMutator › Attack (TrueGoldenGlaivesV3) › Weapon › Projectile › Bounces to new target**: distance 150 · max Bounces ∞
- new **TempleTowerMutatorGroupTierTwo (Primary_40001) › AddAttackTowerMutator › Attack (TrueGoldenGlaivesV3) › Weapon › Projectile › Damage**: damage 150
- new **TempleTowerMutatorGroupTierTwo (Primary_40001) › AddAttackTowerMutator › Attack (TrueGoldenGlaivesV3) › Weapon › Projectile › FollowPath**: path 0, 0, 0, -4.663, 17.84, 0, -7.93, 33.93, 0, -9.912, 48.33, 0, -10.73, 61.09, 0, -10.48, 72.27, 0, -9.297, 81.92, 0, -7.284, 90.08, 0, -4.556, 96.81, 0, -1.228, 102.2, 0, 2.588, 106.2, 0, 6.777, 109, 0, 11.22, 110.5, 0, 15.82, 110.9, 0, 20.44, 110.1, 0, 24.99, 108.3, 0, 29.34, 105.5, 0, 33.37, 101.7, 0, 36.99, 97.06, 0, 40.07, 91.52, 0, 42.49, 85.19, 0, 44.16, 78.1, 0, 44.94, 70.31, 0, 44.73, 61.89, 0, 43.42, 52.87, 0, 40.88, 43.3, 0, 37.01, 33.25, 0, 31.7, 22.77, 0, 24.82, 11.9, 0, 16.27, 0.7, 0 · destroy At End Of Path yes · speed 250
- new **TempleTowerMutatorGroupTierTwo (Primary_40001) › AddAttackTowerMutator › Attack (TrueGoldenGlaivesV3) › Weapon › Projectile › Travel**: speed 250 · lasts 2s
- new **TempleTowerMutatorGroupTierTwo (Primary_45001) › ReloadTimeTowerMutator**: multiplier 0.4 · lasts -1s
- new **TempleTowerMutatorGroupTierTwo (Primary_50001) › AddAttackTowerMutator**: lasts -1s
- new **TempleTowerMutatorGroupTierTwo (Primary_50001) › AddAttackTowerMutator › Attack (TrueBladeShooterV2)**: camo ✗ · range 65 · attack Through Walls yes
- new **TempleTowerMutatorGroupTierTwo (Primary_50001) › AddAttackTowerMutator › Attack (TrueBladeShooterV2) › Weapon**: cooldown 1.5s
- new **TempleTowerMutatorGroupTierTwo (Primary_50001) › AddAttackTowerMutator › Attack (TrueBladeShooterV2) › Weapon › Emission**: spread 360° · offset 22.5 · count 8
- new **TempleTowerMutatorGroupTierTwo (Primary_50001) › AddAttackTowerMutator › Attack (TrueBladeShooterV2) › Weapon › Projectile**: pierce 200
- new **TempleTowerMutatorGroupTierTwo (Primary_50001) › AddAttackTowerMutator › Attack (TrueBladeShooterV2) › Weapon › Projectile › Damage**: damage 250
- new **TempleTowerMutatorGroupTierTwo (Primary_50001) › AddAttackTowerMutator › Attack (TrueBladeShooterV2) › Weapon › Projectile › Travel**: speed 160 · lasts 3.125s
- new **TempleTowerMutatorGroupTierTwo (Military_10001) › AddAttackTowerMutator**: lasts -1s
- new **TempleTowerMutatorGroupTierTwo (Military_10001) › AddAttackTowerMutator › CheckTempleUnderLevel**: temple Type TrueTemple
- new **TempleTowerMutatorGroupTierTwo (Military_10001) › AddAttackTowerMutator › Attack (TrueBallisticMissile)**: camo ✗ · range ∞ · attack Through Walls yes
- new **TempleTowerMutatorGroupTierTwo (Military_10001) › AddAttackTowerMutator › Attack (TrueBallisticMissile) › Weapon**: cooldown 12s
- new **TempleTowerMutatorGroupTierTwo (Military_10001) › AddAttackTowerMutator › Attack (TrueBallisticMissile) › Weapon › Projectile**: max pierce 1 · pierce 1
- new **TempleTowerMutatorGroupTierTwo (Military_10001) › AddAttackTowerMutator › Attack (TrueBallisticMissile) › Weapon › Projectile › Travel**: speed 350 · lasts 5.714s
- new **TempleTowerMutatorGroupTierTwo (Military_10001) › AddAttackTowerMutator › Attack (TrueBallisticMissile) › Weapon › Projectile › Seeking**: distance ∞ · track New Targets yes · max Seek Angle 180 · turn Rate 360
- new **TempleTowerMutatorGroupTierTwo (Military_10001) › AddAttackTowerMutator › Attack (TrueBallisticMissile) › Weapon › Projectile › On hit › Projectile (Explosion)**: pierce 40
- new **TempleTowerMutatorGroupTierTwo (Military_10001) › AddAttackTowerMutator › Attack (TrueBallisticMissile) › Weapon › Projectile › On hit › Projectile (Explosion) › Lifetime**: lasts 0.05s
- new **TempleTowerMutatorGroupTierTwo (Military_10001) › AddAttackTowerMutator › Attack (TrueBallisticMissile) › Weapon › Projectile › On hit › Projectile (Explosion) › Damage**: damage 1
- new **TempleTowerMutatorGroupTierTwo (Military_10001) › AddAttackTowerMutator › Attack (TrueBallisticMissile) › Weapon › Projectile › On hit › Projectile (Explosion) › Bonus damage (Moabs)**: +1999 damage vs Moabs
- new **TempleTowerMutatorGroupTierTwo (Military_10001) › AddAttackTowerMutator › Attack (TrueBallisticMissile) › Filter › FilterWithTag**: moab Tag yes · tag Moabs · has Moab Tag yes
- new **TempleTowerMutatorGroupTierTwo (Military_10001) › AddAttackTowerMutator › Attack (TrueBallisticMissile) › AttackMinimumRange**: minimum Range 100
- new **TempleTowerMutatorGroupTierTwo (Military_15001) › DamageTowerMutator**: damage 2 · lasts -1s
- new **TempleTowerMutatorGroupTierTwo (Military_15001) › ProjectileSpeedTowerMutator**: speed Modifier 0.12 · lasts -1s
- new **TempleTowerMutatorGroupTierTwo (Military_15001) › ProjectileSpeedTowerMutator › CheckTempleUnderLevel**: temple Type TrueTemple
- new **TempleTowerMutatorGroupTierTwo (Military_20001) › AddAttackTowerMutator**: lasts -1s
- new **TempleTowerMutatorGroupTierTwo (Military_20001) › AddAttackTowerMutator › CheckTempleUnderLevel**: temple Type TrueTemple
- new **TempleTowerMutatorGroupTierTwo (Military_20001) › AddAttackTowerMutator › Attack (TrueBallisticMissileV2)**: camo ✗ · range ∞ · attack Through Walls yes
- new **TempleTowerMutatorGroupTierTwo (Military_20001) › AddAttackTowerMutator › Attack (TrueBallisticMissileV2) › Weapon**: cooldown 6s
- new **TempleTowerMutatorGroupTierTwo (Military_20001) › AddAttackTowerMutator › Attack (TrueBallisticMissileV2) › Weapon › Projectile**: max pierce 1 · pierce 1
- new **TempleTowerMutatorGroupTierTwo (Military_20001) › AddAttackTowerMutator › Attack (TrueBallisticMissileV2) › Weapon › Projectile › Travel**: speed 350 · lasts 5.714s
- new **TempleTowerMutatorGroupTierTwo (Military_20001) › AddAttackTowerMutator › Attack (TrueBallisticMissileV2) › Weapon › Projectile › Seeking**: distance ∞ · track New Targets yes · max Seek Angle 180 · turn Rate 360
- new **TempleTowerMutatorGroupTierTwo (Military_20001) › AddAttackTowerMutator › Attack (TrueBallisticMissileV2) › Weapon › Projectile › On hit › Projectile (Explosion)**: pierce 40
- new **TempleTowerMutatorGroupTierTwo (Military_20001) › AddAttackTowerMutator › Attack (TrueBallisticMissileV2) › Weapon › Projectile › On hit › Projectile (Explosion) › Lifetime**: lasts 0.05s
- new **TempleTowerMutatorGroupTierTwo (Military_20001) › AddAttackTowerMutator › Attack (TrueBallisticMissileV2) › Weapon › Projectile › On hit › Projectile (Explosion) › Damage**: damage 1
- new **TempleTowerMutatorGroupTierTwo (Military_20001) › AddAttackTowerMutator › Attack (TrueBallisticMissileV2) › Weapon › Projectile › On hit › Projectile (Explosion) › Bonus damage (Moabs)**: +1999 damage vs Moabs
- new **TempleTowerMutatorGroupTierTwo (Military_20001) › AddAttackTowerMutator › Attack (TrueBallisticMissileV2) › Filter › FilterWithTag**: moab Tag yes · tag Moabs · has Moab Tag yes
- new **TempleTowerMutatorGroupTierTwo (Military_20001) › AddAttackTowerMutator › Attack (TrueBallisticMissileV2) › AttackMinimumRange**: minimum Range 100
- new **TempleTowerMutatorGroupTierTwo (Military_25001) › DamageTowerMutator**: damage 2 · lasts -1s
- new **TempleTowerMutatorGroupTierTwo (Military_25001) › ProjectileSpeedTowerMutator**: speed Modifier 0.24 · lasts -1s
- new **TempleTowerMutatorGroupTierTwo (Military_25001) › ProjectileSpeedTowerMutator › CheckTempleUnderLevel**: temple Type TrueTemple
- new **TempleTowerMutatorGroupTierTwo (Military_30001) › AddAttackTowerMutator**: lasts -1s
- new **TempleTowerMutatorGroupTierTwo (Military_30001) › AddAttackTowerMutator › CheckTempleUnderLevel**: temple Type TrueTemple
- new **TempleTowerMutatorGroupTierTwo (Military_30001) › AddAttackTowerMutator › Attack (TruePlaneSpawner1)**: camo ✓ · attack Through Walls yes
- new **TempleTowerMutatorGroupTierTwo (Military_30001) › AddAttackTowerMutator › Attack (TruePlaneSpawner1) › Weapon**: fire Between Rounds yes · cooldown 2s
- new **TempleTowerMutatorGroupTierTwo (Military_30001) › AddAttackTowerMutator › Attack (TruePlaneSpawner1) › Weapon › Projectile › Travel**: lasts NaNs
- new **TempleTowerMutatorGroupTierTwo (Military_30001) › AddAttackTowerMutator › Attack (TruePlaneSpawner1) › Weapon › Projectile › CreateTower**: height 250 · position At Target yes
- new **TempleTowerMutatorGroupTierTwo (Military_30001) › AddAttackTowerMutator › Attack (TruePlaneSpawner1) › Weapon › Projectile › CreateTower › Tower (SpectreC)**: tower SpectreC
- new **TempleTowerMutatorGroupTierTwo (Military_30001) › AddAttackTowerMutator › Attack (TruePlaneSpawner1) › Weapon › SubTowerFilter**: base Sub Tower Id SpectreC · base Sub Tower Ids SpectreC · max Number Of Sub Towers 1 · check For Pre Existing yes
- new **TempleTowerMutatorGroupTierTwo (Military_35001) › DamageTowerMutator**: damage 2 · lasts -1s
- new **TempleTowerMutatorGroupTierTwo (Military_35001) › ProjectileSpeedTowerMutator**: speed Modifier 0.36 · lasts -1s
- new **TempleTowerMutatorGroupTierTwo (Military_35001) › ProjectileSpeedTowerMutator › CheckTempleUnderLevel**: temple Type TrueTemple
- new **TempleTowerMutatorGroupTierTwo (Military_40001) › AddAttackTowerMutator**: lasts -1s
- new **TempleTowerMutatorGroupTierTwo (Military_40001) › AddAttackTowerMutator › Attack (TrueBallisticMissileV3)**: camo ✗ · range ∞ · attack Through Walls yes
- new **TempleTowerMutatorGroupTierTwo (Military_40001) › AddAttackTowerMutator › Attack (TrueBallisticMissileV3) › Weapon**: cooldown 3s
- new **TempleTowerMutatorGroupTierTwo (Military_40001) › AddAttackTowerMutator › Attack (TrueBallisticMissileV3) › Weapon › Projectile**: max pierce 1 · pierce 1
- new **TempleTowerMutatorGroupTierTwo (Military_40001) › AddAttackTowerMutator › Attack (TrueBallisticMissileV3) › Weapon › Projectile › Travel**: speed 350 · lasts 5.714s
- new **TempleTowerMutatorGroupTierTwo (Military_40001) › AddAttackTowerMutator › Attack (TrueBallisticMissileV3) › Weapon › Projectile › Seeking**: distance ∞ · track New Targets yes · max Seek Angle 180 · turn Rate 360
- new **TempleTowerMutatorGroupTierTwo (Military_40001) › AddAttackTowerMutator › Attack (TrueBallisticMissileV3) › Weapon › Projectile › On hit › Projectile (Explosion)**: pierce 40
- new **TempleTowerMutatorGroupTierTwo (Military_40001) › AddAttackTowerMutator › Attack (TrueBallisticMissileV3) › Weapon › Projectile › On hit › Projectile (Explosion) › Lifetime**: lasts 0.05s
- new **TempleTowerMutatorGroupTierTwo (Military_40001) › AddAttackTowerMutator › Attack (TrueBallisticMissileV3) › Weapon › Projectile › On hit › Projectile (Explosion) › Damage**: damage 1
- new **TempleTowerMutatorGroupTierTwo (Military_40001) › AddAttackTowerMutator › Attack (TrueBallisticMissileV3) › Weapon › Projectile › On hit › Projectile (Explosion) › Bonus damage (Moabs)**: +1999 damage vs Moabs
- new **TempleTowerMutatorGroupTierTwo (Military_40001) › AddAttackTowerMutator › Attack (TrueBallisticMissileV3) › Filter › FilterWithTag**: moab Tag yes · tag Moabs · has Moab Tag yes
- new **TempleTowerMutatorGroupTierTwo (Military_40001) › AddAttackTowerMutator › Attack (TrueBallisticMissileV3) › AttackMinimumRange**: minimum Range 100
- new **TempleTowerMutatorGroupTierTwo (Military_45001) › DamageTowerMutator**: damage 4 · lasts -1s
- new **TempleTowerMutatorGroupTierTwo (Military_45001) › ProjectileSpeedTowerMutator**: speed Modifier 0.5 · lasts -1s
- new **TempleTowerMutatorGroupTierTwo (Military_50001) › AddAttackTowerMutator**: lasts -1s
- new **TempleTowerMutatorGroupTierTwo (Military_50001) › AddAttackTowerMutator › Attack (TruePlaneSpawner2)**: camo ✓ · attack Through Walls yes
- new **TempleTowerMutatorGroupTierTwo (Military_50001) › AddAttackTowerMutator › Attack (TruePlaneSpawner2) › Weapon**: fire Between Rounds yes · cooldown 2s
- new **TempleTowerMutatorGroupTierTwo (Military_50001) › AddAttackTowerMutator › Attack (TruePlaneSpawner2) › Weapon › Projectile › Travel**: lasts NaNs
- new **TempleTowerMutatorGroupTierTwo (Military_50001) › AddAttackTowerMutator › Attack (TruePlaneSpawner2) › Weapon › Projectile › CreateTower**: height 250 · position At Target yes
- new **TempleTowerMutatorGroupTierTwo (Military_50001) › AddAttackTowerMutator › Attack (TruePlaneSpawner2) › Weapon › Projectile › CreateTower › Tower (SpectreVC)**: tower SpectreVC
- new **TempleTowerMutatorGroupTierTwo (Military_50001) › AddAttackTowerMutator › Attack (TruePlaneSpawner2) › Weapon › SubTowerFilter**: base Sub Tower Id SpectreVC · base Sub Tower Ids SpectreVC · max Number Of Sub Towers 2 · check For Pre Existing yes
- new **TempleTowerMutatorGroupTierTwo (Magic_10001) › AddAttackTowerMutator**: lasts -1s
- new **TempleTowerMutatorGroupTierTwo (Magic_10001) › AddAttackTowerMutator › CheckTempleUnderLevel**: temple Type TrueTemple
- new **TempleTowerMutatorGroupTierTwo (Magic_10001) › AddAttackTowerMutator › Attack (TrueArcaneBlast)**: camo ✗ · range 65 · attack Through Walls yes
- new **TempleTowerMutatorGroupTierTwo (Magic_10001) › AddAttackTowerMutator › Attack (TrueArcaneBlast) › Weapon (Right)**: cooldown 2s
- new **TempleTowerMutatorGroupTierTwo (Magic_10001) › AddAttackTowerMutator › Attack (TrueArcaneBlast) › Weapon (Right) › SingleEmmisionTowardsTarget**: offset 60
- new **TempleTowerMutatorGroupTierTwo (Magic_10001) › AddAttackTowerMutator › Attack (TrueArcaneBlast) › Weapon (Right) › Projectile**: pierce 15
- new **TempleTowerMutatorGroupTierTwo (Magic_10001) › AddAttackTowerMutator › Attack (TrueArcaneBlast) › Weapon (Right) › Projectile › Damage**: damage 40
- new **TempleTowerMutatorGroupTierTwo (Magic_10001) › AddAttackTowerMutator › Attack (TrueArcaneBlast) › Weapon (Right) › Projectile › Travel**: speed 200 · lasts 1.6s
- new **TempleTowerMutatorGroupTierTwo (Magic_10001) › AddAttackTowerMutator › Attack (TrueArcaneBlast) › Weapon (Right) › Projectile › Seeking**: distance ∞ · track New Targets yes · max Seek Angle 180 · turn Rate 620
- new **TempleTowerMutatorGroupTierTwo (Magic_10001) › AddAttackTowerMutator › Attack (TrueArcaneBlast) › Weapon (Left)**: cooldown 2s
- new **TempleTowerMutatorGroupTierTwo (Magic_10001) › AddAttackTowerMutator › Attack (TrueArcaneBlast) › Weapon (Left) › SingleEmmisionTowardsTarget**: offset -60
- new **TempleTowerMutatorGroupTierTwo (Magic_10001) › AddAttackTowerMutator › Attack (TrueArcaneBlast) › Weapon (Left) › Projectile**: pierce 15
- new **TempleTowerMutatorGroupTierTwo (Magic_10001) › AddAttackTowerMutator › Attack (TrueArcaneBlast) › Weapon (Left) › Projectile › Damage**: damage 40
- new **TempleTowerMutatorGroupTierTwo (Magic_10001) › AddAttackTowerMutator › Attack (TrueArcaneBlast) › Weapon (Left) › Projectile › Travel**: speed 200 · lasts 1.6s
- new **TempleTowerMutatorGroupTierTwo (Magic_10001) › AddAttackTowerMutator › Attack (TrueArcaneBlast) › Weapon (Left) › Projectile › Seeking**: distance ∞ · track New Targets yes · max Seek Angle 180 · turn Rate 620
- new **TempleTowerMutatorGroupTierTwo (Magic_10001) › AddAttackTowerMutator › Attack (TrueArcaneBlast) › Weapon (Right (1))**: cooldown 2s
- new **TempleTowerMutatorGroupTierTwo (Magic_10001) › AddAttackTowerMutator › Attack (TrueArcaneBlast) › Weapon (Right (1)) › SingleEmmisionTowardsTarget**: offset 100
- new **TempleTowerMutatorGroupTierTwo (Magic_10001) › AddAttackTowerMutator › Attack (TrueArcaneBlast) › Weapon (Right (1)) › Projectile**: pierce 15
- new **TempleTowerMutatorGroupTierTwo (Magic_10001) › AddAttackTowerMutator › Attack (TrueArcaneBlast) › Weapon (Right (1)) › Projectile › Damage**: damage 40
- new **TempleTowerMutatorGroupTierTwo (Magic_10001) › AddAttackTowerMutator › Attack (TrueArcaneBlast) › Weapon (Right (1)) › Projectile › Travel**: speed 200 · lasts 1.6s
- new **TempleTowerMutatorGroupTierTwo (Magic_10001) › AddAttackTowerMutator › Attack (TrueArcaneBlast) › Weapon (Right (1)) › Projectile › Seeking**: distance ∞ · track New Targets yes · max Seek Angle 180 · turn Rate 620
- new **TempleTowerMutatorGroupTierTwo (Magic_10001) › AddAttackTowerMutator › Attack (TrueArcaneBlast) › Weapon (Left (1))**: cooldown 2s
- new **TempleTowerMutatorGroupTierTwo (Magic_10001) › AddAttackTowerMutator › Attack (TrueArcaneBlast) › Weapon (Left (1)) › SingleEmmisionTowardsTarget**: offset -100
- new **TempleTowerMutatorGroupTierTwo (Magic_10001) › AddAttackTowerMutator › Attack (TrueArcaneBlast) › Weapon (Left (1)) › Projectile**: pierce 15
- new **TempleTowerMutatorGroupTierTwo (Magic_10001) › AddAttackTowerMutator › Attack (TrueArcaneBlast) › Weapon (Left (1)) › Projectile › Damage**: damage 40
- new **TempleTowerMutatorGroupTierTwo (Magic_10001) › AddAttackTowerMutator › Attack (TrueArcaneBlast) › Weapon (Left (1)) › Projectile › Travel**: speed 200 · lasts 1.6s
- new **TempleTowerMutatorGroupTierTwo (Magic_10001) › AddAttackTowerMutator › Attack (TrueArcaneBlast) › Weapon (Left (1)) › Projectile › Seeking**: distance ∞ · track New Targets yes · max Seek Angle 180 · turn Rate 620
- new **TempleTowerMutatorGroupTierTwo (Magic_15001) › PierceTowerMutator**: pierce 5 · lasts -1s
- new **TempleTowerMutatorGroupTierTwo (Magic_15001) › ProjectileSizeTowerMutator**: size Modifier 0.15 · asset Size Modifier 0.075 · lasts -1s
- new **TempleTowerMutatorGroupTierTwo (Magic_15001) › ProjectileSizeTowerMutator › CheckTempleUnderLevel**: temple Type TrueTemple
- new **TempleTowerMutatorGroupTierTwo (Magic_20001) › WindChanceTowerMutator**: wind Chance 0.1 · lasts -1s
- new **TempleTowerMutatorGroupTierTwo (Magic_20001) › WindChanceTowerMutator › CheckTempleUnderLevel**: temple Type TrueTemple
- new **TempleTowerMutatorGroupTierTwo (Magic_20001) › AddAttackTowerMutator**: lasts -1s
- new **TempleTowerMutatorGroupTierTwo (Magic_20001) › AddAttackTowerMutator › CheckTempleUnderLevel**: temple Type TrueTemple
- new **TempleTowerMutatorGroupTierTwo (Magic_20001) › AddAttackTowerMutator › Attack (TrueStormBlast)**: camo ✓ · range 65 · attack Through Walls yes
- new **TempleTowerMutatorGroupTierTwo (Magic_20001) › AddAttackTowerMutator › Attack (TrueStormBlast) › Weapon**: cooldown 5s
- new **TempleTowerMutatorGroupTierTwo (Magic_20001) › AddAttackTowerMutator › Attack (TrueStormBlast) › Weapon › Projectile**: pierce 100
- new **TempleTowerMutatorGroupTierTwo (Magic_20001) › AddAttackTowerMutator › Attack (TrueStormBlast) › Weapon › Projectile › FilterOutTag (Projectile)**: tag Bfb
- new **TempleTowerMutatorGroupTierTwo (Magic_20001) › AddAttackTowerMutator › Attack (TrueStormBlast) › Weapon › Projectile › FilterOutTag (Projectile) #2**: tag Ddt
- new **TempleTowerMutatorGroupTierTwo (Magic_20001) › AddAttackTowerMutator › Attack (TrueStormBlast) › Weapon › Projectile › FilterOutTag (Projectile) #3**: tag Zomg
- new **TempleTowerMutatorGroupTierTwo (Magic_20001) › AddAttackTowerMutator › Attack (TrueStormBlast) › Weapon › Projectile › FilterOutTag (Projectile) #4**: tag Bad
- new **TempleTowerMutatorGroupTierTwo (Magic_20001) › AddAttackTowerMutator › Attack (TrueStormBlast) › Weapon › Projectile › FilterOutTag (Projectile) #5**: tag Boss
- new **TempleTowerMutatorGroupTierTwo (Magic_20001) › AddAttackTowerMutator › Attack (TrueStormBlast) › Weapon › Projectile › Wind**: distance Min 33 · distance Max ∞ · chance 1 · speed Multiplier 1
- new **TempleTowerMutatorGroupTierTwo (Magic_20001) › AddAttackTowerMutator › Attack (TrueStormBlast) › Weapon › Projectile › Filter › FilterOutTag (Projectile)**: tag Bfb
- new **TempleTowerMutatorGroupTierTwo (Magic_20001) › AddAttackTowerMutator › Attack (TrueStormBlast) › Weapon › Projectile › Filter › FilterOutTag (Projectile) #2**: tag Ddt
- new **TempleTowerMutatorGroupTierTwo (Magic_20001) › AddAttackTowerMutator › Attack (TrueStormBlast) › Weapon › Projectile › Filter › FilterOutTag (Projectile) #3**: tag Zomg
- new **TempleTowerMutatorGroupTierTwo (Magic_20001) › AddAttackTowerMutator › Attack (TrueStormBlast) › Weapon › Projectile › Filter › FilterOutTag (Projectile) #4**: tag Bad
- new **TempleTowerMutatorGroupTierTwo (Magic_20001) › AddAttackTowerMutator › Attack (TrueStormBlast) › Weapon › Projectile › Filter › FilterOutTag (Projectile) #5**: tag Boss
- new **TempleTowerMutatorGroupTierTwo (Magic_20001) › AddAttackTowerMutator › Attack (TrueStormBlast) › Weapon › Projectile › RemoveMutatorsFromBloon (RemoveGlue)**: key Glue · keys Glue
- new **TempleTowerMutatorGroupTierTwo (Magic_20001) › AddAttackTowerMutator › Attack (TrueStormBlast) › Weapon › Projectile › RemoveMutatorsFromBloon (RemoveIce)**: key Ice · keys Ice
- new **TempleTowerMutatorGroupTierTwo (Magic_20001) › AddAttackTowerMutator › Attack (TrueStormBlast) › Weapon › Projectile › Lifetime**: lasts 0.05s
- new **TempleTowerMutatorGroupTierTwo (Magic_20001) › AddAttackTowerMutator › Attack (TrueStormBlast) › Weapon › Projectile › RemoveBloonModifiers**: cleanse Camo yes
- new **TempleTowerMutatorGroupTierTwo (Magic_25001) › PierceTowerMutator**: pierce 5 · lasts -1s
- new **TempleTowerMutatorGroupTierTwo (Magic_25001) › ProjectileSizeTowerMutator**: size Modifier 0.3 · asset Size Modifier 0.15 · lasts -1s
- new **TempleTowerMutatorGroupTierTwo (Magic_25001) › ProjectileSizeTowerMutator › CheckTempleUnderLevel**: temple Type TrueTemple
- new **TempleTowerMutatorGroupTierTwo (Magic_30001) › AddAttackTowerMutator**: lasts -1s
- new **TempleTowerMutatorGroupTierTwo (Magic_30001) › AddAttackTowerMutator › CheckTempleUnderLevel**: temple Type TrueTemple
- new **TempleTowerMutatorGroupTierTwo (Magic_30001) › AddAttackTowerMutator › Attack (TrueArcaneBlastV2)**: camo ✗ · range 65 · attack Through Walls yes
- new **TempleTowerMutatorGroupTierTwo (Magic_30001) › AddAttackTowerMutator › Attack (TrueArcaneBlastV2) › Weapon (Right)**: cooldown 2s
- new **TempleTowerMutatorGroupTierTwo (Magic_30001) › AddAttackTowerMutator › Attack (TrueArcaneBlastV2) › Weapon (Right) › SingleEmmisionTowardsTarget**: offset 60
- new **TempleTowerMutatorGroupTierTwo (Magic_30001) › AddAttackTowerMutator › Attack (TrueArcaneBlastV2) › Weapon (Right) › Projectile**: pierce 15
- new **TempleTowerMutatorGroupTierTwo (Magic_30001) › AddAttackTowerMutator › Attack (TrueArcaneBlastV2) › Weapon (Right) › Projectile › Damage**: damage 60
- new **TempleTowerMutatorGroupTierTwo (Magic_30001) › AddAttackTowerMutator › Attack (TrueArcaneBlastV2) › Weapon (Right) › Projectile › Travel**: speed 200 · lasts 1.6s
- new **TempleTowerMutatorGroupTierTwo (Magic_30001) › AddAttackTowerMutator › Attack (TrueArcaneBlastV2) › Weapon (Right) › Projectile › Seeking**: distance ∞ · track New Targets yes · max Seek Angle 180 · turn Rate 620
- new **TempleTowerMutatorGroupTierTwo (Magic_30001) › AddAttackTowerMutator › Attack (TrueArcaneBlastV2) › Weapon (Left)**: cooldown 2s
- new **TempleTowerMutatorGroupTierTwo (Magic_30001) › AddAttackTowerMutator › Attack (TrueArcaneBlastV2) › Weapon (Left) › SingleEmmisionTowardsTarget**: offset -60
- new **TempleTowerMutatorGroupTierTwo (Magic_30001) › AddAttackTowerMutator › Attack (TrueArcaneBlastV2) › Weapon (Left) › Projectile**: pierce 15
- new **TempleTowerMutatorGroupTierTwo (Magic_30001) › AddAttackTowerMutator › Attack (TrueArcaneBlastV2) › Weapon (Left) › Projectile › Damage**: damage 60
- new **TempleTowerMutatorGroupTierTwo (Magic_30001) › AddAttackTowerMutator › Attack (TrueArcaneBlastV2) › Weapon (Left) › Projectile › Travel**: speed 200 · lasts 1.6s
- new **TempleTowerMutatorGroupTierTwo (Magic_30001) › AddAttackTowerMutator › Attack (TrueArcaneBlastV2) › Weapon (Left) › Projectile › Seeking**: distance ∞ · track New Targets yes · max Seek Angle 180 · turn Rate 620
- new **TempleTowerMutatorGroupTierTwo (Magic_30001) › AddAttackTowerMutator › Attack (TrueArcaneBlastV2) › Weapon (Right (1))**: cooldown 2s
- new **TempleTowerMutatorGroupTierTwo (Magic_30001) › AddAttackTowerMutator › Attack (TrueArcaneBlastV2) › Weapon (Right (1)) › SingleEmmisionTowardsTarget**: offset 100
- new **TempleTowerMutatorGroupTierTwo (Magic_30001) › AddAttackTowerMutator › Attack (TrueArcaneBlastV2) › Weapon (Right (1)) › Projectile**: pierce 15
- new **TempleTowerMutatorGroupTierTwo (Magic_30001) › AddAttackTowerMutator › Attack (TrueArcaneBlastV2) › Weapon (Right (1)) › Projectile › Damage**: damage 60
- new **TempleTowerMutatorGroupTierTwo (Magic_30001) › AddAttackTowerMutator › Attack (TrueArcaneBlastV2) › Weapon (Right (1)) › Projectile › Travel**: speed 200 · lasts 1.6s
- new **TempleTowerMutatorGroupTierTwo (Magic_30001) › AddAttackTowerMutator › Attack (TrueArcaneBlastV2) › Weapon (Right (1)) › Projectile › Seeking**: distance ∞ · track New Targets yes · max Seek Angle 180 · turn Rate 620
- new **TempleTowerMutatorGroupTierTwo (Magic_30001) › AddAttackTowerMutator › Attack (TrueArcaneBlastV2) › Weapon (Left (1))**: cooldown 2s
- new **TempleTowerMutatorGroupTierTwo (Magic_30001) › AddAttackTowerMutator › Attack (TrueArcaneBlastV2) › Weapon (Left (1)) › SingleEmmisionTowardsTarget**: offset -100
- new **TempleTowerMutatorGroupTierTwo (Magic_30001) › AddAttackTowerMutator › Attack (TrueArcaneBlastV2) › Weapon (Left (1)) › Projectile**: pierce 15
- new **TempleTowerMutatorGroupTierTwo (Magic_30001) › AddAttackTowerMutator › Attack (TrueArcaneBlastV2) › Weapon (Left (1)) › Projectile › Damage**: damage 60
- new **TempleTowerMutatorGroupTierTwo (Magic_30001) › AddAttackTowerMutator › Attack (TrueArcaneBlastV2) › Weapon (Left (1)) › Projectile › Travel**: speed 200 · lasts 1.6s
- new **TempleTowerMutatorGroupTierTwo (Magic_30001) › AddAttackTowerMutator › Attack (TrueArcaneBlastV2) › Weapon (Left (1)) › Projectile › Seeking**: distance ∞ · track New Targets yes · max Seek Angle 180 · turn Rate 620
- new **TempleTowerMutatorGroupTierTwo (Magic_35001) › WindChanceTowerMutator**: wind Chance 0.2 · lasts -1s
- new **TempleTowerMutatorGroupTierTwo (Magic_35001) › AddAttackTowerMutator**: lasts -1s
- new **TempleTowerMutatorGroupTierTwo (Magic_35001) › AddAttackTowerMutator › Attack (TrueStormBlastV2)**: camo ✓ · range 65 · attack Through Walls yes
- new **TempleTowerMutatorGroupTierTwo (Magic_35001) › AddAttackTowerMutator › Attack (TrueStormBlastV2) › Weapon**: cooldown 5s
- new **TempleTowerMutatorGroupTierTwo (Magic_35001) › AddAttackTowerMutator › Attack (TrueStormBlastV2) › Weapon › Projectile**: pierce 100
- new **TempleTowerMutatorGroupTierTwo (Magic_35001) › AddAttackTowerMutator › Attack (TrueStormBlastV2) › Weapon › Projectile › FilterOutTag (Projectile)**: tag Zomg
- new **TempleTowerMutatorGroupTierTwo (Magic_35001) › AddAttackTowerMutator › Attack (TrueStormBlastV2) › Weapon › Projectile › FilterOutTag (Projectile) #2**: tag Bad
- new **TempleTowerMutatorGroupTierTwo (Magic_35001) › AddAttackTowerMutator › Attack (TrueStormBlastV2) › Weapon › Projectile › FilterOutTag (Projectile) #3**: tag Boss
- new **TempleTowerMutatorGroupTierTwo (Magic_35001) › AddAttackTowerMutator › Attack (TrueStormBlastV2) › Weapon › Projectile › FilterOutTag (Projectile) #4**: tag Mad
- new **TempleTowerMutatorGroupTierTwo (Magic_35001) › AddAttackTowerMutator › Attack (TrueStormBlastV2) › Weapon › Projectile › Wind**: distance Min 33 · distance Max ∞ · chance 1 · affect Moab yes · speed Multiplier 1
- new **TempleTowerMutatorGroupTierTwo (Magic_35001) › AddAttackTowerMutator › Attack (TrueStormBlastV2) › Weapon › Projectile › Filter › FilterOutTag (Projectile)**: tag Zomg
- new **TempleTowerMutatorGroupTierTwo (Magic_35001) › AddAttackTowerMutator › Attack (TrueStormBlastV2) › Weapon › Projectile › Filter › FilterOutTag (Projectile) #2**: tag Bad
- new **TempleTowerMutatorGroupTierTwo (Magic_35001) › AddAttackTowerMutator › Attack (TrueStormBlastV2) › Weapon › Projectile › Filter › FilterOutTag (Projectile) #3**: tag Boss
- new **TempleTowerMutatorGroupTierTwo (Magic_35001) › AddAttackTowerMutator › Attack (TrueStormBlastV2) › Weapon › Projectile › Filter › FilterOutTag (Projectile) #4**: tag Mad
- new **TempleTowerMutatorGroupTierTwo (Magic_35001) › AddAttackTowerMutator › Attack (TrueStormBlastV2) › Weapon › Projectile › RemoveMutatorsFromBloon (RemoveGlue)**: key Glue · keys Glue
- new **TempleTowerMutatorGroupTierTwo (Magic_35001) › AddAttackTowerMutator › Attack (TrueStormBlastV2) › Weapon › Projectile › RemoveMutatorsFromBloon (RemoveIce)**: key Ice · keys Ice
- new **TempleTowerMutatorGroupTierTwo (Magic_35001) › AddAttackTowerMutator › Attack (TrueStormBlastV2) › Weapon › Projectile › Lifetime**: lasts 0.05s
- new **TempleTowerMutatorGroupTierTwo (Magic_35001) › AddAttackTowerMutator › Attack (TrueStormBlastV2) › Weapon › Projectile › CollideExtraPierceReduction (Bfb)**: bloon Tag Bfb · extra Amount 4
- new **TempleTowerMutatorGroupTierTwo (Magic_35001) › AddAttackTowerMutator › Attack (TrueStormBlastV2) › Weapon › Projectile › CollideExtraPierceReduction (Ddt)**: bloon Tag Ddt · extra Amount 4
- new **TempleTowerMutatorGroupTierTwo (Magic_35001) › AddAttackTowerMutator › Attack (TrueStormBlastV2) › Weapon › Projectile › RemoveBloonModifiers**: cleanse Camo yes
- new **TempleTowerMutatorGroupTierTwo (Magic_40001) › AddAttackTowerMutator**: lasts -1s
- new **TempleTowerMutatorGroupTierTwo (Magic_40001) › AddAttackTowerMutator › Attack (TrueArcaneBlastV3)**: camo ✗ · range 65 · attack Through Walls yes
- new **TempleTowerMutatorGroupTierTwo (Magic_40001) › AddAttackTowerMutator › Attack (TrueArcaneBlastV3) › Weapon (Right)**: cooldown 2s
- new **TempleTowerMutatorGroupTierTwo (Magic_40001) › AddAttackTowerMutator › Attack (TrueArcaneBlastV3) › Weapon (Right) › SingleEmmisionTowardsTarget**: offset 60
- new **TempleTowerMutatorGroupTierTwo (Magic_40001) › AddAttackTowerMutator › Attack (TrueArcaneBlastV3) › Weapon (Right) › Projectile**: pierce 15
- new **TempleTowerMutatorGroupTierTwo (Magic_40001) › AddAttackTowerMutator › Attack (TrueArcaneBlastV3) › Weapon (Right) › Projectile › Damage**: damage 80
- new **TempleTowerMutatorGroupTierTwo (Magic_40001) › AddAttackTowerMutator › Attack (TrueArcaneBlastV3) › Weapon (Right) › Projectile › Travel**: speed 200 · lasts 1.6s
- new **TempleTowerMutatorGroupTierTwo (Magic_40001) › AddAttackTowerMutator › Attack (TrueArcaneBlastV3) › Weapon (Right) › Projectile › Seeking**: distance ∞ · track New Targets yes · max Seek Angle 180 · turn Rate 620
- new **TempleTowerMutatorGroupTierTwo (Magic_40001) › AddAttackTowerMutator › Attack (TrueArcaneBlastV3) › Weapon (Left)**: cooldown 2s
- new **TempleTowerMutatorGroupTierTwo (Magic_40001) › AddAttackTowerMutator › Attack (TrueArcaneBlastV3) › Weapon (Left) › SingleEmmisionTowardsTarget**: offset -60
- new **TempleTowerMutatorGroupTierTwo (Magic_40001) › AddAttackTowerMutator › Attack (TrueArcaneBlastV3) › Weapon (Left) › Projectile**: pierce 15
- new **TempleTowerMutatorGroupTierTwo (Magic_40001) › AddAttackTowerMutator › Attack (TrueArcaneBlastV3) › Weapon (Left) › Projectile › Damage**: damage 80
- new **TempleTowerMutatorGroupTierTwo (Magic_40001) › AddAttackTowerMutator › Attack (TrueArcaneBlastV3) › Weapon (Left) › Projectile › Travel**: speed 200 · lasts 1.6s
- new **TempleTowerMutatorGroupTierTwo (Magic_40001) › AddAttackTowerMutator › Attack (TrueArcaneBlastV3) › Weapon (Left) › Projectile › Seeking**: distance ∞ · track New Targets yes · max Seek Angle 180 · turn Rate 620
- new **TempleTowerMutatorGroupTierTwo (Magic_40001) › AddAttackTowerMutator › Attack (TrueArcaneBlastV3) › Weapon (Right (1))**: cooldown 2s
- new **TempleTowerMutatorGroupTierTwo (Magic_40001) › AddAttackTowerMutator › Attack (TrueArcaneBlastV3) › Weapon (Right (1)) › SingleEmmisionTowardsTarget**: offset 100
- new **TempleTowerMutatorGroupTierTwo (Magic_40001) › AddAttackTowerMutator › Attack (TrueArcaneBlastV3) › Weapon (Right (1)) › Projectile**: pierce 15
- new **TempleTowerMutatorGroupTierTwo (Magic_40001) › AddAttackTowerMutator › Attack (TrueArcaneBlastV3) › Weapon (Right (1)) › Projectile › Damage**: damage 80
- new **TempleTowerMutatorGroupTierTwo (Magic_40001) › AddAttackTowerMutator › Attack (TrueArcaneBlastV3) › Weapon (Right (1)) › Projectile › Travel**: speed 200 · lasts 1.6s
- new **TempleTowerMutatorGroupTierTwo (Magic_40001) › AddAttackTowerMutator › Attack (TrueArcaneBlastV3) › Weapon (Right (1)) › Projectile › Seeking**: distance ∞ · track New Targets yes · max Seek Angle 180 · turn Rate 620
- new **TempleTowerMutatorGroupTierTwo (Magic_40001) › AddAttackTowerMutator › Attack (TrueArcaneBlastV3) › Weapon (Left (1))**: cooldown 2s
- new **TempleTowerMutatorGroupTierTwo (Magic_40001) › AddAttackTowerMutator › Attack (TrueArcaneBlastV3) › Weapon (Left (1)) › SingleEmmisionTowardsTarget**: offset -100
- new **TempleTowerMutatorGroupTierTwo (Magic_40001) › AddAttackTowerMutator › Attack (TrueArcaneBlastV3) › Weapon (Left (1)) › Projectile**: pierce 15
- new **TempleTowerMutatorGroupTierTwo (Magic_40001) › AddAttackTowerMutator › Attack (TrueArcaneBlastV3) › Weapon (Left (1)) › Projectile › Damage**: damage 80
- new **TempleTowerMutatorGroupTierTwo (Magic_40001) › AddAttackTowerMutator › Attack (TrueArcaneBlastV3) › Weapon (Left (1)) › Projectile › Travel**: speed 200 · lasts 1.6s
- new **TempleTowerMutatorGroupTierTwo (Magic_40001) › AddAttackTowerMutator › Attack (TrueArcaneBlastV3) › Weapon (Left (1)) › Projectile › Seeking**: distance ∞ · track New Targets yes · max Seek Angle 180 · turn Rate 620
- new **TempleTowerMutatorGroupTierTwo (Magic_40001) › AddAttackTowerMutator › Attack (TrueArcaneBlastV3) › Weapon (Right (2))**: cooldown 2s
- new **TempleTowerMutatorGroupTierTwo (Magic_40001) › AddAttackTowerMutator › Attack (TrueArcaneBlastV3) › Weapon (Right (2)) › SingleEmmisionTowardsTarget**: offset 140
- new **TempleTowerMutatorGroupTierTwo (Magic_40001) › AddAttackTowerMutator › Attack (TrueArcaneBlastV3) › Weapon (Right (2)) › Projectile**: pierce 15
- new **TempleTowerMutatorGroupTierTwo (Magic_40001) › AddAttackTowerMutator › Attack (TrueArcaneBlastV3) › Weapon (Right (2)) › Projectile › Damage**: damage 80
- new **TempleTowerMutatorGroupTierTwo (Magic_40001) › AddAttackTowerMutator › Attack (TrueArcaneBlastV3) › Weapon (Right (2)) › Projectile › Travel**: speed 200 · lasts 1.6s
- new **TempleTowerMutatorGroupTierTwo (Magic_40001) › AddAttackTowerMutator › Attack (TrueArcaneBlastV3) › Weapon (Right (2)) › Projectile › Seeking**: distance ∞ · track New Targets yes · max Seek Angle 180 · turn Rate 620
- new **TempleTowerMutatorGroupTierTwo (Magic_40001) › AddAttackTowerMutator › Attack (TrueArcaneBlastV3) › Weapon (Left (2))**: cooldown 2s
- new **TempleTowerMutatorGroupTierTwo (Magic_40001) › AddAttackTowerMutator › Attack (TrueArcaneBlastV3) › Weapon (Left (2)) › SingleEmmisionTowardsTarget**: offset -140
- new **TempleTowerMutatorGroupTierTwo (Magic_40001) › AddAttackTowerMutator › Attack (TrueArcaneBlastV3) › Weapon (Left (2)) › Projectile**: pierce 15
- new **TempleTowerMutatorGroupTierTwo (Magic_40001) › AddAttackTowerMutator › Attack (TrueArcaneBlastV3) › Weapon (Left (2)) › Projectile › Damage**: damage 80
- new **TempleTowerMutatorGroupTierTwo (Magic_40001) › AddAttackTowerMutator › Attack (TrueArcaneBlastV3) › Weapon (Left (2)) › Projectile › Travel**: speed 200 · lasts 1.6s
- new **TempleTowerMutatorGroupTierTwo (Magic_40001) › AddAttackTowerMutator › Attack (TrueArcaneBlastV3) › Weapon (Left (2)) › Projectile › Seeking**: distance ∞ · track New Targets yes · max Seek Angle 180 · turn Rate 620
- new **TempleTowerMutatorGroupTierTwo (Magic_45001) › PierceTowerMutator**: pierce 10 · lasts -1s
- new **TempleTowerMutatorGroupTierTwo (Magic_45001) › ProjectileSizeTowerMutator**: size Modifier 0.45 · asset Size Modifier 0.225 · lasts -1s
- new **TempleTowerMutatorGroupTierTwo (Magic_45001) › ProjectileSizeTowerMutator › CheckTempleUnderLevel**: temple Type TrueTemple
- new **TempleTowerMutatorGroupTierTwo (Magic_50001) › AddAttackTowerMutator**: lasts -1s
- new **TempleTowerMutatorGroupTierTwo (Magic_50001) › AddAttackTowerMutator › Attack (TrueAvatarSpawner)**: camo ✓ · range 65 · attack Through Walls yes
- new **TempleTowerMutatorGroupTierTwo (Magic_50001) › AddAttackTowerMutator › Attack (TrueAvatarSpawner) › Weapon**: cooldown 30s
- new **TempleTowerMutatorGroupTierTwo (Magic_50001) › AddAttackTowerMutator › Attack (TrueAvatarSpawner) › Weapon › Projectile**: pierce 1
- new **TempleTowerMutatorGroupTierTwo (Magic_50001) › AddAttackTowerMutator › Attack (TrueAvatarSpawner) › Weapon › Projectile › CreateTower**: position At Target yes · use Parent Target Priority yes
- new **TempleTowerMutatorGroupTierTwo (Magic_50001) › AddAttackTowerMutator › Attack (TrueAvatarSpawner) › Weapon › Projectile › CreateTower › Tower (TrueSunAvatarMini)**: tower TrueSunAvatarMini
- new **TempleTowerMutatorGroupTierTwo (Magic_50001) › AddAttackTowerMutator › Attack (TrueAvatarSpawner) › Weapon › Projectile › Lifetime**: lasts 0.05s
- new **TempleTowerMutatorGroupTierTwo (Magic_50001) › AddAttackTowerMutator › Attack (TrueAvatarSpawner) › Weapon › WeaponRateMin**: min 30
- new **TempleTowerMutatorGroupTierTwo (Magic_50001) › AddAttackTowerMutator › Attack (TrueAvatarSpawner) › RandomPosition**: min Distance 12 · max Distance 65 · target Radius 6 · point Distance 2 · dont Use Tower Position yes · area Type Land · use Inverted yes
- new **TempleTowerMutatorGroupTierTwo (Support_10001) › RangeTowerMutator**: range Increase 5 · lasts -1s
- new **TempleTowerMutatorGroupTierTwo (Support_10001) › AddBehaviorToTowerMutator**: lasts -1s
- new **TempleTowerMutatorGroupTierTwo (Support_10001) › AddBehaviorToTowerMutator › CheckTempleUnderLevel**: temple Type TrueTemple
- new **TempleTowerMutatorGroupTierTwo (Support_10001) › AddBehaviorToTowerMutator › PerRoundCashBonusTower**: cash Per Round 500 · lasts 1s · distribute Cash yes
- new **TempleTowerMutatorGroupTierTwo (Support_15001) › AddBehaviorToTowerMutator (15001)**: lasts -1s
- new **TempleTowerMutatorGroupTierTwo (Support_15001) › AddBehaviorToTowerMutator (15001) › BonusCashZone**: multiplier 1.5 · stack Name TrueTempleBonusCash · group Name Temple · stack Limit 1
- new **TempleTowerMutatorGroupTierTwo (Support_15001) › AddBehaviorToTowerMutator (15001_EndOfRoundCash)**: lasts -1s
- new **TempleTowerMutatorGroupTierTwo (Support_15001) › AddBehaviorToTowerMutator (15001_EndOfRoundCash) › CheckTempleUnderLevel**: temple Type TrueTemple
- new **TempleTowerMutatorGroupTierTwo (Support_15001) › AddBehaviorToTowerMutator (15001_EndOfRoundCash) › PerRoundCashBonusTower**: cash Per Round 2000 · lasts 1s · distribute Cash yes
- new **TempleTowerMutatorGroupTierTwo (Support_20001) › AddBehaviorToTowerMutator**: lasts -1s
- new **TempleTowerMutatorGroupTierTwo (Support_20001) › AddBehaviorToTowerMutator › Attack speed buff**: multiplier 0.9
- new **TempleTowerMutatorGroupTierTwo (Support_25001) › AddBehaviorToTowerMutator**: lasts -1s
- new **TempleTowerMutatorGroupTierTwo (Support_25001) › AddBehaviorToTowerMutator › CheckTempleUnderLevel**: temple Type TrueTemple
- new **TempleTowerMutatorGroupTierTwo (Support_25001) › AddBehaviorToTowerMutator › Discount**: max Stack Size 1 · discount Multiplier 0.1 · stack Limit 1 · stack Name TrueTempleDiscountZoneMinor
- new **TempleTowerMutatorGroupTierTwo (Support_30001) › AddBehaviorToTowerMutator (30001_PierceZone)**: lasts -1s
- new **TempleTowerMutatorGroupTierTwo (Support_30001) › AddBehaviorToTowerMutator (30001_PierceZone) › Pierce buff**: pierce 3
- new **TempleTowerMutatorGroupTierTwo (Support_30001) › AddBehaviorToTowerMutator (30001)**: lasts -1s
- new **TempleTowerMutatorGroupTierTwo (Support_30001) › AddBehaviorToTowerMutator (30001) › Range buff**: multiplier 0.2
- new **TempleTowerMutatorGroupTierTwo (Support_35001) › AddBehaviorToTowerMutator**: lasts -1s
- new **TempleTowerMutatorGroupTierTwo (Support_35001) › AddBehaviorToTowerMutator › Damage buff**: increase 1
- new **TempleTowerMutatorGroupTierTwo (Support_40001) › AddBehaviorToTowerMutator (40001)**: lasts -1s
- new **TempleTowerMutatorGroupTierTwo (Support_40001) › AddBehaviorToTowerMutator (40001) › Attack speed buff**: multiplier 0.9
- new **TempleTowerMutatorGroupTierTwo (Support_40001) › AddBehaviorToTowerMutator (40001_EndOfRoundCash)**: lasts -1s
- new **TempleTowerMutatorGroupTierTwo (Support_40001) › AddBehaviorToTowerMutator (40001_EndOfRoundCash) › PerRoundCashBonusTower**: cash Per Round 5000 · lasts 1s · distribute Cash yes
- new **TempleTowerMutatorGroupTierTwo (Support_45001) › AddBehaviorToTowerMutator**: lasts -1s
- new **TempleTowerMutatorGroupTierTwo (Support_45001) › AddBehaviorToTowerMutator › Discount**: max Stack Size 1 · discount Multiplier 0.2 · stack Limit 1 · stack Name TrueTempleDiscountZoneMajor
- new **TempleTowerMutatorGroupTierTwo (Support_50001) › AddBehaviorToTowerMutator**: lasts -1s
- new **TempleTowerMutatorGroupTierTwo (Support_50001) › AddBehaviorToTowerMutator › Damage buff**: increase 1
- removed **TempleTowerMutatorGroupTierOne (Primary_10001) › AddAttackTowerMutator**
- removed **TempleTowerMutatorGroupTierOne (Primary_10001) › AddAttackTowerMutator › CheckTempleUnderLevel**
- removed **TempleTowerMutatorGroupTierOne (Primary_10001) › AddAttackTowerMutator › Attack (GoldenGlaives)**
- removed **TempleTowerMutatorGroupTierOne (Primary_10001) › AddAttackTowerMutator › Attack (GoldenGlaives) › Weapon**
- removed **TempleTowerMutatorGroupTierOne (Primary_10001) › AddAttackTowerMutator › Attack (GoldenGlaives) › Weapon › Projectile**
- removed **TempleTowerMutatorGroupTierOne (Primary_10001) › AddAttackTowerMutator › Attack (GoldenGlaives) › Weapon › Projectile › Bounces to new target**
- removed **TempleTowerMutatorGroupTierOne (Primary_10001) › AddAttackTowerMutator › Attack (GoldenGlaives) › Weapon › Projectile › Damage**
- removed **TempleTowerMutatorGroupTierOne (Primary_10001) › AddAttackTowerMutator › Attack (GoldenGlaives) › Weapon › Projectile › FollowPath**
- removed **TempleTowerMutatorGroupTierOne (Primary_10001) › AddAttackTowerMutator › Attack (GoldenGlaives) › Weapon › Projectile › Travel**
- removed **TempleTowerMutatorGroupTierOne (Primary_15001) › ReloadTimeTowerMutator**
- removed **TempleTowerMutatorGroupTierOne (Primary_15001) › ReloadTimeTowerMutator › CheckTempleUnderLevel**
- removed **TempleTowerMutatorGroupTierOne (Primary_20001) › AddAttackTowerMutator**
- removed **TempleTowerMutatorGroupTierOne (Primary_20001) › AddAttackTowerMutator › CheckTempleUnderLevel**
- removed **TempleTowerMutatorGroupTierOne (Primary_20001) › AddAttackTowerMutator › Attack (GoldenGlaivesV2)**
- removed **TempleTowerMutatorGroupTierOne (Primary_20001) › AddAttackTowerMutator › Attack (GoldenGlaivesV2) › Weapon**
- removed **TempleTowerMutatorGroupTierOne (Primary_20001) › AddAttackTowerMutator › Attack (GoldenGlaivesV2) › Weapon › Projectile**
- removed **TempleTowerMutatorGroupTierOne (Primary_20001) › AddAttackTowerMutator › Attack (GoldenGlaivesV2) › Weapon › Projectile › Bounces to new target**
- removed **TempleTowerMutatorGroupTierOne (Primary_20001) › AddAttackTowerMutator › Attack (GoldenGlaivesV2) › Weapon › Projectile › Damage**
- removed **TempleTowerMutatorGroupTierOne (Primary_20001) › AddAttackTowerMutator › Attack (GoldenGlaivesV2) › Weapon › Projectile › FollowPath**
- removed **TempleTowerMutatorGroupTierOne (Primary_20001) › AddAttackTowerMutator › Attack (GoldenGlaivesV2) › Weapon › Projectile › Travel**
- removed **TempleTowerMutatorGroupTierOne (Primary_25001) › ReloadTimeTowerMutator**
- removed **TempleTowerMutatorGroupTierOne (Primary_25001) › ReloadTimeTowerMutator › CheckTempleUnderLevel**
- removed **TempleTowerMutatorGroupTierOne (Primary_30001) › AddAttackTowerMutator**
- removed **TempleTowerMutatorGroupTierOne (Primary_30001) › AddAttackTowerMutator › CheckTempleUnderLevel**
- removed **TempleTowerMutatorGroupTierOne (Primary_30001) › AddAttackTowerMutator › Attack (BladeShooter)**
- removed **TempleTowerMutatorGroupTierOne (Primary_30001) › AddAttackTowerMutator › Attack (BladeShooter) › Weapon**
- removed **TempleTowerMutatorGroupTierOne (Primary_30001) › AddAttackTowerMutator › Attack (BladeShooter) › Weapon › Emission**
- removed **TempleTowerMutatorGroupTierOne (Primary_30001) › AddAttackTowerMutator › Attack (BladeShooter) › Weapon › Projectile**
- removed **TempleTowerMutatorGroupTierOne (Primary_30001) › AddAttackTowerMutator › Attack (BladeShooter) › Weapon › Projectile › Damage**
- removed **TempleTowerMutatorGroupTierOne (Primary_30001) › AddAttackTowerMutator › Attack (BladeShooter) › Weapon › Projectile › Travel**
- removed **TempleTowerMutatorGroupTierOne (Primary_35001) › ReloadTimeTowerMutator**
- removed **TempleTowerMutatorGroupTierOne (Primary_35001) › ReloadTimeTowerMutator › CheckTempleUnderLevel**
- removed **TempleTowerMutatorGroupTierOne (Primary_40001) › AddAttackTowerMutator**
- removed **TempleTowerMutatorGroupTierOne (Primary_40001) › AddAttackTowerMutator › Attack (GoldenGlaivesV3)**
- removed **TempleTowerMutatorGroupTierOne (Primary_40001) › AddAttackTowerMutator › Attack (GoldenGlaivesV3) › Weapon**
- removed **TempleTowerMutatorGroupTierOne (Primary_40001) › AddAttackTowerMutator › Attack (GoldenGlaivesV3) › Weapon › Projectile**
- removed **TempleTowerMutatorGroupTierOne (Primary_40001) › AddAttackTowerMutator › Attack (GoldenGlaivesV3) › Weapon › Projectile › Bounces to new target**
- removed **TempleTowerMutatorGroupTierOne (Primary_40001) › AddAttackTowerMutator › Attack (GoldenGlaivesV3) › Weapon › Projectile › Damage**
- removed **TempleTowerMutatorGroupTierOne (Primary_40001) › AddAttackTowerMutator › Attack (GoldenGlaivesV3) › Weapon › Projectile › FollowPath**
- removed **TempleTowerMutatorGroupTierOne (Primary_40001) › AddAttackTowerMutator › Attack (GoldenGlaivesV3) › Weapon › Projectile › Travel**
- removed **TempleTowerMutatorGroupTierOne (Primary_45001) › ReloadTimeTowerMutator**
- removed **TempleTowerMutatorGroupTierOne (Primary_50001) › AddAttackTowerMutator**
- removed **TempleTowerMutatorGroupTierOne (Primary_50001) › AddAttackTowerMutator › Attack (BladeShooterV2)**
- removed **TempleTowerMutatorGroupTierOne (Primary_50001) › AddAttackTowerMutator › Attack (BladeShooterV2) › Weapon**
- removed **TempleTowerMutatorGroupTierOne (Primary_50001) › AddAttackTowerMutator › Attack (BladeShooterV2) › Weapon › Emission**
- removed **TempleTowerMutatorGroupTierOne (Primary_50001) › AddAttackTowerMutator › Attack (BladeShooterV2) › Weapon › Projectile**
- removed **TempleTowerMutatorGroupTierOne (Primary_50001) › AddAttackTowerMutator › Attack (BladeShooterV2) › Weapon › Projectile › Damage**
- removed **TempleTowerMutatorGroupTierOne (Primary_50001) › AddAttackTowerMutator › Attack (BladeShooterV2) › Weapon › Projectile › Travel**
- removed **TempleTowerMutatorGroupTierOne (Military_10001) › AddAttackTowerMutator**
- removed **TempleTowerMutatorGroupTierOne (Military_10001) › AddAttackTowerMutator › CheckTempleUnderLevel**
- removed **TempleTowerMutatorGroupTierOne (Military_10001) › AddAttackTowerMutator › Attack (BallisticMissile)**
- removed **TempleTowerMutatorGroupTierOne (Military_10001) › AddAttackTowerMutator › Attack (BallisticMissile) › Weapon**
- removed **TempleTowerMutatorGroupTierOne (Military_10001) › AddAttackTowerMutator › Attack (BallisticMissile) › Weapon › Projectile**
- removed **TempleTowerMutatorGroupTierOne (Military_10001) › AddAttackTowerMutator › Attack (BallisticMissile) › Weapon › Projectile › Travel**
- removed **TempleTowerMutatorGroupTierOne (Military_10001) › AddAttackTowerMutator › Attack (BallisticMissile) › Weapon › Projectile › Seeking**
- removed **TempleTowerMutatorGroupTierOne (Military_10001) › AddAttackTowerMutator › Attack (BallisticMissile) › Weapon › Projectile › On hit › Projectile (Explosion)**
- removed **TempleTowerMutatorGroupTierOne (Military_10001) › AddAttackTowerMutator › Attack (BallisticMissile) › Weapon › Projectile › On hit › Projectile (Explosion) › Lifetime**
- removed **TempleTowerMutatorGroupTierOne (Military_10001) › AddAttackTowerMutator › Attack (BallisticMissile) › Weapon › Projectile › On hit › Projectile (Explosion) › Damage**
- removed **TempleTowerMutatorGroupTierOne (Military_10001) › AddAttackTowerMutator › Attack (BallisticMissile) › Weapon › Projectile › On hit › Projectile (Explosion) › Bonus damage (Moabs)**
- removed **TempleTowerMutatorGroupTierOne (Military_10001) › AddAttackTowerMutator › Attack (BallisticMissile) › Filter › FilterWithTag**
- removed **TempleTowerMutatorGroupTierOne (Military_10001) › AddAttackTowerMutator › Attack (BallisticMissile) › AttackMinimumRange**
- removed **TempleTowerMutatorGroupTierOne (Military_15001) › DamageTowerMutator**
- removed **TempleTowerMutatorGroupTierOne (Military_15001) › ProjectileSpeedTowerMutator**
- removed **TempleTowerMutatorGroupTierOne (Military_15001) › ProjectileSpeedTowerMutator › CheckTempleUnderLevel**
- removed **TempleTowerMutatorGroupTierOne (Military_20001) › AddAttackTowerMutator**
- removed **TempleTowerMutatorGroupTierOne (Military_20001) › AddAttackTowerMutator › CheckTempleUnderLevel**
- removed **TempleTowerMutatorGroupTierOne (Military_20001) › AddAttackTowerMutator › Attack (BallisticMissileV2)**
- removed **TempleTowerMutatorGroupTierOne (Military_20001) › AddAttackTowerMutator › Attack (BallisticMissileV2) › Weapon**
- removed **TempleTowerMutatorGroupTierOne (Military_20001) › AddAttackTowerMutator › Attack (BallisticMissileV2) › Weapon › Projectile**
- removed **TempleTowerMutatorGroupTierOne (Military_20001) › AddAttackTowerMutator › Attack (BallisticMissileV2) › Weapon › Projectile › Travel**
- removed **TempleTowerMutatorGroupTierOne (Military_20001) › AddAttackTowerMutator › Attack (BallisticMissileV2) › Weapon › Projectile › Seeking**
- removed **TempleTowerMutatorGroupTierOne (Military_20001) › AddAttackTowerMutator › Attack (BallisticMissileV2) › Weapon › Projectile › On hit › Projectile (Explosion)**
- removed **TempleTowerMutatorGroupTierOne (Military_20001) › AddAttackTowerMutator › Attack (BallisticMissileV2) › Weapon › Projectile › On hit › Projectile (Explosion) › Lifetime**
- removed **TempleTowerMutatorGroupTierOne (Military_20001) › AddAttackTowerMutator › Attack (BallisticMissileV2) › Weapon › Projectile › On hit › Projectile (Explosion) › Damage**
- removed **TempleTowerMutatorGroupTierOne (Military_20001) › AddAttackTowerMutator › Attack (BallisticMissileV2) › Weapon › Projectile › On hit › Projectile (Explosion) › Bonus damage (Moabs)**
- removed **TempleTowerMutatorGroupTierOne (Military_20001) › AddAttackTowerMutator › Attack (BallisticMissileV2) › Filter › FilterWithTag**
- removed **TempleTowerMutatorGroupTierOne (Military_20001) › AddAttackTowerMutator › Attack (BallisticMissileV2) › AttackMinimumRange**
- removed **TempleTowerMutatorGroupTierOne (Military_25001) › DamageTowerMutator**
- removed **TempleTowerMutatorGroupTierOne (Military_25001) › ProjectileSpeedTowerMutator**
- removed **TempleTowerMutatorGroupTierOne (Military_25001) › ProjectileSpeedTowerMutator › CheckTempleUnderLevel**
- removed **TempleTowerMutatorGroupTierOne (Military_30001) › AddAttackTowerMutator**
- removed **TempleTowerMutatorGroupTierOne (Military_30001) › AddAttackTowerMutator › CheckTempleUnderLevel**
- removed **TempleTowerMutatorGroupTierOne (Military_30001) › AddAttackTowerMutator › Attack (PlaneSpawner1)**
- removed **TempleTowerMutatorGroupTierOne (Military_30001) › AddAttackTowerMutator › Attack (PlaneSpawner1) › Weapon**
- removed **TempleTowerMutatorGroupTierOne (Military_30001) › AddAttackTowerMutator › Attack (PlaneSpawner1) › Weapon › Projectile › Travel**
- removed **TempleTowerMutatorGroupTierOne (Military_30001) › AddAttackTowerMutator › Attack (PlaneSpawner1) › Weapon › Projectile › CreateTower**
- removed **TempleTowerMutatorGroupTierOne (Military_30001) › AddAttackTowerMutator › Attack (PlaneSpawner1) › Weapon › Projectile › CreateTower › Tower (SpectreA)**
- removed **TempleTowerMutatorGroupTierOne (Military_30001) › AddAttackTowerMutator › Attack (PlaneSpawner1) › Weapon › SubTowerFilter**
- removed **TempleTowerMutatorGroupTierOne (Military_35001) › DamageTowerMutator**
- removed **TempleTowerMutatorGroupTierOne (Military_35001) › ProjectileSpeedTowerMutator**
- removed **TempleTowerMutatorGroupTierOne (Military_35001) › ProjectileSpeedTowerMutator › CheckTempleUnderLevel**
- removed **TempleTowerMutatorGroupTierOne (Military_40001) › AddAttackTowerMutator**
- removed **TempleTowerMutatorGroupTierOne (Military_40001) › AddAttackTowerMutator › Attack (BallisticMissileV3)**
- removed **TempleTowerMutatorGroupTierOne (Military_40001) › AddAttackTowerMutator › Attack (BallisticMissileV3) › Weapon**
- removed **TempleTowerMutatorGroupTierOne (Military_40001) › AddAttackTowerMutator › Attack (BallisticMissileV3) › Weapon › Projectile**
- removed **TempleTowerMutatorGroupTierOne (Military_40001) › AddAttackTowerMutator › Attack (BallisticMissileV3) › Weapon › Projectile › Travel**
- removed **TempleTowerMutatorGroupTierOne (Military_40001) › AddAttackTowerMutator › Attack (BallisticMissileV3) › Weapon › Projectile › Seeking**
- removed **TempleTowerMutatorGroupTierOne (Military_40001) › AddAttackTowerMutator › Attack (BallisticMissileV3) › Weapon › Projectile › On hit › Projectile (Explosion)**
- removed **TempleTowerMutatorGroupTierOne (Military_40001) › AddAttackTowerMutator › Attack (BallisticMissileV3) › Weapon › Projectile › On hit › Projectile (Explosion) › Lifetime**
- removed **TempleTowerMutatorGroupTierOne (Military_40001) › AddAttackTowerMutator › Attack (BallisticMissileV3) › Weapon › Projectile › On hit › Projectile (Explosion) › Damage**
- removed **TempleTowerMutatorGroupTierOne (Military_40001) › AddAttackTowerMutator › Attack (BallisticMissileV3) › Weapon › Projectile › On hit › Projectile (Explosion) › Bonus damage (Moabs)**
- removed **TempleTowerMutatorGroupTierOne (Military_40001) › AddAttackTowerMutator › Attack (BallisticMissileV3) › Filter › FilterWithTag**
- removed **TempleTowerMutatorGroupTierOne (Military_40001) › AddAttackTowerMutator › Attack (BallisticMissileV3) › AttackMinimumRange**
- removed **TempleTowerMutatorGroupTierOne (Military_45001) › DamageTowerMutator**
- removed **TempleTowerMutatorGroupTierOne (Military_45001) › ProjectileSpeedTowerMutator**
- removed **TempleTowerMutatorGroupTierOne (Military_50001) › AddAttackTowerMutator**
- removed **TempleTowerMutatorGroupTierOne (Military_50001) › AddAttackTowerMutator › Attack (PlaneSpawner2)**
- removed **TempleTowerMutatorGroupTierOne (Military_50001) › AddAttackTowerMutator › Attack (PlaneSpawner2) › Weapon**
- removed **TempleTowerMutatorGroupTierOne (Military_50001) › AddAttackTowerMutator › Attack (PlaneSpawner2) › Weapon › Projectile › Travel**
- removed **TempleTowerMutatorGroupTierOne (Military_50001) › AddAttackTowerMutator › Attack (PlaneSpawner2) › Weapon › Projectile › CreateTower**
- removed **TempleTowerMutatorGroupTierOne (Military_50001) › AddAttackTowerMutator › Attack (PlaneSpawner2) › Weapon › Projectile › CreateTower › Tower (SpectreVA)**
- removed **TempleTowerMutatorGroupTierOne (Military_50001) › AddAttackTowerMutator › Attack (PlaneSpawner2) › Weapon › SubTowerFilter**
- removed **TempleTowerMutatorGroupTierOne (Magic_10001) › AddAttackTowerMutator**
- removed **TempleTowerMutatorGroupTierOne (Magic_10001) › AddAttackTowerMutator › CheckTempleUnderLevel**
- removed **TempleTowerMutatorGroupTierOne (Magic_10001) › AddAttackTowerMutator › Attack (ArcaneBlast)**
- removed **TempleTowerMutatorGroupTierOne (Magic_10001) › AddAttackTowerMutator › Attack (ArcaneBlast) › Weapon (Right)**
- removed **TempleTowerMutatorGroupTierOne (Magic_10001) › AddAttackTowerMutator › Attack (ArcaneBlast) › Weapon (Right) › SingleEmmisionTowardsTarget**
- removed **TempleTowerMutatorGroupTierOne (Magic_10001) › AddAttackTowerMutator › Attack (ArcaneBlast) › Weapon (Right) › Projectile**
- removed **TempleTowerMutatorGroupTierOne (Magic_10001) › AddAttackTowerMutator › Attack (ArcaneBlast) › Weapon (Right) › Projectile › Damage**
- removed **TempleTowerMutatorGroupTierOne (Magic_10001) › AddAttackTowerMutator › Attack (ArcaneBlast) › Weapon (Right) › Projectile › Travel**
- removed **TempleTowerMutatorGroupTierOne (Magic_10001) › AddAttackTowerMutator › Attack (ArcaneBlast) › Weapon (Right) › Projectile › Seeking**
- removed **TempleTowerMutatorGroupTierOne (Magic_10001) › AddAttackTowerMutator › Attack (ArcaneBlast) › Weapon (Left)**
- removed **TempleTowerMutatorGroupTierOne (Magic_10001) › AddAttackTowerMutator › Attack (ArcaneBlast) › Weapon (Left) › SingleEmmisionTowardsTarget**
- removed **TempleTowerMutatorGroupTierOne (Magic_10001) › AddAttackTowerMutator › Attack (ArcaneBlast) › Weapon (Left) › Projectile**
- removed **TempleTowerMutatorGroupTierOne (Magic_10001) › AddAttackTowerMutator › Attack (ArcaneBlast) › Weapon (Left) › Projectile › Damage**
- removed **TempleTowerMutatorGroupTierOne (Magic_10001) › AddAttackTowerMutator › Attack (ArcaneBlast) › Weapon (Left) › Projectile › Travel**
- removed **TempleTowerMutatorGroupTierOne (Magic_10001) › AddAttackTowerMutator › Attack (ArcaneBlast) › Weapon (Left) › Projectile › Seeking**
- removed **TempleTowerMutatorGroupTierOne (Magic_10001) › AddAttackTowerMutator › Attack (ArcaneBlast) › Weapon (Right (1))**
- removed **TempleTowerMutatorGroupTierOne (Magic_10001) › AddAttackTowerMutator › Attack (ArcaneBlast) › Weapon (Right (1)) › SingleEmmisionTowardsTarget**
- removed **TempleTowerMutatorGroupTierOne (Magic_10001) › AddAttackTowerMutator › Attack (ArcaneBlast) › Weapon (Right (1)) › Projectile**
- removed **TempleTowerMutatorGroupTierOne (Magic_10001) › AddAttackTowerMutator › Attack (ArcaneBlast) › Weapon (Right (1)) › Projectile › Damage**
- removed **TempleTowerMutatorGroupTierOne (Magic_10001) › AddAttackTowerMutator › Attack (ArcaneBlast) › Weapon (Right (1)) › Projectile › Travel**
- removed **TempleTowerMutatorGroupTierOne (Magic_10001) › AddAttackTowerMutator › Attack (ArcaneBlast) › Weapon (Right (1)) › Projectile › Seeking**
- removed **TempleTowerMutatorGroupTierOne (Magic_10001) › AddAttackTowerMutator › Attack (ArcaneBlast) › Weapon (Left (1))**
- removed **TempleTowerMutatorGroupTierOne (Magic_10001) › AddAttackTowerMutator › Attack (ArcaneBlast) › Weapon (Left (1)) › SingleEmmisionTowardsTarget**
- removed **TempleTowerMutatorGroupTierOne (Magic_10001) › AddAttackTowerMutator › Attack (ArcaneBlast) › Weapon (Left (1)) › Projectile**
- removed **TempleTowerMutatorGroupTierOne (Magic_10001) › AddAttackTowerMutator › Attack (ArcaneBlast) › Weapon (Left (1)) › Projectile › Damage**
- removed **TempleTowerMutatorGroupTierOne (Magic_10001) › AddAttackTowerMutator › Attack (ArcaneBlast) › Weapon (Left (1)) › Projectile › Travel**
- removed **TempleTowerMutatorGroupTierOne (Magic_10001) › AddAttackTowerMutator › Attack (ArcaneBlast) › Weapon (Left (1)) › Projectile › Seeking**
- removed **TempleTowerMutatorGroupTierOne (Magic_15001) › PierceTowerMutator**
- removed **TempleTowerMutatorGroupTierOne (Magic_15001) › ProjectileSizeTowerMutator**
- removed **TempleTowerMutatorGroupTierOne (Magic_15001) › ProjectileSizeTowerMutator › CheckTempleUnderLevel**
- removed **TempleTowerMutatorGroupTierOne (Magic_20001) › WindChanceTowerMutator**
- removed **TempleTowerMutatorGroupTierOne (Magic_20001) › WindChanceTowerMutator › CheckTempleUnderLevel**
- removed **TempleTowerMutatorGroupTierOne (Magic_20001) › AddAttackTowerMutator**
- removed **TempleTowerMutatorGroupTierOne (Magic_20001) › AddAttackTowerMutator › CheckTempleUnderLevel**
- removed **TempleTowerMutatorGroupTierOne (Magic_20001) › AddAttackTowerMutator › Attack (StormBlast)**
- removed **TempleTowerMutatorGroupTierOne (Magic_20001) › AddAttackTowerMutator › Attack (StormBlast) › Weapon**
- removed **TempleTowerMutatorGroupTierOne (Magic_20001) › AddAttackTowerMutator › Attack (StormBlast) › Weapon › Projectile**
- removed **TempleTowerMutatorGroupTierOne (Magic_20001) › AddAttackTowerMutator › Attack (StormBlast) › Weapon › Projectile › FilterOutTag (Projectile)**
- removed **TempleTowerMutatorGroupTierOne (Magic_20001) › AddAttackTowerMutator › Attack (StormBlast) › Weapon › Projectile › FilterOutTag (Projectile) #2**
- removed **TempleTowerMutatorGroupTierOne (Magic_20001) › AddAttackTowerMutator › Attack (StormBlast) › Weapon › Projectile › FilterOutTag (Projectile) #3**
- removed **TempleTowerMutatorGroupTierOne (Magic_20001) › AddAttackTowerMutator › Attack (StormBlast) › Weapon › Projectile › FilterOutTag (Projectile) #4**
- removed **TempleTowerMutatorGroupTierOne (Magic_20001) › AddAttackTowerMutator › Attack (StormBlast) › Weapon › Projectile › FilterOutTag (Projectile) #5**
- removed **TempleTowerMutatorGroupTierOne (Magic_20001) › AddAttackTowerMutator › Attack (StormBlast) › Weapon › Projectile › Wind**
- removed **TempleTowerMutatorGroupTierOne (Magic_20001) › AddAttackTowerMutator › Attack (StormBlast) › Weapon › Projectile › Filter › FilterOutTag (Projectile)**
- removed **TempleTowerMutatorGroupTierOne (Magic_20001) › AddAttackTowerMutator › Attack (StormBlast) › Weapon › Projectile › Filter › FilterOutTag (Projectile) #2**
- removed **TempleTowerMutatorGroupTierOne (Magic_20001) › AddAttackTowerMutator › Attack (StormBlast) › Weapon › Projectile › Filter › FilterOutTag (Projectile) #3**
- removed **TempleTowerMutatorGroupTierOne (Magic_20001) › AddAttackTowerMutator › Attack (StormBlast) › Weapon › Projectile › Filter › FilterOutTag (Projectile) #4**
- removed **TempleTowerMutatorGroupTierOne (Magic_20001) › AddAttackTowerMutator › Attack (StormBlast) › Weapon › Projectile › Filter › FilterOutTag (Projectile) #5**
- removed **TempleTowerMutatorGroupTierOne (Magic_20001) › AddAttackTowerMutator › Attack (StormBlast) › Weapon › Projectile › RemoveMutatorsFromBloon (RemoveGlue)**
- removed **TempleTowerMutatorGroupTierOne (Magic_20001) › AddAttackTowerMutator › Attack (StormBlast) › Weapon › Projectile › RemoveMutatorsFromBloon (RemoveIce)**
- removed **TempleTowerMutatorGroupTierOne (Magic_20001) › AddAttackTowerMutator › Attack (StormBlast) › Weapon › Projectile › Lifetime**
- removed **TempleTowerMutatorGroupTierOne (Magic_20001) › AddAttackTowerMutator › Attack (StormBlast) › Weapon › Projectile › RemoveBloonModifiers**
- removed **TempleTowerMutatorGroupTierOne (Magic_25001) › PierceTowerMutator**
- removed **TempleTowerMutatorGroupTierOne (Magic_25001) › ProjectileSizeTowerMutator**
- removed **TempleTowerMutatorGroupTierOne (Magic_25001) › ProjectileSizeTowerMutator › CheckTempleUnderLevel**
- removed **TempleTowerMutatorGroupTierOne (Magic_30001) › AddAttackTowerMutator**
- removed **TempleTowerMutatorGroupTierOne (Magic_30001) › AddAttackTowerMutator › CheckTempleUnderLevel**
- removed **TempleTowerMutatorGroupTierOne (Magic_30001) › AddAttackTowerMutator › Attack (ArcaneBlastV2)**
- removed **TempleTowerMutatorGroupTierOne (Magic_30001) › AddAttackTowerMutator › Attack (ArcaneBlastV2) › Weapon (Right)**
- removed **TempleTowerMutatorGroupTierOne (Magic_30001) › AddAttackTowerMutator › Attack (ArcaneBlastV2) › Weapon (Right) › SingleEmmisionTowardsTarget**
- removed **TempleTowerMutatorGroupTierOne (Magic_30001) › AddAttackTowerMutator › Attack (ArcaneBlastV2) › Weapon (Right) › Projectile**
- removed **TempleTowerMutatorGroupTierOne (Magic_30001) › AddAttackTowerMutator › Attack (ArcaneBlastV2) › Weapon (Right) › Projectile › Damage**
- removed **TempleTowerMutatorGroupTierOne (Magic_30001) › AddAttackTowerMutator › Attack (ArcaneBlastV2) › Weapon (Right) › Projectile › Travel**
- removed **TempleTowerMutatorGroupTierOne (Magic_30001) › AddAttackTowerMutator › Attack (ArcaneBlastV2) › Weapon (Right) › Projectile › Seeking**
- removed **TempleTowerMutatorGroupTierOne (Magic_30001) › AddAttackTowerMutator › Attack (ArcaneBlastV2) › Weapon (Left)**
- removed **TempleTowerMutatorGroupTierOne (Magic_30001) › AddAttackTowerMutator › Attack (ArcaneBlastV2) › Weapon (Left) › SingleEmmisionTowardsTarget**
- removed **TempleTowerMutatorGroupTierOne (Magic_30001) › AddAttackTowerMutator › Attack (ArcaneBlastV2) › Weapon (Left) › Projectile**
- removed **TempleTowerMutatorGroupTierOne (Magic_30001) › AddAttackTowerMutator › Attack (ArcaneBlastV2) › Weapon (Left) › Projectile › Damage**
- removed **TempleTowerMutatorGroupTierOne (Magic_30001) › AddAttackTowerMutator › Attack (ArcaneBlastV2) › Weapon (Left) › Projectile › Travel**
- removed **TempleTowerMutatorGroupTierOne (Magic_30001) › AddAttackTowerMutator › Attack (ArcaneBlastV2) › Weapon (Left) › Projectile › Seeking**
- removed **TempleTowerMutatorGroupTierOne (Magic_30001) › AddAttackTowerMutator › Attack (ArcaneBlastV2) › Weapon (Right (1))**
- removed **TempleTowerMutatorGroupTierOne (Magic_30001) › AddAttackTowerMutator › Attack (ArcaneBlastV2) › Weapon (Right (1)) › SingleEmmisionTowardsTarget**
- removed **TempleTowerMutatorGroupTierOne (Magic_30001) › AddAttackTowerMutator › Attack (ArcaneBlastV2) › Weapon (Right (1)) › Projectile**
- removed **TempleTowerMutatorGroupTierOne (Magic_30001) › AddAttackTowerMutator › Attack (ArcaneBlastV2) › Weapon (Right (1)) › Projectile › Damage**
- removed **TempleTowerMutatorGroupTierOne (Magic_30001) › AddAttackTowerMutator › Attack (ArcaneBlastV2) › Weapon (Right (1)) › Projectile › Travel**
- removed **TempleTowerMutatorGroupTierOne (Magic_30001) › AddAttackTowerMutator › Attack (ArcaneBlastV2) › Weapon (Right (1)) › Projectile › Seeking**
- removed **TempleTowerMutatorGroupTierOne (Magic_30001) › AddAttackTowerMutator › Attack (ArcaneBlastV2) › Weapon (Left (1))**
- removed **TempleTowerMutatorGroupTierOne (Magic_30001) › AddAttackTowerMutator › Attack (ArcaneBlastV2) › Weapon (Left (1)) › SingleEmmisionTowardsTarget**
- removed **TempleTowerMutatorGroupTierOne (Magic_30001) › AddAttackTowerMutator › Attack (ArcaneBlastV2) › Weapon (Left (1)) › Projectile**
- removed **TempleTowerMutatorGroupTierOne (Magic_30001) › AddAttackTowerMutator › Attack (ArcaneBlastV2) › Weapon (Left (1)) › Projectile › Damage**
- removed **TempleTowerMutatorGroupTierOne (Magic_30001) › AddAttackTowerMutator › Attack (ArcaneBlastV2) › Weapon (Left (1)) › Projectile › Travel**
- removed **TempleTowerMutatorGroupTierOne (Magic_30001) › AddAttackTowerMutator › Attack (ArcaneBlastV2) › Weapon (Left (1)) › Projectile › Seeking**
- removed **TempleTowerMutatorGroupTierOne (Magic_35001) › WindChanceTowerMutator**
- removed **TempleTowerMutatorGroupTierOne (Magic_35001) › AddAttackTowerMutator**
- removed **TempleTowerMutatorGroupTierOne (Magic_35001) › AddAttackTowerMutator › Attack (StormBlastV2)**
- removed **TempleTowerMutatorGroupTierOne (Magic_35001) › AddAttackTowerMutator › Attack (StormBlastV2) › Weapon**
- removed **TempleTowerMutatorGroupTierOne (Magic_35001) › AddAttackTowerMutator › Attack (StormBlastV2) › Weapon › Projectile**
- removed **TempleTowerMutatorGroupTierOne (Magic_35001) › AddAttackTowerMutator › Attack (StormBlastV2) › Weapon › Projectile › FilterOutTag (Projectile)**
- removed **TempleTowerMutatorGroupTierOne (Magic_35001) › AddAttackTowerMutator › Attack (StormBlastV2) › Weapon › Projectile › FilterOutTag (Projectile) #2**
- removed **TempleTowerMutatorGroupTierOne (Magic_35001) › AddAttackTowerMutator › Attack (StormBlastV2) › Weapon › Projectile › FilterOutTag (Projectile) #3**
- removed **TempleTowerMutatorGroupTierOne (Magic_35001) › AddAttackTowerMutator › Attack (StormBlastV2) › Weapon › Projectile › FilterOutTag (Projectile) #4**
- removed **TempleTowerMutatorGroupTierOne (Magic_35001) › AddAttackTowerMutator › Attack (StormBlastV2) › Weapon › Projectile › Wind**
- removed **TempleTowerMutatorGroupTierOne (Magic_35001) › AddAttackTowerMutator › Attack (StormBlastV2) › Weapon › Projectile › Filter › FilterOutTag (Projectile)**
- removed **TempleTowerMutatorGroupTierOne (Magic_35001) › AddAttackTowerMutator › Attack (StormBlastV2) › Weapon › Projectile › Filter › FilterOutTag (Projectile) #2**
- removed **TempleTowerMutatorGroupTierOne (Magic_35001) › AddAttackTowerMutator › Attack (StormBlastV2) › Weapon › Projectile › Filter › FilterOutTag (Projectile) #3**
- removed **TempleTowerMutatorGroupTierOne (Magic_35001) › AddAttackTowerMutator › Attack (StormBlastV2) › Weapon › Projectile › Filter › FilterOutTag (Projectile) #4**
- removed **TempleTowerMutatorGroupTierOne (Magic_35001) › AddAttackTowerMutator › Attack (StormBlastV2) › Weapon › Projectile › RemoveMutatorsFromBloon (RemoveGlue)**
- removed **TempleTowerMutatorGroupTierOne (Magic_35001) › AddAttackTowerMutator › Attack (StormBlastV2) › Weapon › Projectile › RemoveMutatorsFromBloon (RemoveIce)**
- removed **TempleTowerMutatorGroupTierOne (Magic_35001) › AddAttackTowerMutator › Attack (StormBlastV2) › Weapon › Projectile › Lifetime**
- removed **TempleTowerMutatorGroupTierOne (Magic_35001) › AddAttackTowerMutator › Attack (StormBlastV2) › Weapon › Projectile › CollideExtraPierceReduction (Bfb)**
- removed **TempleTowerMutatorGroupTierOne (Magic_35001) › AddAttackTowerMutator › Attack (StormBlastV2) › Weapon › Projectile › CollideExtraPierceReduction (Ddt)**
- removed **TempleTowerMutatorGroupTierOne (Magic_35001) › AddAttackTowerMutator › Attack (StormBlastV2) › Weapon › Projectile › RemoveBloonModifiers**
- removed **TempleTowerMutatorGroupTierOne (Magic_40001) › AddAttackTowerMutator**
- removed **TempleTowerMutatorGroupTierOne (Magic_40001) › AddAttackTowerMutator › Attack (ArcaneBlastV3)**
- removed **TempleTowerMutatorGroupTierOne (Magic_40001) › AddAttackTowerMutator › Attack (ArcaneBlastV3) › Weapon (Right)**
- removed **TempleTowerMutatorGroupTierOne (Magic_40001) › AddAttackTowerMutator › Attack (ArcaneBlastV3) › Weapon (Right) › SingleEmmisionTowardsTarget**
- removed **TempleTowerMutatorGroupTierOne (Magic_40001) › AddAttackTowerMutator › Attack (ArcaneBlastV3) › Weapon (Right) › Projectile**
- removed **TempleTowerMutatorGroupTierOne (Magic_40001) › AddAttackTowerMutator › Attack (ArcaneBlastV3) › Weapon (Right) › Projectile › Damage**
- removed **TempleTowerMutatorGroupTierOne (Magic_40001) › AddAttackTowerMutator › Attack (ArcaneBlastV3) › Weapon (Right) › Projectile › Travel**
- removed **TempleTowerMutatorGroupTierOne (Magic_40001) › AddAttackTowerMutator › Attack (ArcaneBlastV3) › Weapon (Right) › Projectile › Seeking**
- removed **TempleTowerMutatorGroupTierOne (Magic_40001) › AddAttackTowerMutator › Attack (ArcaneBlastV3) › Weapon (Left)**
- removed **TempleTowerMutatorGroupTierOne (Magic_40001) › AddAttackTowerMutator › Attack (ArcaneBlastV3) › Weapon (Left) › SingleEmmisionTowardsTarget**
- removed **TempleTowerMutatorGroupTierOne (Magic_40001) › AddAttackTowerMutator › Attack (ArcaneBlastV3) › Weapon (Left) › Projectile**
- removed **TempleTowerMutatorGroupTierOne (Magic_40001) › AddAttackTowerMutator › Attack (ArcaneBlastV3) › Weapon (Left) › Projectile › Damage**
- removed **TempleTowerMutatorGroupTierOne (Magic_40001) › AddAttackTowerMutator › Attack (ArcaneBlastV3) › Weapon (Left) › Projectile › Travel**
- removed **TempleTowerMutatorGroupTierOne (Magic_40001) › AddAttackTowerMutator › Attack (ArcaneBlastV3) › Weapon (Left) › Projectile › Seeking**
- removed **TempleTowerMutatorGroupTierOne (Magic_40001) › AddAttackTowerMutator › Attack (ArcaneBlastV3) › Weapon (Right (1))**
- removed **TempleTowerMutatorGroupTierOne (Magic_40001) › AddAttackTowerMutator › Attack (ArcaneBlastV3) › Weapon (Right (1)) › SingleEmmisionTowardsTarget**
- removed **TempleTowerMutatorGroupTierOne (Magic_40001) › AddAttackTowerMutator › Attack (ArcaneBlastV3) › Weapon (Right (1)) › Projectile**
- removed **TempleTowerMutatorGroupTierOne (Magic_40001) › AddAttackTowerMutator › Attack (ArcaneBlastV3) › Weapon (Right (1)) › Projectile › Damage**
- removed **TempleTowerMutatorGroupTierOne (Magic_40001) › AddAttackTowerMutator › Attack (ArcaneBlastV3) › Weapon (Right (1)) › Projectile › Travel**
- removed **TempleTowerMutatorGroupTierOne (Magic_40001) › AddAttackTowerMutator › Attack (ArcaneBlastV3) › Weapon (Right (1)) › Projectile › Seeking**
- removed **TempleTowerMutatorGroupTierOne (Magic_40001) › AddAttackTowerMutator › Attack (ArcaneBlastV3) › Weapon (Left (1))**
- removed **TempleTowerMutatorGroupTierOne (Magic_40001) › AddAttackTowerMutator › Attack (ArcaneBlastV3) › Weapon (Left (1)) › SingleEmmisionTowardsTarget**
- removed **TempleTowerMutatorGroupTierOne (Magic_40001) › AddAttackTowerMutator › Attack (ArcaneBlastV3) › Weapon (Left (1)) › Projectile**
- removed **TempleTowerMutatorGroupTierOne (Magic_40001) › AddAttackTowerMutator › Attack (ArcaneBlastV3) › Weapon (Left (1)) › Projectile › Damage**
- removed **TempleTowerMutatorGroupTierOne (Magic_40001) › AddAttackTowerMutator › Attack (ArcaneBlastV3) › Weapon (Left (1)) › Projectile › Travel**
- removed **TempleTowerMutatorGroupTierOne (Magic_40001) › AddAttackTowerMutator › Attack (ArcaneBlastV3) › Weapon (Left (1)) › Projectile › Seeking**
- removed **TempleTowerMutatorGroupTierOne (Magic_40001) › AddAttackTowerMutator › Attack (ArcaneBlastV3) › Weapon (Right (2))**
- removed **TempleTowerMutatorGroupTierOne (Magic_40001) › AddAttackTowerMutator › Attack (ArcaneBlastV3) › Weapon (Right (2)) › SingleEmmisionTowardsTarget**
- removed **TempleTowerMutatorGroupTierOne (Magic_40001) › AddAttackTowerMutator › Attack (ArcaneBlastV3) › Weapon (Right (2)) › Projectile**
- removed **TempleTowerMutatorGroupTierOne (Magic_40001) › AddAttackTowerMutator › Attack (ArcaneBlastV3) › Weapon (Right (2)) › Projectile › Damage**
- removed **TempleTowerMutatorGroupTierOne (Magic_40001) › AddAttackTowerMutator › Attack (ArcaneBlastV3) › Weapon (Right (2)) › Projectile › Travel**
- removed **TempleTowerMutatorGroupTierOne (Magic_40001) › AddAttackTowerMutator › Attack (ArcaneBlastV3) › Weapon (Right (2)) › Projectile › Seeking**
- removed **TempleTowerMutatorGroupTierOne (Magic_40001) › AddAttackTowerMutator › Attack (ArcaneBlastV3) › Weapon (Left (2))**
- removed **TempleTowerMutatorGroupTierOne (Magic_40001) › AddAttackTowerMutator › Attack (ArcaneBlastV3) › Weapon (Left (2)) › SingleEmmisionTowardsTarget**
- removed **TempleTowerMutatorGroupTierOne (Magic_40001) › AddAttackTowerMutator › Attack (ArcaneBlastV3) › Weapon (Left (2)) › Projectile**
- removed **TempleTowerMutatorGroupTierOne (Magic_40001) › AddAttackTowerMutator › Attack (ArcaneBlastV3) › Weapon (Left (2)) › Projectile › Damage**
- removed **TempleTowerMutatorGroupTierOne (Magic_40001) › AddAttackTowerMutator › Attack (ArcaneBlastV3) › Weapon (Left (2)) › Projectile › Travel**
- removed **TempleTowerMutatorGroupTierOne (Magic_40001) › AddAttackTowerMutator › Attack (ArcaneBlastV3) › Weapon (Left (2)) › Projectile › Seeking**
- removed **TempleTowerMutatorGroupTierOne (Magic_45001) › PierceTowerMutator**
- removed **TempleTowerMutatorGroupTierOne (Magic_45001) › ProjectileSizeTowerMutator**
- removed **TempleTowerMutatorGroupTierOne (Magic_50001) › AddAttackTowerMutator**
- removed **TempleTowerMutatorGroupTierOne (Magic_50001) › AddAttackTowerMutator › Attack (AvatarSpawner)**
- removed **TempleTowerMutatorGroupTierOne (Magic_50001) › AddAttackTowerMutator › Attack (AvatarSpawner) › Weapon**
- removed **TempleTowerMutatorGroupTierOne (Magic_50001) › AddAttackTowerMutator › Attack (AvatarSpawner) › Weapon › Projectile**
- removed **TempleTowerMutatorGroupTierOne (Magic_50001) › AddAttackTowerMutator › Attack (AvatarSpawner) › Weapon › Projectile › CreateTower**
- removed **TempleTowerMutatorGroupTierOne (Magic_50001) › AddAttackTowerMutator › Attack (AvatarSpawner) › Weapon › Projectile › CreateTower › Tower (SunAvatarMini)**
- removed **TempleTowerMutatorGroupTierOne (Magic_50001) › AddAttackTowerMutator › Attack (AvatarSpawner) › Weapon › Projectile › Lifetime**
- removed **TempleTowerMutatorGroupTierOne (Magic_50001) › AddAttackTowerMutator › Attack (AvatarSpawner) › Weapon › WeaponRateMin**
- removed **TempleTowerMutatorGroupTierOne (Magic_50001) › AddAttackTowerMutator › Attack (AvatarSpawner) › RandomPosition**
- removed **TempleTowerMutatorGroupTierOne (Support_10001) › RangeTowerMutator**
- removed **TempleTowerMutatorGroupTierOne (Support_10001) › AddBehaviorToTowerMutator**
- removed **TempleTowerMutatorGroupTierOne (Support_10001) › AddBehaviorToTowerMutator › CheckTempleUnderLevel**
- removed **TempleTowerMutatorGroupTierOne (Support_10001) › AddBehaviorToTowerMutator › PerRoundCashBonusTower**
- removed **TempleTowerMutatorGroupTierOne (Support_15001) › AddBehaviorToTowerMutator (15001)**
- removed **TempleTowerMutatorGroupTierOne (Support_15001) › AddBehaviorToTowerMutator (15001) › BonusCashZone**
- removed **TempleTowerMutatorGroupTierOne (Support_15001) › AddBehaviorToTowerMutator (15001_EndOfRoundCash)**
- removed **TempleTowerMutatorGroupTierOne (Support_15001) › AddBehaviorToTowerMutator (15001_EndOfRoundCash) › CheckTempleUnderLevel**
- removed **TempleTowerMutatorGroupTierOne (Support_15001) › AddBehaviorToTowerMutator (15001_EndOfRoundCash) › PerRoundCashBonusTower**
- removed **TempleTowerMutatorGroupTierOne (Support_20001) › AddBehaviorToTowerMutator**
- removed **TempleTowerMutatorGroupTierOne (Support_20001) › AddBehaviorToTowerMutator › Attack speed buff**
- removed **TempleTowerMutatorGroupTierOne (Support_25001) › AddBehaviorToTowerMutator**
- removed **TempleTowerMutatorGroupTierOne (Support_25001) › AddBehaviorToTowerMutator › CheckTempleUnderLevel**
- removed **TempleTowerMutatorGroupTierOne (Support_25001) › AddBehaviorToTowerMutator › Discount**
- removed **TempleTowerMutatorGroupTierOne (Support_30001) › AddBehaviorToTowerMutator (30001_PierceZone)**
- removed **TempleTowerMutatorGroupTierOne (Support_30001) › AddBehaviorToTowerMutator (30001_PierceZone) › Pierce buff**
- removed **TempleTowerMutatorGroupTierOne (Support_30001) › AddBehaviorToTowerMutator (30001)**
- removed **TempleTowerMutatorGroupTierOne (Support_30001) › AddBehaviorToTowerMutator (30001) › Range buff**
- removed **TempleTowerMutatorGroupTierOne (Support_35001) › AddBehaviorToTowerMutator**
- removed **TempleTowerMutatorGroupTierOne (Support_35001) › AddBehaviorToTowerMutator › Damage buff**
- removed **TempleTowerMutatorGroupTierOne (Support_40001) › AddBehaviorToTowerMutator (40001)**
- removed **TempleTowerMutatorGroupTierOne (Support_40001) › AddBehaviorToTowerMutator (40001) › Attack speed buff**
- removed **TempleTowerMutatorGroupTierOne (Support_40001) › AddBehaviorToTowerMutator (40001_EndOfRoundCash)**
- removed **TempleTowerMutatorGroupTierOne (Support_40001) › AddBehaviorToTowerMutator (40001_EndOfRoundCash) › PerRoundCashBonusTower**
- removed **TempleTowerMutatorGroupTierOne (Support_45001) › AddBehaviorToTowerMutator**
- removed **TempleTowerMutatorGroupTierOne (Support_45001) › AddBehaviorToTowerMutator › Discount**
- removed **TempleTowerMutatorGroupTierOne (Support_50001) › AddBehaviorToTowerMutator**
- removed **TempleTowerMutatorGroupTierOne (Support_50001) › AddBehaviorToTowerMutator › Damage buff**

> [!abstract]- Full stats at 500
> - **Tower** range 65
> - **Attack** camo ✗ · attack Through Walls yes
>   - **Weapon** cooldown 0.05s
>     - **RandomArcEmission** count 1 · random Angle 8 · start Offset 1
>     - **Projectile** pierce 20
>       - **Travel** speed 500 · lasts 0.3s
>       - **Wind** distance Max ∞ · speed Multiplier 1
>       - **Damage** damage 15
> - **MonkeyTemple** tower Group Count 4 · upgrade Animation 3 · weapon Delay 5 · temple Id TrueTemple · transformation Animation 2 · transformation Weapon Delay 5 · hero Overlap YAdjustment 7
>   - **AddAttackTowerMutator** lasts -1s
>     - **CheckTempleUnderLevel** temple Type TrueTemple
>     - **Attack (TrueGoldenGlaives)** camo ✗ · range 65 · attack Through Walls yes
>       - **Weapon** cooldown 1.3s
>         - **Projectile** pierce 50
>           - **Bounces to new target** distance 150 · max Bounces ∞
>           - **Damage** damage 50
>           - **FollowPath** path 0, 0, 0, -4.663, 17.84, 0, -7.93, 33.93, 0, -9.912, 48.33, 0, -10.73, 61.09, 0, -10.48, 72.27, 0, -9.297, 81.92, 0, -7.284, 90.08, 0, -4.556, 96.81, 0, -1.228, 102.2, 0, 2.588, 106.2, 0, 6.777, 109, 0, 11.22, 110.5, 0, 15.82, 110.9, 0, 20.44, 110.1, 0, 24.99, 108.3, 0, 29.34, 105.5, 0, 33.37, 101.7, 0, 36.99, 97.06, 0, 40.07, 91.52, 0, 42.49, 85.19, 0, 44.16, 78.1, 0, 44.94, 70.31, 0, 44.73, 61.89, 0, 43.42, 52.87, 0, 40.88, 43.3, 0, 37.01, 33.25, 0, 31.7, 22.77, 0, 24.82, 11.9, 0, 16.27, 0.7, 0 · destroy At End Of Path yes · speed 250
>           - **Travel** speed 250 · lasts 2s
>   - **ReloadTimeTowerMutator** multiplier 0.1 · lasts -1s
>     - **CheckTempleUnderLevel** temple Type TrueTemple
>   - **AddAttackTowerMutator** lasts -1s
>     - **CheckTempleUnderLevel** temple Type TrueTemple
>     - **Attack (TrueGoldenGlaivesV2)** camo ✗ · range 65 · attack Through Walls yes
>       - **Weapon** cooldown 0.8s
>         - **Projectile** pierce 50
>           - **Bounces to new target** distance 150 · max Bounces ∞
>           - **Damage** damage 100
>           - **FollowPath** path 0, 0, 0, -4.663, 17.84, 0, -7.93, 33.93, 0, -9.912, 48.33, 0, -10.73, 61.09, 0, -10.48, 72.27, 0, -9.297, 81.92, 0, -7.284, 90.08, 0, -4.556, 96.81, 0, -1.228, 102.2, 0, 2.588, 106.2, 0, 6.777, 109, 0, 11.22, 110.5, 0, 15.82, 110.9, 0, 20.44, 110.1, 0, 24.99, 108.3, 0, 29.34, 105.5, 0, 33.37, 101.7, 0, 36.99, 97.06, 0, 40.07, 91.52, 0, 42.49, 85.19, 0, 44.16, 78.1, 0, 44.94, 70.31, 0, 44.73, 61.89, 0, 43.42, 52.87, 0, 40.88, 43.3, 0, 37.01, 33.25, 0, 31.7, 22.77, 0, 24.82, 11.9, 0, 16.27, 0.7, 0 · destroy At End Of Path yes · speed 250
>           - **Travel** speed 250 · lasts 2s
>   - **ReloadTimeTowerMutator** multiplier 0.2 · lasts -1s
>     - **CheckTempleUnderLevel** temple Type TrueTemple
>   - **AddAttackTowerMutator** lasts -1s
>     - **CheckTempleUnderLevel** temple Type TrueTemple
>     - **Attack (TrueBladeShooter)** camo ✗ · range 65 · attack Through Walls yes
>       - **Weapon** cooldown 2s
>         - **Emission** spread 360° · offset 22.5 · count 8
>         - **Projectile** pierce 100
>           - **Damage** damage 100
>           - **Travel** speed 160 · lasts 3.125s
>   - **ReloadTimeTowerMutator** multiplier 0.3 · lasts -1s
>     - **CheckTempleUnderLevel** temple Type TrueTemple
>   - **AddAttackTowerMutator** lasts -1s
>     - **Attack (TrueGoldenGlaivesV3)** camo ✗ · range 65 · attack Through Walls yes
>       - **Weapon** cooldown 0.5s
>         - **Projectile** pierce 50
>           - **Bounces to new target** distance 150 · max Bounces ∞
>           - **Damage** damage 150
>           - **FollowPath** path 0, 0, 0, -4.663, 17.84, 0, -7.93, 33.93, 0, -9.912, 48.33, 0, -10.73, 61.09, 0, -10.48, 72.27, 0, -9.297, 81.92, 0, -7.284, 90.08, 0, -4.556, 96.81, 0, -1.228, 102.2, 0, 2.588, 106.2, 0, 6.777, 109, 0, 11.22, 110.5, 0, 15.82, 110.9, 0, 20.44, 110.1, 0, 24.99, 108.3, 0, 29.34, 105.5, 0, 33.37, 101.7, 0, 36.99, 97.06, 0, 40.07, 91.52, 0, 42.49, 85.19, 0, 44.16, 78.1, 0, 44.94, 70.31, 0, 44.73, 61.89, 0, 43.42, 52.87, 0, 40.88, 43.3, 0, 37.01, 33.25, 0, 31.7, 22.77, 0, 24.82, 11.9, 0, 16.27, 0.7, 0 · destroy At End Of Path yes · speed 250
>           - **Travel** speed 250 · lasts 2s
>   - **ReloadTimeTowerMutator** multiplier 0.4 · lasts -1s
>   - **AddAttackTowerMutator** lasts -1s
>     - **Attack (TrueBladeShooterV2)** camo ✗ · range 65 · attack Through Walls yes
>       - **Weapon** cooldown 1.5s
>         - **Emission** spread 360° · offset 22.5 · count 8
>         - **Projectile** pierce 200
>           - **Damage** damage 250
>           - **Travel** speed 160 · lasts 3.125s
>   - **AddAttackTowerMutator** lasts -1s
>     - **CheckTempleUnderLevel** temple Type TrueTemple
>     - **Attack (TrueBallisticMissile)** camo ✗ · range ∞ · attack Through Walls yes
>       - **Weapon** cooldown 12s
>         - **Projectile** max pierce 1 · pierce 1
>           - **Travel** speed 350 · lasts 5.714s
>           - **Seeking** distance ∞ · track New Targets yes · max Seek Angle 180 · turn Rate 360
>             - **Projectile (Explosion)** pierce 40
>               - **Lifetime** lasts 0.05s
>               - **Damage** damage 1
>               - **Bonus damage (Moabs)** +1999 damage vs Moabs
>         - **FilterWithTag** moab Tag yes · tag Moabs · has Moab Tag yes
>       - **AttackMinimumRange** minimum Range 100
>   - **DamageTowerMutator** damage 2 · lasts -1s
>   - **ProjectileSpeedTowerMutator** speed Modifier 0.12 · lasts -1s
>     - **CheckTempleUnderLevel** temple Type TrueTemple
>   - **AddAttackTowerMutator** lasts -1s
>     - **CheckTempleUnderLevel** temple Type TrueTemple
>     - **Attack (TrueBallisticMissileV2)** camo ✗ · range ∞ · attack Through Walls yes
>       - **Weapon** cooldown 6s
>         - **Projectile** max pierce 1 · pierce 1
>           - **Travel** speed 350 · lasts 5.714s
>           - **Seeking** distance ∞ · track New Targets yes · max Seek Angle 180 · turn Rate 360
>             - **Projectile (Explosion)** pierce 40
>               - **Lifetime** lasts 0.05s
>               - **Damage** damage 1
>               - **Bonus damage (Moabs)** +1999 damage vs Moabs
>         - **FilterWithTag** moab Tag yes · tag Moabs · has Moab Tag yes
>       - **AttackMinimumRange** minimum Range 100
>   - **DamageTowerMutator** damage 2 · lasts -1s
>   - **ProjectileSpeedTowerMutator** speed Modifier 0.24 · lasts -1s
>     - **CheckTempleUnderLevel** temple Type TrueTemple
>   - **AddAttackTowerMutator** lasts -1s
>     - **CheckTempleUnderLevel** temple Type TrueTemple
>     - **Attack (TruePlaneSpawner1)** camo ✓ · attack Through Walls yes
>       - **Weapon** fire Between Rounds yes · cooldown 2s
>           - **Travel** lasts NaNs
>           - **CreateTower** height 250 · position At Target yes
>             - **Tower (SpectreC)** tower SpectreC
>         - **SubTowerFilter** base Sub Tower Id SpectreC · base Sub Tower Ids SpectreC · max Number Of Sub Towers 1 · check For Pre Existing yes
>   - **DamageTowerMutator** damage 2 · lasts -1s
>   - **ProjectileSpeedTowerMutator** speed Modifier 0.36 · lasts -1s
>     - **CheckTempleUnderLevel** temple Type TrueTemple
>   - **AddAttackTowerMutator** lasts -1s
>     - **Attack (TrueBallisticMissileV3)** camo ✗ · range ∞ · attack Through Walls yes
>       - **Weapon** cooldown 3s
>         - **Projectile** max pierce 1 · pierce 1
>           - **Travel** speed 350 · lasts 5.714s
>           - **Seeking** distance ∞ · track New Targets yes · max Seek Angle 180 · turn Rate 360
>             - **Projectile (Explosion)** pierce 40
>               - **Lifetime** lasts 0.05s
>               - **Damage** damage 1
>               - **Bonus damage (Moabs)** +1999 damage vs Moabs
>         - **FilterWithTag** moab Tag yes · tag Moabs · has Moab Tag yes
>       - **AttackMinimumRange** minimum Range 100
>   - **DamageTowerMutator** damage 4 · lasts -1s
>   - **ProjectileSpeedTowerMutator** speed Modifier 0.5 · lasts -1s
>   - **AddAttackTowerMutator** lasts -1s
>     - **Attack (TruePlaneSpawner2)** camo ✓ · attack Through Walls yes
>       - **Weapon** fire Between Rounds yes · cooldown 2s
>           - **Travel** lasts NaNs
>           - **CreateTower** height 250 · position At Target yes
>             - **Tower (SpectreVC)** tower SpectreVC
>         - **SubTowerFilter** base Sub Tower Id SpectreVC · base Sub Tower Ids SpectreVC · max Number Of Sub Towers 2 · check For Pre Existing yes
>   - **AddAttackTowerMutator** lasts -1s
>     - **CheckTempleUnderLevel** temple Type TrueTemple
>     - **Attack (TrueArcaneBlast)** camo ✗ · range 65 · attack Through Walls yes
>       - **Weapon (Right)** cooldown 2s
>         - **SingleEmmisionTowardsTarget** offset 60
>         - **Projectile** pierce 15
>           - **Damage** damage 40
>           - **Travel** speed 200 · lasts 1.6s
>           - **Seeking** distance ∞ · track New Targets yes · max Seek Angle 180 · turn Rate 620
>       - **Weapon (Left)** cooldown 2s
>         - **SingleEmmisionTowardsTarget** offset -60
>         - **Projectile** pierce 15
>           - **Damage** damage 40
>           - **Travel** speed 200 · lasts 1.6s
>           - **Seeking** distance ∞ · track New Targets yes · max Seek Angle 180 · turn Rate 620
>       - **Weapon (Right (1))** cooldown 2s
>         - **SingleEmmisionTowardsTarget** offset 100
>         - **Projectile** pierce 15
>           - **Damage** damage 40
>           - **Travel** speed 200 · lasts 1.6s
>           - **Seeking** distance ∞ · track New Targets yes · max Seek Angle 180 · turn Rate 620
>       - **Weapon (Left (1))** cooldown 2s
>         - **SingleEmmisionTowardsTarget** offset -100
>         - **Projectile** pierce 15
>           - **Damage** damage 40
>           - **Travel** speed 200 · lasts 1.6s
>           - **Seeking** distance ∞ · track New Targets yes · max Seek Angle 180 · turn Rate 620
>   - **PierceTowerMutator** pierce 5 · lasts -1s
>   - **ProjectileSizeTowerMutator** size Modifier 0.15 · asset Size Modifier 0.075 · lasts -1s
>     - **CheckTempleUnderLevel** temple Type TrueTemple
>   - **WindChanceTowerMutator** wind Chance 0.1 · lasts -1s
>     - **CheckTempleUnderLevel** temple Type TrueTemple
>   - **AddAttackTowerMutator** lasts -1s
>     - **CheckTempleUnderLevel** temple Type TrueTemple
>     - **Attack (TrueStormBlast)** camo ✓ · range 65 · attack Through Walls yes
>       - **Weapon** cooldown 5s
>         - **Projectile** pierce 100
>           - **FilterOutTag (Projectile)** tag Bfb
>           - **FilterOutTag (Projectile) #2** tag Ddt
>           - **FilterOutTag (Projectile) #3** tag Zomg
>           - **FilterOutTag (Projectile) #4** tag Bad
>           - **FilterOutTag (Projectile) #5** tag Boss
>           - **Wind** distance Min 33 · distance Max ∞ · chance 1 · speed Multiplier 1
>             - **FilterOutTag (Projectile)** tag Bfb
>             - **FilterOutTag (Projectile) #2** tag Ddt
>             - **FilterOutTag (Projectile) #3** tag Zomg
>             - **FilterOutTag (Projectile) #4** tag Bad
>             - **FilterOutTag (Projectile) #5** tag Boss
>           - **RemoveMutatorsFromBloon (RemoveGlue)** key Glue · keys Glue
>           - **RemoveMutatorsFromBloon (RemoveIce)** key Ice · keys Ice
>           - **Lifetime** lasts 0.05s
>           - **RemoveBloonModifiers** cleanse Camo yes
>   - **PierceTowerMutator** pierce 5 · lasts -1s
>   - **ProjectileSizeTowerMutator** size Modifier 0.3 · asset Size Modifier 0.15 · lasts -1s
>     - **CheckTempleUnderLevel** temple Type TrueTemple
>   - **AddAttackTowerMutator** lasts -1s
>     - **CheckTempleUnderLevel** temple Type TrueTemple
>     - **Attack (TrueArcaneBlastV2)** camo ✗ · range 65 · attack Through Walls yes
>       - **Weapon (Right)** cooldown 2s
>         - **SingleEmmisionTowardsTarget** offset 60
>         - **Projectile** pierce 15
>           - **Damage** damage 60
>           - **Travel** speed 200 · lasts 1.6s
>           - **Seeking** distance ∞ · track New Targets yes · max Seek Angle 180 · turn Rate 620
>       - **Weapon (Left)** cooldown 2s
>         - **SingleEmmisionTowardsTarget** offset -60
>         - **Projectile** pierce 15
>           - **Damage** damage 60
>           - **Travel** speed 200 · lasts 1.6s
>           - **Seeking** distance ∞ · track New Targets yes · max Seek Angle 180 · turn Rate 620
>       - **Weapon (Right (1))** cooldown 2s
>         - **SingleEmmisionTowardsTarget** offset 100
>         - **Projectile** pierce 15
>           - **Damage** damage 60
>           - **Travel** speed 200 · lasts 1.6s
>           - **Seeking** distance ∞ · track New Targets yes · max Seek Angle 180 · turn Rate 620
>       - **Weapon (Left (1))** cooldown 2s
>         - **SingleEmmisionTowardsTarget** offset -100
>         - **Projectile** pierce 15
>           - **Damage** damage 60
>           - **Travel** speed 200 · lasts 1.6s
>           - **Seeking** distance ∞ · track New Targets yes · max Seek Angle 180 · turn Rate 620
>   - **WindChanceTowerMutator** wind Chance 0.2 · lasts -1s
>   - **AddAttackTowerMutator** lasts -1s
>     - **Attack (TrueStormBlastV2)** camo ✓ · range 65 · attack Through Walls yes
>       - **Weapon** cooldown 5s
>         - **Projectile** pierce 100
>           - **FilterOutTag (Projectile)** tag Zomg
>           - **FilterOutTag (Projectile) #2** tag Bad
>           - **FilterOutTag (Projectile) #3** tag Boss
>           - **FilterOutTag (Projectile) #4** tag Mad
>           - **Wind** distance Min 33 · distance Max ∞ · chance 1 · affect Moab yes · speed Multiplier 1
>             - **FilterOutTag (Projectile)** tag Zomg
>             - **FilterOutTag (Projectile) #2** tag Bad
>             - **FilterOutTag (Projectile) #3** tag Boss
>             - **FilterOutTag (Projectile) #4** tag Mad
>           - **RemoveMutatorsFromBloon (RemoveGlue)** key Glue · keys Glue
>           - **RemoveMutatorsFromBloon (RemoveIce)** key Ice · keys Ice
>           - **Lifetime** lasts 0.05s
>           - **CollideExtraPierceReduction (Bfb)** bloon Tag Bfb · extra Amount 4
>           - **CollideExtraPierceReduction (Ddt)** bloon Tag Ddt · extra Amount 4
>           - **RemoveBloonModifiers** cleanse Camo yes
>   - **AddAttackTowerMutator** lasts -1s
>     - **Attack (TrueArcaneBlastV3)** camo ✗ · range 65 · attack Through Walls yes
>       - **Weapon (Right)** cooldown 2s
>         - **SingleEmmisionTowardsTarget** offset 60
>         - **Projectile** pierce 15
>           - **Damage** damage 80
>           - **Travel** speed 200 · lasts 1.6s
>           - **Seeking** distance ∞ · track New Targets yes · max Seek Angle 180 · turn Rate 620
>       - **Weapon (Left)** cooldown 2s
>         - **SingleEmmisionTowardsTarget** offset -60
>         - **Projectile** pierce 15
>           - **Damage** damage 80
>           - **Travel** speed 200 · lasts 1.6s
>           - **Seeking** distance ∞ · track New Targets yes · max Seek Angle 180 · turn Rate 620
>       - **Weapon (Right (1))** cooldown 2s
>         - **SingleEmmisionTowardsTarget** offset 100
>         - **Projectile** pierce 15
>           - **Damage** damage 80
>           - **Travel** speed 200 · lasts 1.6s
>           - **Seeking** distance ∞ · track New Targets yes · max Seek Angle 180 · turn Rate 620
>       - **Weapon (Left (1))** cooldown 2s
>         - **SingleEmmisionTowardsTarget** offset -100
>         - **Projectile** pierce 15
>           - **Damage** damage 80
>           - **Travel** speed 200 · lasts 1.6s
>           - **Seeking** distance ∞ · track New Targets yes · max Seek Angle 180 · turn Rate 620
>       - **Weapon (Right (2))** cooldown 2s
>         - **SingleEmmisionTowardsTarget** offset 140
>         - **Projectile** pierce 15
>           - **Damage** damage 80
>           - **Travel** speed 200 · lasts 1.6s
>           - **Seeking** distance ∞ · track New Targets yes · max Seek Angle 180 · turn Rate 620
>       - **Weapon (Left (2))** cooldown 2s
>         - **SingleEmmisionTowardsTarget** offset -140
>         - **Projectile** pierce 15
>           - **Damage** damage 80
>           - **Travel** speed 200 · lasts 1.6s
>           - **Seeking** distance ∞ · track New Targets yes · max Seek Angle 180 · turn Rate 620
>   - **PierceTowerMutator** pierce 10 · lasts -1s
>   - **ProjectileSizeTowerMutator** size Modifier 0.45 · asset Size Modifier 0.225 · lasts -1s
>     - **CheckTempleUnderLevel** temple Type TrueTemple
>   - **AddAttackTowerMutator** lasts -1s
>     - **Attack (TrueAvatarSpawner)** camo ✓ · range 65 · attack Through Walls yes
>       - **Weapon** cooldown 30s
>         - **Projectile** pierce 1
>           - **CreateTower** position At Target yes · use Parent Target Priority yes
>             - **Tower (TrueSunAvatarMini)** tower TrueSunAvatarMini
>           - **Lifetime** lasts 0.05s
>         - **WeaponRateMin** min 30
>       - **RandomPosition** min Distance 12 · max Distance 65 · target Radius 6 · point Distance 2 · dont Use Tower Position yes · area Type Land · use Inverted yes
>   - **RangeTowerMutator** range Increase 5 · lasts -1s
>   - **AddBehaviorToTowerMutator** lasts -1s
>     - **CheckTempleUnderLevel** temple Type TrueTemple
>     - **PerRoundCashBonusTower** cash Per Round 500 · lasts 1s · distribute Cash yes
>   - **AddBehaviorToTowerMutator (15001)** lasts -1s
>     - **BonusCashZone** multiplier 1.5 · stack Name TrueTempleBonusCash · group Name Temple · stack Limit 1
>   - **AddBehaviorToTowerMutator (15001_EndOfRoundCash)** lasts -1s
>     - **CheckTempleUnderLevel** temple Type TrueTemple
>     - **PerRoundCashBonusTower** cash Per Round 2000 · lasts 1s · distribute Cash yes
>   - **AddBehaviorToTowerMutator** lasts -1s
>     - **Attack speed buff** multiplier 0.9
>   - **AddBehaviorToTowerMutator** lasts -1s
>     - **CheckTempleUnderLevel** temple Type TrueTemple
>     - **Discount** max Stack Size 1 · discount Multiplier 0.1 · stack Limit 1 · stack Name TrueTempleDiscountZoneMinor
>   - **AddBehaviorToTowerMutator (30001_PierceZone)** lasts -1s
>     - **Pierce buff** pierce 3
>   - **AddBehaviorToTowerMutator (30001)** lasts -1s
>     - **Range buff** multiplier 0.2
>   - **AddBehaviorToTowerMutator** lasts -1s
>     - **Damage buff** increase 1
>   - **AddBehaviorToTowerMutator (40001)** lasts -1s
>     - **Attack speed buff** multiplier 0.9
>   - **AddBehaviorToTowerMutator (40001_EndOfRoundCash)** lasts -1s
>     - **PerRoundCashBonusTower** cash Per Round 5000 · lasts 1s · distribute Cash yes
>   - **AddBehaviorToTowerMutator** lasts -1s
>     - **Discount** max Stack Size 1 · discount Multiplier 0.2 · stack Limit 1 · stack Name TrueTempleDiscountZoneMajor
>   - **AddBehaviorToTowerMutator** lasts -1s
>     - **Damage buff** increase 1
%% col-end %%

## Path 2

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 1 · Super Range**
**$1,500** · E $1,275 · H $1,620 · I $1,800
Total $4,000 · XP to unlock 300
*Super Monkeys need Super Range.*
%% col-break:68 %%
**Changes** (010)
- **Tower**: range 50 → range 60
- **Attack › Weapon › Projectile**: pierce 1 → pierce 2
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 2 · Epic Range**
**$1,900** · E $1,615 · H $2,050 · I $2,280
Total $5,900 · XP to unlock 1,300
*Why settle for super when you can have EPIC?*
%% col-break:68 %%
**Changes** (020)
- **Tower**: range 60 → range 72
- **Attack › Weapon › Projectile**: pierce 2 → pierce 4
- **Attack › Weapon › Projectile › Travel**: speed 250 → speed 350
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 3 · Robo Monkey**
**$7,500** · E $6,375 · H $8,100 · I $9,000
Total $13,400 · XP to unlock 6,000
*Half Super Monkey, half killer robot of death. Shoots from 2 guns at once and can crit!*
%% col-break:68 %%
**Changes** (030)
- **Attack › Weapon › Projectile**: pierce 4 → pierce 5
- new **Attack › Weapon › CritMultiplier**: damage 10 · lower 15 · upper 20
- new **Attack (OffHandAttack)**: camo ✗
- new **Attack (OffHandAttack) › Weapon**: cooldown 0.045s
- new **Attack (OffHandAttack) › Weapon › RandomArcEmission**: count 1 · random Angle 8 · start Offset 1
- new **Attack (OffHandAttack) › Weapon › Projectile**: pierce 5
- new **Attack (OffHandAttack) › Weapon › Projectile › Travel**: speed 350 · lasts 0.6s
- new **Attack (OffHandAttack) › Weapon › Projectile › Damage**: damage 1 · can't damage Lead, Frozen
- new **Attack (OffHandAttack) › Weapon › CritMultiplier**: damage 10 · lower 15 · upper 20

> [!abstract]- Full stats at 030
> - **Tower** range 72
> - **Attack** camo ✗
>   - **Weapon** cooldown 0.045s
>     - **RandomArcEmission** count 1 · random Angle 8 · start Offset 1
>     - **Projectile** pierce 5
>       - **Travel** speed 350 · lasts 0.6s
>       - **Damage** damage 1 · can't damage Lead, Frozen
>     - **CritMultiplier** damage 10 · lower 15 · upper 20
> - **Attack (OffHandAttack)** camo ✗
>   - **Weapon** cooldown 0.045s
>     - **RandomArcEmission** count 1 · random Angle 8 · start Offset 1
>     - **Projectile** pierce 5
>       - **Travel** speed 350 · lasts 0.6s
>       - **Damage** damage 1 · can't damage Lead, Frozen
>     - **CritMultiplier** damage 10 · lower 15 · upper 20
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 4 · Tech Terror**
**$25,000** · E $21,250 · H $27,000 · I $30,000
Total $38,400 · XP to unlock 35,000
*Annihilation ability: Destroys most Bloons completely and utterly within blast radius.*
%% col-break:68 %%
**Changes** (040)
- **Attack › Weapon › Projectile**: pierce 5 → pierce 7
- **Attack › Weapon › Projectile › Damage**: can't damage Lead, Frozen → can't damage Purple
- **Attack (OffHandAttack) › Weapon › Projectile**: pierce 5 → pierce 7
- **Attack (OffHandAttack) › Weapon › Projectile › Damage**: can't damage Lead, Frozen → can't damage Purple
- new **Ability (Tech Terror)**: cooldown 45s
- new **Ability (Tech Terror) › Activates attack › Attack (TechTerror)**: camo ✗ · attack Through Walls yes
- new **Ability (Tech Terror) › Activates attack › Attack (TechTerror) › Weapon**: cooldown 99999s
- new **Ability (Tech Terror) › Activates attack › Attack (TechTerror) › Weapon › Projectile**: pierce 2000
- new **Ability (Tech Terror) › Activates attack › Attack (TechTerror) › Weapon › Projectile › Damage**: damage 2600
- new **Ability (Tech Terror) › Activates attack › Attack (TechTerror) › Weapon › Projectile › Lifetime**: lasts 0.05s
- new **Ability (Tech Terror) › Activates attack › Attack (TechTerror) › Weapon › Projectile › DistributeToChildrenBloonModifier**: bloon Tag Moabs · bloon Tags Moabs
- new **Ability (Tech Terror) › Activates attack › Attack (TechTerror) › Weapon › CritMultiplier**: damage 3900 · lower 3 · upper 3

> [!abstract]- Full stats at 040
> - **Tower** range 72
> - **Attack** camo ✗
>   - **Weapon** cooldown 0.045s
>     - **RandomArcEmission** count 1 · random Angle 8 · start Offset 1
>     - **Projectile** pierce 7
>       - **Travel** speed 350 · lasts 0.6s
>       - **Damage** damage 1 · can't damage Purple
>     - **CritMultiplier** damage 10 · lower 15 · upper 20
> - **Attack (OffHandAttack)** camo ✗
>   - **Weapon** cooldown 0.045s
>     - **RandomArcEmission** count 1 · random Angle 8 · start Offset 1
>     - **Projectile** pierce 7
>       - **Travel** speed 350 · lasts 0.6s
>       - **Damage** damage 1 · can't damage Purple
>     - **CritMultiplier** damage 10 · lower 15 · upper 20
> - **Ability (Tech Terror)** cooldown 45s
>     - **Attack (TechTerror)** camo ✗ · attack Through Walls yes
>       - **Weapon** cooldown 99999s
>         - **Projectile** pierce 2000
>           - **Damage** damage 2600
>           - **Lifetime** lasts 0.05s
>           - **DistributeToChildrenBloonModifier** bloon Tag Moabs · bloon Tags Moabs
>         - **CritMultiplier** damage 3900 · lower 3 · upper 3
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 5 · The Anti-Bloon**
**$70,000** · E $59,500 · H $75,600 · I $84,000
Total $108,400 · XP to unlock 85,000
*<Program Directive> <Eradicate Bloons> <INITIATE>*
%% col-break:68 %%
**Changes** (050)
- **Tower**: range 72 → range 82
- **Attack › Weapon › Projectile**: pierce 7 → pierce 12
- **Attack › Weapon › Projectile › Damage**: damage 1 → damage 5 · ~~can't damage Purple~~
- **Attack › Weapon › CritMultiplier**: damage 10 → damage 50 · lower 15 → lower 13 · upper 20 → upper 17
- **Attack (OffHandAttack) › Weapon › Projectile**: pierce 7 → pierce 12
- **Attack (OffHandAttack) › Weapon › Projectile › Damage**: damage 1 → damage 5 · ~~can't damage Purple~~
- **Attack (OffHandAttack) › Weapon › CritMultiplier**: damage 10 → damage 50 · lower 15 → lower 13 · upper 20 → upper 17
- new **Ability (The Anti-Bloon)**: cooldown 30s
- new **Ability (The Anti-Bloon) › Activates attack › Attack (TechTerror)**: camo ✗ · attack Through Walls yes
- new **Ability (The Anti-Bloon) › Activates attack › Attack (TechTerror) › Weapon**: cooldown 99999s
- new **Ability (The Anti-Bloon) › Activates attack › Attack (TechTerror) › Weapon › Projectile**: pierce 2000
- new **Ability (The Anti-Bloon) › Activates attack › Attack (TechTerror) › Weapon › Projectile › Damage**: damage 10400
- new **Ability (The Anti-Bloon) › Activates attack › Attack (TechTerror) › Weapon › Projectile › Lifetime**: lasts 0.05s
- new **Ability (The Anti-Bloon) › Activates attack › Attack (TechTerror) › Weapon › Projectile › DistributeToChildrenBloonModifier**: bloon Tag Moabs · bloon Tags Moabs
- new **Ability (The Anti-Bloon) › Activates attack › Attack (TechTerror) › Weapon › CritMultiplier**: damage 15600 · lower 3 · upper 3
- removed **Ability (Tech Terror)**
- removed **Ability (Tech Terror) › Activates attack › Attack (TechTerror)**
- removed **Ability (Tech Terror) › Activates attack › Attack (TechTerror) › Weapon**
- removed **Ability (Tech Terror) › Activates attack › Attack (TechTerror) › Weapon › Projectile**
- removed **Ability (Tech Terror) › Activates attack › Attack (TechTerror) › Weapon › Projectile › Damage**
- removed **Ability (Tech Terror) › Activates attack › Attack (TechTerror) › Weapon › Projectile › Lifetime**
- removed **Ability (Tech Terror) › Activates attack › Attack (TechTerror) › Weapon › Projectile › DistributeToChildrenBloonModifier**
- removed **Ability (Tech Terror) › Activates attack › Attack (TechTerror) › Weapon › CritMultiplier**

> [!abstract]- Full stats at 050
> - **Tower** range 82
> - **Attack** camo ✗
>   - **Weapon** cooldown 0.045s
>     - **RandomArcEmission** count 1 · random Angle 8 · start Offset 1
>     - **Projectile** pierce 12
>       - **Travel** speed 350 · lasts 0.6s
>       - **Damage** damage 5
>     - **CritMultiplier** damage 50 · lower 13 · upper 17
> - **Attack (OffHandAttack)** camo ✗
>   - **Weapon** cooldown 0.045s
>     - **RandomArcEmission** count 1 · random Angle 8 · start Offset 1
>     - **Projectile** pierce 12
>       - **Travel** speed 350 · lasts 0.6s
>       - **Damage** damage 5
>     - **CritMultiplier** damage 50 · lower 13 · upper 17
> - **Ability (The Anti-Bloon)** cooldown 30s
>     - **Attack (TechTerror)** camo ✗ · attack Through Walls yes
>       - **Weapon** cooldown 99999s
>         - **Projectile** pierce 2000
>           - **Damage** damage 10400
>           - **Lifetime** lasts 0.05s
>           - **DistributeToChildrenBloonModifier** bloon Tag Moabs · bloon Tags Moabs
>         - **CritMultiplier** damage 15600 · lower 3 · upper 3
%% col-end %%

## Path 3

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 1 · Knockback**
**$3,000** · E $2,550 · H $3,240 · I $3,600
Total $5,500 · XP to unlock 550
*Bloons get pushed backwards or slowed after each hit.*
%% col-break:68 %%
**Changes** (001)
- new **Attack › Weapon › Projectile › Knockback**: moab Multiplier 0.3 · lasts 0.5s
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 2 · Ultravision**
**$1,200** · E $1,020 · H $1,295 · I $1,440
Total $6,700 · XP to unlock 2,000
*Enables Super Monkey to shoot slightly further, see and do more damage to Camo Bloons.*
%% col-break:68 %%
**Changes** (002)
- **Tower**: range 50 → range 53
- new **OverrideCamoDetection**: detect Camo yes
- **Attack**: camo ✗ → camo ✓
- **Attack › Weapon › Projectile › Bonus damage (Camo)**: +1 damage vs Camo
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 3 · Dark Knight**
**$5,600** · E $4,760 · H $6,050 · I $6,720
Total $12,300 · XP to unlock 6,500
*Dark blades increase knockback and pierce and deal extra damage to MOAB-class Bloons. Gains Darkshift ability to shift to a nearby location.*
%% col-break:68 %%
**Changes** (003)
- **Attack › Weapon › Projectile**: pierce 1 → pierce 4
- new **Attack › Weapon › Projectile › Bonus damage (Moabs)**: +2 damage vs Moabs
- new **Ability (Darkshift)**: cooldown 20s
- new **Ability (Darkshift) › Darkshift**: restrict To Tower Radius yes · placement Zone Asset Radius 40 · tower Spawn Delay 0.25

> [!abstract]- Full stats at 003
> - **Tower** range 53
> - **OverrideCamoDetection** detect Camo yes
> - **Attack** camo ✓
>   - **Weapon** cooldown 0.045s
>     - **RandomArcEmission** count 1 · random Angle 8 · start Offset 1
>     - **Projectile** pierce 4
>       - **Travel** speed 250 · lasts 0.6s
>       - **Damage** damage 1 · can't damage Lead, Frozen
>       - **Bonus damage (Moabs)** +2 damage vs Moabs
>       - **Knockback** moab Multiplier 0.3 · lasts 0.5s
>       - **Bonus damage (Camo)** +1 damage vs Camo
> - **Ability (Darkshift)** cooldown 20s
>   - **Darkshift** restrict To Tower Radius yes · placement Zone Asset Radius 40 · tower Spawn Delay 0.25
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 4 · Dark Champion**
**$55,555** · E $47,225 · H $60,000 · I $66,665
Total $67,855 · XP to unlock 47,500
*Champion's dark blades excel at puncturing and ruining all Bloon types. Darkshift ability extends mapwide.*
%% col-break:68 %%
**Changes** (004)
- **Tower**: range 53 → range 57
- **Attack › Weapon**: cooldown 0.045s → cooldown 0.0225s
- new **Attack › Weapon › Emission**: projectile Count 1 · rotate Projectile With Tower yes · spread Projectiles Across Markers yes
- **Attack › Weapon › Projectile**: pierce 4 → pierce 8
- **Attack › Weapon › Projectile › Damage**: damage 1 → damage 2 · ~~can't damage Lead, Frozen~~
- **Attack › Weapon › Projectile › Bonus damage (Moabs)**: +2 damage vs Moabs → +3 damage vs Moabs
- new **Attack › Weapon › Projectile › Bonus damage (Ceramic)**: +2 damage vs Ceramic
- **Attack › Weapon › Projectile › Bonus damage (Camo)**: +1 damage vs Camo → +2 damage vs Camo
- new **Attack › Weapon › Projectile › Bounces to new target**: distance 57 · max Bounces 8 · delay 0.1
- new **Ability (ChampionDarkshift)**: cooldown 20s
- new **Ability (ChampionDarkshift) › Darkshift**: tower Spawn Delay 0.25
- removed **Attack › Weapon › RandomArcEmission**
- removed **Ability (Darkshift)**
- removed **Ability (Darkshift) › Darkshift**

> [!abstract]- Full stats at 004
> - **Tower** range 57
> - **OverrideCamoDetection** detect Camo yes
> - **Attack** camo ✓
>   - **Weapon** cooldown 0.0225s
>     - **Emission** projectile Count 1 · rotate Projectile With Tower yes · spread Projectiles Across Markers yes
>     - **Projectile** pierce 8
>       - **Travel** speed 250 · lasts 0.6s
>       - **Damage** damage 2
>       - **Bonus damage (Moabs)** +3 damage vs Moabs
>       - **Knockback** moab Multiplier 0.3 · lasts 0.5s
>       - **Bonus damage (Ceramic)** +2 damage vs Ceramic
>       - **Bonus damage (Camo)** +2 damage vs Camo
>       - **Bounces to new target** distance 57 · max Bounces 8 · delay 0.1
> - **Ability (ChampionDarkshift)** cooldown 20s
>   - **Darkshift** tower Spawn Delay 0.25
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 5 · Legend of the Night**
**$165,650** · E $140,805 · H $178,900 · I $198,780
Total $233,505 · XP to unlock 100,000
*We turn to him, when all hope is lost...*
%% col-break:68 %%
**Changes** (005)
- **Attack › Weapon › Projectile**: pierce 8 → pierce 16
- **Attack › Weapon › Projectile › Damage**: damage 2 → damage 10
- **Attack › Weapon › Projectile › Bonus damage (Moabs)**: +3 damage vs Moabs → +25 damage vs Moabs
- **Attack › Weapon › Projectile › Bonus damage (Ceramic)**: +2 damage vs Ceramic → +4 damage vs Ceramic
- **Attack › Weapon › Projectile › Bonus damage (Camo)**: +2 damage vs Camo → +4 damage vs Camo
- **Attack › Weapon › Projectile › Bounces to new target**: max Bounces 8 → max Bounces 16
- new **Ability (Legend of the Night)**: activate On Pre Leak yes · cooldown 180s
- new **Ability (Legend of the Night) › Immunity**: lasts 8s

> [!abstract]- Full stats at 005
> - **Tower** range 57
> - **OverrideCamoDetection** detect Camo yes
> - **Attack** camo ✓
>   - **Weapon** cooldown 0.0225s
>     - **Emission** projectile Count 1 · rotate Projectile With Tower yes · spread Projectiles Across Markers yes
>     - **Projectile** pierce 16
>       - **Travel** speed 250 · lasts 0.6s
>       - **Damage** damage 10
>       - **Bonus damage (Moabs)** +25 damage vs Moabs
>       - **Knockback** moab Multiplier 0.3 · lasts 0.5s
>       - **Bonus damage (Ceramic)** +4 damage vs Ceramic
>       - **Bonus damage (Camo)** +4 damage vs Camo
>       - **Bounces to new target** distance 57 · max Bounces 16 · delay 0.1
> - **Ability (Legend of the Night)** activate On Pre Leak yes · cooldown 180s
>   - **Immunity** lasts 8s
> - **Ability (ChampionDarkshift)** cooldown 20s
>   - **Darkshift** tower Spawn Delay 0.25
%% col-end %%
