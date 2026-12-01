---
tags:
  - btd6/hero
cost: 875
cost_hard: 945
xp_scale: 1.425
range: 60
damage: 3
pierce: 3
cooldown: 1
camo: false
role: "Tinkerer"
---

# Rosalia

[[Bloons TD 6]] › [[Heroes]] · **Tinkerer** · game data v57.4

> [!summary] At a glance
> *Rosalia can reposition in a moment with her jet pack and brings the firepower with her laser, grenade launcher and missiles.*
> **Cost** **$875** · E $745 · H $945 · I $1,050 · **XP to level 20** 304,329 (×1.425 of Quincy, [[Costs and XP#Hero XP|hero XP]])
> **Placed on** land · **Range** 60 · **Damage** 3 · **Pierce** 3 · **Cooldown** 1s · **Camo** ✗

%% col-start %%
%% col-break:50,b:blue-soft,sb:1,bc:blue %%
**Level 1 stats**
- **Tower** range 60
- **AttackAirUnit** camo ✗ · range 40
  - **Weapon** cooldown 1s
    - **Projectile (EnergyProjectile)** pierce 3
      - **Damage** damage 3 · can't damage Lead, Purple
      - **Travel** speed 300 · lasts 0.35s
    - **AnimateAirUnitOnFire** animation State 4
- **AirUnit** is Air Unit Selectable yes · selectable Radius 6 · blocks Placement yes · blocking Radius 6
  - **RosaliaMovement** max Speed 84 · rotation Speed 0.5 · movement Force Start 375 · movement Force End 165 · movement Force End Squared 27225 · brake Force 95 · min Velocity Cap Scale 0.01 · tilt Angle 24 · pursuit Distance 38 · grouping Offset 24 · jump Up Time 1 · jump Up Time Frames 60 · jump Down Time 1 · jump Down Time Frames 60 · jump Up Animation State 1 · jump Relocate Animation State 2 · jump Down Animation State 3 · jump Blocker Radius 6 · jump Speed Scale 1.5 · no Target Slowdown Distance 30 · no Target Velocity Scale 0.97
- **Attack (RosaliaMoverAttack)** camo ✓ · attack Through Walls yes
  - **RandomPosition** min Distance 4 · max Distance 60 · target Radius 4 · point Distance 4 · dont Use Tower Position yes · area Type Land · use Inverted yes · ideal Distance Within Track 24
%% col-break:50,b:green-soft,sb:1,bc:green %%
**Levels**

| Lvl | XP | What it adds |
|---|---|---|
| 1 | 0 | Rosalia jets around her workshop equipped with a powerful laser. |
| 2 | 257 | Grenade attack unlocked! Switch between weapons to deal with all sorts of Bloons. |
| 3 | 913 | Scatter Missile ability: Rosalia's Workshop launches a missile that rains destruction from above. |
| 4 | 2,338 | Adrenaline Rush. Rosalia attacks faster the more Bloons are nearby! |
| 5 | 4,989 | Rosalia’s attacks are improved, grenades can bounce multiple times, and weapons fire an enhanced shot every 10th attack. |
| 6 | 9,663 | Aircraft Efficiency. Monkey Aces and Heli Pilots placed near the workshop have all upgrade costs reduced. |
| 7 | 17,045 | Upgraded Jet pack! Rosalia hovers above the battlefield. Flight Boost ability: for a short time all nearby aircraft fly faster & Rosalia pursues Bloons over the whole map, using both weapons! |
| 8 | 28,901 | Grenades deal more damage, and Laser deals much more damage to MOAB-Class Bloons. |
| 9 | 42,268 | Scatter Missile releases more mini-missiles when used. |
| 10 | 61,677 | Kinetic Charge ability: Charge attaches to a Bloon, harnessing energy when the target takes damage. Then releases accumulated energy in a huge detonation. |
| 11 | 85,019 | Adrenaline Rush. Maximum attack rate boost increased. |
| 12 | 105,539 | Grenades become much bouncier and Laser deals more damage! |
| 13 | 129,265 | Rosalia’s attacks are improved with Bouncy Grenades now also creating cluster explosions, Lasers upgrading to Plasma, and even stronger enhanced 10th attacks. |
| 14 | 150,555 | Scatter Missile deals more damage, especially to MOABs! |
| 15 | 173,897 | Laser attack deals much more damage to MOAB-Class Bloons, and Grenades deal more to Ceramic Bloons. |
| 16 | 199,291 | Kinetic Charge and Scatter Missile cooldowns reduced. |
| 17 | 226,737 | Adrenaline Rush. Maximum attack rate boost increased. |
| 18 | 256,235 | Flight Boost cooldown greatly reduced. |
| 19 | 279,705 | Rosalia’s attacks are improved, Grenades have larger clusters and Laser deals even more damage to MOAB-Class Bloons. |
| 20 | 304,329 | Guardian Automaton: The Anti-Bloon’s upgrade cost is reduced by 30%. Scatter Missile now fires triple the missiles, and Kinetic Charge damage is greatly increased. |
%% col-end %%

## Level by level

Each level compared to the one before. XP in the table is the total from level 1, before Monkey Knowledge.

### Level 2
*Grenade attack unlocked! Switch between weapons to deal with all sorts of Bloons.*

- **AttackAirUnit › Weapon › AnimateAirUnitOnFire**: animation State 4 → animation State -1
- new **AttackAirUnit › Weapon › SwapProjectile**: projectile AAnimation 4 · projectile BAnimation 4 · emit Both Animation 4 · eject XFor A -1.8 · eject YFor A 11.38 · eject ZFor A 10 · eject XFor B 1.8 · eject YFor B 11.38 · eject ZFor B 10 · swap To BAnimation State 10 · swap To AAnimation State 11
- new **AttackAirUnit › Weapon › SwapProjectile › Projectile (EnergyProjectile)**: pierce 3
- new **AttackAirUnit › Weapon › SwapProjectile › Projectile (EnergyProjectile) › Damage**: damage 3 · can't damage Lead, Purple
- new **AttackAirUnit › Weapon › SwapProjectile › Projectile (EnergyProjectile) › Travel**: speed 300 · lasts 0.35s
- new **AttackAirUnit › Weapon › SwapProjectile › Projectile (GrenadeProjectile)**: max pierce 1 · pierce 1
- new **AttackAirUnit › Weapon › SwapProjectile › Projectile (GrenadeProjectile) › Travel**: speed 300 · lasts 0.35s
- new **AttackAirUnit › Weapon › SwapProjectile › Projectile (GrenadeProjectile) › On hit › Projectile (Explosion)**: pierce 10 · can Collision Be Blocked By Map Los yes
- new **AttackAirUnit › Weapon › SwapProjectile › Projectile (GrenadeProjectile) › On hit › Projectile (Explosion) › Damage**: damage 2 · can't damage Black
- new **AttackAirUnit › Weapon › SwapProjectile › Projectile (GrenadeProjectile) › On hit › Projectile (Explosion) › Lifetime**: rounds 1 · lasts 0.1s
- new **AttackAirUnit › Weapon › SwapProjectile › Projectile (GrenadeProjectile) › On hit › Projectile (Explosion) › Bonus damage (Ceramic)**: +1 damage vs Ceramic

### Level 3
*Scatter Missile ability: Rosalia's Workshop launches a missile that rains destruction from above.*

- new **Ability (Scatter Missile)**: cooldown 45s
- new **Ability (Scatter Missile) › Activates attack › Attack**: camo ✗ · range ∞ · attack Through Walls yes
- new **Ability (Scatter Missile) › Activates attack › Attack › Weapon**: cooldown 99999s
- new **Ability (Scatter Missile) › Activates attack › Attack › Weapon › Projectile (OriginProjectile)**: max pierce 1 · pierce 1
- new **Ability (Scatter Missile) › Activates attack › Attack › Weapon › Projectile (OriginProjectile) › Instant**: ignore Target Z yes
- new **Ability (Scatter Missile) › Activates attack › Attack › Weapon › Projectile (OriginProjectile) › Lifetime**: rounds ∞ · lasts 5.7s
- new **Ability (Scatter Missile) › Activates attack › Attack › Weapon › Projectile (OriginProjectile) › CreateProjectilesInArea**: range 35 · delay Before Effect Frames -18 · initial Delay Frames 24 · max Projectile Count 20
- new **Ability (Scatter Missile) › Activates attack › Attack › Weapon › Projectile (OriginProjectile) › CreateProjectilesInArea › Projectile (ScatterExplosion)**: pierce 30
- new **Ability (Scatter Missile) › Activates attack › Attack › Weapon › Projectile (OriginProjectile) › CreateProjectilesInArea › Projectile (ScatterExplosion) › FilterBloonIfDamageType**: if Cant Hit Bloon Properties 2
- new **Ability (Scatter Missile) › Activates attack › Attack › Weapon › Projectile (OriginProjectile) › CreateProjectilesInArea › Projectile (ScatterExplosion) › Damage**: damage 5 · can't damage Black
- new **Ability (Scatter Missile) › Activates attack › Attack › Weapon › Projectile (OriginProjectile) › CreateProjectilesInArea › Projectile (ScatterExplosion) › Lifetime**: rounds 1 · lasts 0.1s
- new **Ability (Scatter Missile) › Activates attack › Attack › Weapon › Projectile (OriginProjectile) › CreateProjectilesInArea › Projectile (ScatterExplosion) › Filter › FilterBloonIfDamageType**: if Cant Hit Bloon Properties 2
- new **Ability (Scatter Missile) › Activates attack › Attack › Weapon › Projectile (OriginProjectile) › CreateProjectilesInArea › Projectile (ScatterExplosion) › Slow**: layers ∞ · lasts 1s
- new **Ability (Scatter Missile) › Activates attack › Attack › Weapon › Projectile (OriginProjectile) › CreateProjectilesInArea › Projectile (ScatterExplosion) › SlowModifierForTag**: tag Moabs · slow Id Stun:Weak · prevent Mutation yes
- new **Ability (Scatter Missile) › Activates attack › Attack › Weapon › AnimateAirUnitOnFire**: animation State 8

### Level 4
*Adrenaline Rush. Rosalia attacks faster the more Bloons are nearby!*

- new **AttackAirUnit › Weapon › BloonsInRangeAttackSpeed**: rate Increase Per Stack 0.01 · bloons Per Stack 2 · max Stacks 25

### Level 5
*Rosalia’s attacks are improved, grenades can bounce multiple times, and weapons fire an enhanced shot every 10th attack.*

- **AttackAirUnit › Weapon › Projectile (EnergyProjectile)**: pierce 3 → pierce 6
- **AttackAirUnit › Weapon › Projectile (EnergyProjectile) › Damage**: damage 3 → damage 5
- **AttackAirUnit › Weapon › SwapProjectile › Projectile (EnergyProjectile)**: pierce 3 → pierce 6
- **AttackAirUnit › Weapon › SwapProjectile › Projectile (EnergyProjectile) › Damage**: damage 3 → damage 5
- **AttackAirUnit › Weapon › SwapProjectile › Projectile (GrenadeProjectile)**: max pierce 1 → max pierce 3 · pierce 1 → pierce 3
- new **AttackAirUnit › Weapon › SwapProjectile › Projectile (GrenadeProjectile) › Bounces to new target**: distance 52.5 · min Distance 20 · max Bounces ∞ · expire If No Target Found yes
- new **AttackAirUnit › Weapon › SwapProjectile › Projectile (GrenadeProjectile) › IgnoreCollisionAfterCollide**: time After Collide 0.06
- new **AttackAirUnit › Weapon › DuplicateProjectilePerEmit**: for Projectile Count 10 · additional Projectiles 2 · angle Offset 45 · animation State 6 · animation State Before Changed Projectile 5 · effect Marker X 1.8 · effect Marker Y 6.75 · effect Marker Z 7.44
- new **AttackAirUnit › Weapon › DuplicateProjectilePerEmit › Projectile (GrenadeProjectile)**: max pierce 3 · pierce 3
- new **AttackAirUnit › Weapon › DuplicateProjectilePerEmit › Projectile (GrenadeProjectile) › Travel**: speed 300 · lasts 0.35s
- new **AttackAirUnit › Weapon › DuplicateProjectilePerEmit › Projectile (GrenadeProjectile) › On hit › Projectile (Explosion)**: pierce 10 · can Collision Be Blocked By Map Los yes
- new **AttackAirUnit › Weapon › DuplicateProjectilePerEmit › Projectile (GrenadeProjectile) › On hit › Projectile (Explosion) › Damage**: damage 2 · can't damage Black
- new **AttackAirUnit › Weapon › DuplicateProjectilePerEmit › Projectile (GrenadeProjectile) › On hit › Projectile (Explosion) › Lifetime**: rounds 1 · lasts 0.1s
- new **AttackAirUnit › Weapon › DuplicateProjectilePerEmit › Projectile (GrenadeProjectile) › On hit › Projectile (Explosion) › Bonus damage (Ceramic)**: +1 damage vs Ceramic
- new **AttackAirUnit › Weapon › DuplicateProjectilePerEmit › Projectile (GrenadeProjectile) › Bounces to new target**: distance 52.5 · min Distance 20 · max Bounces ∞ · expire If No Target Found yes
- new **AttackAirUnit › Weapon › DuplicateProjectilePerEmit › Projectile (GrenadeProjectile) › IgnoreCollisionAfterCollide**: time After Collide 0.06
- new **AttackAirUnit › Weapon › ChangeProjectilePerEmit**: for Projectile Count 10 · animation State 6 · animation State Before Changed Projectile 5 · effect Marker X -1.8 · effect Marker Y 6.75 · effect Marker Z 7.44
- new **AttackAirUnit › Weapon › ChangeProjectilePerEmit › Projectile (EnergyProjectile)**: pierce 6
- new **AttackAirUnit › Weapon › ChangeProjectilePerEmit › Projectile (EnergyProjectile) › Damage**: damage 5 · can't damage Lead, Purple
- new **AttackAirUnit › Weapon › ChangeProjectilePerEmit › Projectile (EnergyProjectile) › Travel**: speed 300 · lasts 0.35s
- new **AttackAirUnit › Weapon › ChangeProjectilePerEmit › Projectile (PalmBlastProjectile)**: pierce 12
- new **AttackAirUnit › Weapon › ChangeProjectilePerEmit › Projectile (PalmBlastProjectile) › Damage**: damage 25 · can't damage Purple
- new **AttackAirUnit › Weapon › ChangeProjectilePerEmit › Projectile (PalmBlastProjectile) › Travel**: speed 100 · lasts 1.05s
- new **AttackAirUnit › Weapon › ChangeProjectilePerEmit › Projectile (PalmBlastProjectile) › Applies to bloon**: layers ∞ · lasts 9s · cascade Mutators yes
- new **AttackAirUnit › Weapon › ChangeProjectilePerEmit › Projectile (PalmBlastProjectile) › Applies to bloon › Damage over time**: damage 3 · can't damage Purple · every 0.95
- new **AttackAirUnit › Weapon › ChangeProjectilePerEmit › Projectile (PalmBlastProjectile) › DamageModifierForBloonState**: bloon State LaserShock1 · bloon States LaserShock1 · damage Multiplier 1 · damage Additive 25
- new **AttackAirUnit › Weapon › ChangeProjectilePerEmit › Projectile (PalmBlastProjectile) › Knockback**: moab Multiplier 5 · lasts 0.5s

### Level 6
*Aircraft Efficiency. Monkey Aces and Heli Pilots placed near the workshop have all upgrade costs reduced.*

- new **Discount**: max Stack Size 1 · discount Multiplier 0.1 · stack Limit 1 · stack Name RosaliaAircraftEffenciency · tower Base Ids MonkeyAce,HeliPilot · tower Base Id List MonkeyAce, HeliPilot

### Level 7
*Upgraded Jet pack! Rosalia hovers above the battlefield. Flight Boost ability: for a short time all nearby aircraft fly faster & Rosalia pursues Bloons over the whole map, using both weapons!*

- new **Ability (Flight Boost)**: cooldown 45s
- new **Ability (Flight Boost) › FlightBoostAbility**: lasts 20s · move Speed Multiplier 1.3 · animation State On End 11
- **AirUnit**: ~~blocks Placement yes~~ · ~~blocking Radius 6~~
- **AirUnit › RosaliaMovement**: jump Up Time 1 → jump Up Time 0.1 · jump Up Time Frames 60 → jump Up Time Frames 6 · jump Down Time 1 → jump Down Time 0.34 · jump Down Time Frames 60 → jump Down Time Frames 20 · ~~jump Blocker Radius 6~~

### Level 8
*Grenades deal more damage, and Laser deals much more damage to MOAB-Class Bloons.*

- new **AttackAirUnit › Weapon › Projectile (EnergyProjectile) › Bonus damage (Moabs)**: +5 damage vs Moabs
- new **AttackAirUnit › Weapon › SwapProjectile › Projectile (EnergyProjectile) › Bonus damage (Moabs)**: +5 damage vs Moabs
- **AttackAirUnit › Weapon › SwapProjectile › Projectile (GrenadeProjectile) › On hit › Projectile (Explosion) › Damage**: damage 2 → damage 3
- **AttackAirUnit › Weapon › DuplicateProjectilePerEmit › Projectile (GrenadeProjectile) › On hit › Projectile (Explosion) › Damage**: damage 2 → damage 3
- new **AttackAirUnit › Weapon › ChangeProjectilePerEmit › Projectile (EnergyProjectile) › Bonus damage (Moabs)**: +5 damage vs Moabs

### Level 9
*Scatter Missile releases more mini-missiles when used.*

- **Ability (Scatter Missile) › Activates attack › Attack › Weapon › Projectile (OriginProjectile) › Lifetime**: lasts 5.7s → lasts 8.2s
- **Ability (Scatter Missile) › Activates attack › Attack › Weapon › Projectile (OriginProjectile) › CreateProjectilesInArea**: max Projectile Count 20 → max Projectile Count 30

### Level 10
*Kinetic Charge ability: Charge attaches to a Bloon, harnessing energy when the target takes damage. Then releases accumulated energy in a huge detonation.*

- new **Ability (Kinetic Charge)**: cooldown 75s
- new **Ability (Kinetic Charge) › Activates attack › Attack**: camo ✓ · range ∞ · attack Through Walls yes
- new **Ability (Kinetic Charge) › Activates attack › Attack › Weapon**: cooldown 99999s
- new **Ability (Kinetic Charge) › Activates attack › Attack › Weapon › Projectile (KineticChargeProjectile)**: max pierce ∞ · pierce ∞
- new **Ability (Kinetic Charge) › Activates attack › Attack › Weapon › Projectile (KineticChargeProjectile) › KineticChargeProjectile**: deploy Radius Max 30 · deploy Time 1 · deploy Time Frames 60 · duration 10 · duration Frames 600 · travel Speed 350 · max Additional Damage Amount 4500 · damage Taken Max Amount 6000 · attack State 1 · overlay KineticChargeDisplay
- new **Ability (Kinetic Charge) › Activates attack › Attack › Weapon › Projectile (KineticChargeProjectile) › KineticChargeProjectile › Projectile (Explosion)**: pierce 500 · can Collision Be Blocked By Map Los yes
- new **Ability (Kinetic Charge) › Activates attack › Attack › Weapon › Projectile (KineticChargeProjectile) › KineticChargeProjectile › Projectile (Explosion) › Damage**: damage 1500 · can't damage Black
- new **Ability (Kinetic Charge) › Activates attack › Attack › Weapon › Projectile (KineticChargeProjectile) › KineticChargeProjectile › Projectile (Explosion) › Lifetime**: rounds 1 · lasts 0.1s
- new **Ability (Kinetic Charge) › Activates attack › Attack › Weapon › Projectile (KineticChargeProjectile) › Lifetime**: rounds 1 · use Round Time yes · lasts 60s
- new **Ability (Kinetic Charge) › Activates attack › Attack › Weapon › AnimateAirUnitOnFire**: animation State 9

### Level 11
*Adrenaline Rush. Maximum attack rate boost increased.*

- **AttackAirUnit › Weapon › BloonsInRangeAttackSpeed**: max Stacks 25 → max Stacks 40
- removed **Ability (Kinetic Charge) › Activates attack › Attack › Weapon › AnimateAirUnitOnFire**

### Level 12
*Grenades become much bouncier and Laser deals more damage!*

- **AttackAirUnit › Weapon › Projectile (EnergyProjectile) › Damage**: damage 5 → damage 10
- **AttackAirUnit › Weapon › Projectile (EnergyProjectile) › Bonus damage (Moabs)**: +5 damage vs Moabs → +10 damage vs Moabs
- **AttackAirUnit › Weapon › SwapProjectile › Projectile (EnergyProjectile) › Damage**: damage 5 → damage 10
- **AttackAirUnit › Weapon › SwapProjectile › Projectile (EnergyProjectile) › Bonus damage (Moabs)**: +5 damage vs Moabs → +10 damage vs Moabs
- **AttackAirUnit › Weapon › SwapProjectile › Projectile (GrenadeProjectile)**: max pierce 3 → max pierce 4 · pierce 3 → pierce 4
- **AttackAirUnit › Weapon › DuplicateProjectilePerEmit › Projectile (GrenadeProjectile)**: max pierce 3 → max pierce 4 · pierce 3 → pierce 4
- **AttackAirUnit › Weapon › ChangeProjectilePerEmit › Projectile (EnergyProjectile) › Damage**: damage 5 → damage 10
- **AttackAirUnit › Weapon › ChangeProjectilePerEmit › Projectile (EnergyProjectile) › Bonus damage (Moabs)**: +5 damage vs Moabs → +10 damage vs Moabs

### Level 13
*Rosalia’s attacks are improved with Bouncy Grenades now also creating cluster explosions, Lasers upgrading to Plasma, and even stronger enhanced 10th attacks.*

- **AttackAirUnit › Weapon › Projectile (EnergyProjectile)**: pierce 6 → pierce 10
- **AttackAirUnit › Weapon › Projectile (EnergyProjectile) › Damage**: can't damage Lead, Purple → can't damage Purple
- **AttackAirUnit › Weapon › SwapProjectile › Projectile (EnergyProjectile)**: pierce 6 → pierce 10
- **AttackAirUnit › Weapon › SwapProjectile › Projectile (EnergyProjectile) › Damage**: can't damage Lead, Purple → can't damage Purple
- **AttackAirUnit › Weapon › SwapProjectile › Projectile (GrenadeProjectile) › On hit › Projectile (Explosion) › Damage**: damage 3 → damage 4
- **AttackAirUnit › Weapon › SwapProjectile › Projectile (GrenadeProjectile) › On hit › Projectile (Explosion) › Bonus damage (Ceramic)**: +1 damage vs Ceramic → +2 damage vs Ceramic
- new **AttackAirUnit › Weapon › SwapProjectile › Projectile (GrenadeProjectile) › On hit (cluster)**: pass On Collided With yes
- new **AttackAirUnit › Weapon › SwapProjectile › Projectile (GrenadeProjectile) › On hit (cluster) › Projectile (Cluster)**: max pierce 1 · pierce 1
- new **AttackAirUnit › Weapon › SwapProjectile › Projectile (GrenadeProjectile) › On hit (cluster) › Projectile (Cluster) › Splits into**: fraction 1
- new **AttackAirUnit › Weapon › SwapProjectile › Projectile (GrenadeProjectile) › On hit (cluster) › Projectile (Cluster) › Splits into › Projectile (Explosion)**: pierce 10 · can Collision Be Blocked By Map Los yes
- new **AttackAirUnit › Weapon › SwapProjectile › Projectile (GrenadeProjectile) › On hit (cluster) › Projectile (Cluster) › Splits into › Projectile (Explosion) › Damage**: damage 4 · can't damage Black
- new **AttackAirUnit › Weapon › SwapProjectile › Projectile (GrenadeProjectile) › On hit (cluster) › Projectile (Cluster) › Splits into › Projectile (Explosion) › Lifetime**: rounds 1 · lasts 0.1s
- new **AttackAirUnit › Weapon › SwapProjectile › Projectile (GrenadeProjectile) › On hit (cluster) › Projectile (Cluster) › Splits into › Projectile (Explosion) › Bonus damage (Ceramic)**: +1 damage vs Ceramic
- new **AttackAirUnit › Weapon › SwapProjectile › Projectile (GrenadeProjectile) › On hit (cluster) › Projectile (Cluster) › RandomRangeTravelStrait**: min Range 15 · max Range 30 · speed 130
- new **AttackAirUnit › Weapon › SwapProjectile › Projectile (GrenadeProjectile) › On hit (cluster) › Emission**: spread 360° · use Projectile Rotation yes · count 3
- **AttackAirUnit › Weapon › DuplicateProjectilePerEmit**: animation State 6 → animation State 7
- **AttackAirUnit › Weapon › DuplicateProjectilePerEmit › Projectile (GrenadeProjectile) › On hit › Projectile (Explosion) › Damage**: damage 3 → damage 4
- **AttackAirUnit › Weapon › DuplicateProjectilePerEmit › Projectile (GrenadeProjectile) › On hit › Projectile (Explosion) › Bonus damage (Ceramic)**: +1 damage vs Ceramic → +2 damage vs Ceramic
- new **AttackAirUnit › Weapon › DuplicateProjectilePerEmit › Projectile (GrenadeProjectile) › On hit (cluster)**: pass On Collided With yes
- new **AttackAirUnit › Weapon › DuplicateProjectilePerEmit › Projectile (GrenadeProjectile) › On hit (cluster) › Projectile (Cluster)**: max pierce 1 · pierce 1
- new **AttackAirUnit › Weapon › DuplicateProjectilePerEmit › Projectile (GrenadeProjectile) › On hit (cluster) › Projectile (Cluster) › Splits into**: fraction 1
- new **AttackAirUnit › Weapon › DuplicateProjectilePerEmit › Projectile (GrenadeProjectile) › On hit (cluster) › Projectile (Cluster) › Splits into › Projectile (Explosion)**: pierce 10 · can Collision Be Blocked By Map Los yes
- new **AttackAirUnit › Weapon › DuplicateProjectilePerEmit › Projectile (GrenadeProjectile) › On hit (cluster) › Projectile (Cluster) › Splits into › Projectile (Explosion) › Damage**: damage 4 · can't damage Black
- new **AttackAirUnit › Weapon › DuplicateProjectilePerEmit › Projectile (GrenadeProjectile) › On hit (cluster) › Projectile (Cluster) › Splits into › Projectile (Explosion) › Lifetime**: rounds 1 · lasts 0.1s
- new **AttackAirUnit › Weapon › DuplicateProjectilePerEmit › Projectile (GrenadeProjectile) › On hit (cluster) › Projectile (Cluster) › Splits into › Projectile (Explosion) › Bonus damage (Ceramic)**: +1 damage vs Ceramic
- new **AttackAirUnit › Weapon › DuplicateProjectilePerEmit › Projectile (GrenadeProjectile) › On hit (cluster) › Projectile (Cluster) › RandomRangeTravelStrait**: min Range 15 · max Range 30 · speed 130
- new **AttackAirUnit › Weapon › DuplicateProjectilePerEmit › Projectile (GrenadeProjectile) › On hit (cluster) › Emission**: spread 360° · use Projectile Rotation yes · count 3
- **AttackAirUnit › Weapon › ChangeProjectilePerEmit**: animation State 6 → animation State 7
- **AttackAirUnit › Weapon › ChangeProjectilePerEmit › Projectile (EnergyProjectile)**: pierce 6 → pierce 10
- **AttackAirUnit › Weapon › ChangeProjectilePerEmit › Projectile (EnergyProjectile) › Damage**: can't damage Lead, Purple → can't damage Purple
- **AttackAirUnit › Weapon › ChangeProjectilePerEmit › Projectile (PalmBlastProjectile)**: pierce 12 → pierce 100
- **AttackAirUnit › Weapon › ChangeProjectilePerEmit › Projectile (PalmBlastProjectile) › Travel**: lasts 1.05s → lasts 0.6s
- new **AttackAirUnit › Weapon › ChangeProjectilePerEmit › Projectile (PalmBlastProjectile) › On expire › Projectile (PalmBlastExplosion)**: pierce 30 · can Collision Be Blocked By Map Los yes
- new **AttackAirUnit › Weapon › ChangeProjectilePerEmit › Projectile (PalmBlastProjectile) › On expire › Projectile (PalmBlastExplosion) › Damage**: damage 120 · can't damage Purple
- new **AttackAirUnit › Weapon › ChangeProjectilePerEmit › Projectile (PalmBlastProjectile) › On expire › Projectile (PalmBlastExplosion) › Lifetime**: rounds 1 · lasts 0.1s
- new **AttackAirUnit › Weapon › ChangeProjectilePerEmit › Projectile (PalmBlastProjectile) › On expire › Projectile (PalmBlastExplosion) › Applies to bloon**: layers ∞ · lasts 9s · cascade Mutators yes
- new **AttackAirUnit › Weapon › ChangeProjectilePerEmit › Projectile (PalmBlastProjectile) › On expire › Projectile (PalmBlastExplosion) › Applies to bloon › Damage over time**: damage 3 · can't damage Purple · every 0.95
- new **AttackAirUnit › Weapon › ChangeProjectilePerEmit › Projectile (PalmBlastProjectile) › On expire › Projectile (PalmBlastExplosion) › DamageModifierForBloonState**: bloon State LaserShock2 · bloon States LaserShock2 · damage Multiplier 1 · damage Additive 120
- new **AttackAirUnit › Weapon › ChangeProjectilePerEmit › Projectile (PalmBlastProjectile) › On expire › Projectile (PalmBlastExplosion) › Knockback**: moab Multiplier 5 · lasts 0.35s
- new **AttackAirUnit › Weapon › ChangeProjectilePerEmit › Projectile (PalmBlastProjectile) › PushBack**: push Amount 10 · multiplier MOAB 0.5 · multiplier BFB 0.25 · multiplier DDT 1
- new **AttackAirUnit › Weapon › ChangeProjectilePerEmit › Projectile (PalmBlastProjectile) › RefreshPierce**: every 0.1
- new **AttackAirUnit › Weapon › ChangeProjectilePerEmit › Projectile (PalmBlastProjectile) › ClearHitBloons**: every 0.1
- new **AttackAirUnit › Weapon › ChangeProjectilePerEmit › Projectile (PalmBlastProjectile) › Seeking**: distance 80 · track New Targets yes · max Seek Angle 20 · turn Rate 360
- removed **AttackAirUnit › Weapon › ChangeProjectilePerEmit › Projectile (PalmBlastProjectile) › Damage**
- removed **AttackAirUnit › Weapon › ChangeProjectilePerEmit › Projectile (PalmBlastProjectile) › Applies to bloon**
- removed **AttackAirUnit › Weapon › ChangeProjectilePerEmit › Projectile (PalmBlastProjectile) › Applies to bloon › Damage over time**
- removed **AttackAirUnit › Weapon › ChangeProjectilePerEmit › Projectile (PalmBlastProjectile) › DamageModifierForBloonState**
- removed **AttackAirUnit › Weapon › ChangeProjectilePerEmit › Projectile (PalmBlastProjectile) › Knockback**

### Level 14
*Scatter Missile deals more damage, especially to MOABs!*

- **Ability (Scatter Missile) › Activates attack › Attack › Weapon › Projectile (OriginProjectile) › CreateProjectilesInArea › Projectile (ScatterExplosion) › Damage**: damage 5 → damage 10
- new **Ability (Scatter Missile) › Activates attack › Attack › Weapon › Projectile (OriginProjectile) › CreateProjectilesInArea › Projectile (ScatterExplosion) › Bonus damage (Moabs)**: +5 damage vs Moabs

### Level 15
*Laser attack deals much more damage to MOAB-Class Bloons, and Grenades deal more to Ceramic Bloons.*

- **AttackAirUnit › Weapon › Projectile (EnergyProjectile) › Bonus damage (Moabs)**: +10 damage vs Moabs → +30 damage vs Moabs
- **AttackAirUnit › Weapon › SwapProjectile › Projectile (EnergyProjectile) › Bonus damage (Moabs)**: +10 damage vs Moabs → +30 damage vs Moabs
- **AttackAirUnit › Weapon › SwapProjectile › Projectile (GrenadeProjectile) › On hit › Projectile (Explosion) › Bonus damage (Ceramic)**: +2 damage vs Ceramic → +6 damage vs Ceramic
- **AttackAirUnit › Weapon › SwapProjectile › Projectile (GrenadeProjectile) › On hit (cluster) › Projectile (Cluster) › Splits into › Projectile (Explosion) › Bonus damage (Ceramic)**: +1 damage vs Ceramic → +4 damage vs Ceramic
- **AttackAirUnit › Weapon › DuplicateProjectilePerEmit**: additional Projectiles 2 → additional Projectiles 4
- **AttackAirUnit › Weapon › DuplicateProjectilePerEmit › Projectile (GrenadeProjectile) › On hit › Projectile (Explosion) › Bonus damage (Ceramic)**: +2 damage vs Ceramic → +6 damage vs Ceramic
- **AttackAirUnit › Weapon › DuplicateProjectilePerEmit › Projectile (GrenadeProjectile) › On hit (cluster) › Projectile (Cluster) › Splits into › Projectile (Explosion) › Bonus damage (Ceramic)**: +1 damage vs Ceramic → +4 damage vs Ceramic
- **AttackAirUnit › Weapon › ChangeProjectilePerEmit › Projectile (EnergyProjectile) › Bonus damage (Moabs)**: +10 damage vs Moabs → +30 damage vs Moabs

### Level 16
*Kinetic Charge and Scatter Missile cooldowns reduced.*

- **Ability (Scatter Missile)**: cooldown 45s → cooldown 30s
- **Ability (Kinetic Charge)**: cooldown 75s → cooldown 60s

### Level 17
*Adrenaline Rush. Maximum attack rate boost increased.*

- **AttackAirUnit › Weapon › BloonsInRangeAttackSpeed**: max Stacks 40 → max Stacks 60

### Level 18
*Flight Boost cooldown greatly reduced.*

- **Ability (Flight Boost)**: cooldown 45s → cooldown 35s

### Level 19
*Rosalia’s attacks are improved, Grenades have larger clusters and Laser deals even more damage to MOAB-Class Bloons.*

- **AttackAirUnit › Weapon › Projectile (EnergyProjectile) › Damage**: damage 10 → damage 15
- **AttackAirUnit › Weapon › Projectile (EnergyProjectile) › Bonus damage (Moabs)**: +30 damage vs Moabs → +45 damage vs Moabs
- **AttackAirUnit › Weapon › SwapProjectile › Projectile (EnergyProjectile) › Damage**: damage 10 → damage 15
- **AttackAirUnit › Weapon › SwapProjectile › Projectile (EnergyProjectile) › Bonus damage (Moabs)**: +30 damage vs Moabs → +45 damage vs Moabs
- **AttackAirUnit › Weapon › SwapProjectile › Projectile (GrenadeProjectile) › On hit (cluster) › Emission**: count 3 → count 5
- **AttackAirUnit › Weapon › DuplicateProjectilePerEmit › Projectile (GrenadeProjectile) › On hit (cluster) › Emission**: count 3 → count 5
- **AttackAirUnit › Weapon › ChangeProjectilePerEmit › Projectile (EnergyProjectile) › Damage**: damage 10 → damage 15
- **AttackAirUnit › Weapon › ChangeProjectilePerEmit › Projectile (EnergyProjectile) › Bonus damage (Moabs)**: +30 damage vs Moabs → +45 damage vs Moabs

### Level 20
*Guardian Automaton: The Anti-Bloon’s upgrade cost is reduced by 30%. Scatter Missile now fires triple the missiles, and Kinetic Charge damage is greatly increased.*

- new **Discount #2**: max Stack Size 1 · discount Multiplier 0.3 · stack Limit 1 · stack Name TheAntiBloonDiscount · upgrade Id The Anti-Bloon · dont Affect Others In Coop yes
- **Ability (Scatter Missile) › Activates attack › Attack › Weapon › Projectile (OriginProjectile) › Lifetime**: lasts 8.2s → lasts 8.033s
- **Ability (Scatter Missile) › Activates attack › Attack › Weapon › Projectile (OriginProjectile) › CreateProjectilesInArea**: max Projectile Count 30 → max Projectile Count 90
- **Ability (Kinetic Charge) › Activates attack › Attack › Weapon › Projectile (KineticChargeProjectile) › KineticChargeProjectile**: max Additional Damage Amount 4500 → max Additional Damage Amount 12000 · damage Taken Max Amount 6000 → damage Taken Max Amount 16000
- **Ability (Kinetic Charge) › Activates attack › Attack › Weapon › Projectile (KineticChargeProjectile) › KineticChargeProjectile › Projectile (Explosion) › Damage**: damage 1500 → damage 4000

> [!abstract]- Full stats at level 20
> - **Tower** range 60
> - **Discount** max Stack Size 1 · discount Multiplier 0.1 · stack Limit 1 · stack Name RosaliaAircraftEffenciency · tower Base Ids MonkeyAce,HeliPilot · tower Base Id List MonkeyAce, HeliPilot
> - **Discount #2** max Stack Size 1 · discount Multiplier 0.3 · stack Limit 1 · stack Name TheAntiBloonDiscount · upgrade Id The Anti-Bloon · dont Affect Others In Coop yes
> - **AttackAirUnit** camo ✗ · range 40
>   - **Weapon** cooldown 1s
>     - **Projectile (EnergyProjectile)** pierce 10
>       - **Damage** damage 15 · can't damage Purple
>       - **Travel** speed 300 · lasts 0.35s
>       - **Bonus damage (Moabs)** +45 damage vs Moabs
>     - **AnimateAirUnitOnFire** animation State -1
>     - **SwapProjectile** projectile AAnimation 4 · projectile BAnimation 4 · emit Both Animation 4 · eject XFor A -1.8 · eject YFor A 11.38 · eject ZFor A 10 · eject XFor B 1.8 · eject YFor B 11.38 · eject ZFor B 10 · swap To BAnimation State 10 · swap To AAnimation State 11
>       - **Projectile (EnergyProjectile)** pierce 10
>         - **Damage** damage 15 · can't damage Purple
>         - **Travel** speed 300 · lasts 0.35s
>         - **Bonus damage (Moabs)** +45 damage vs Moabs
>       - **Projectile (GrenadeProjectile)** max pierce 4 · pierce 4
>         - **Travel** speed 300 · lasts 0.35s
>           - **Projectile (Explosion)** pierce 10 · can Collision Be Blocked By Map Los yes
>             - **Damage** damage 4 · can't damage Black
>             - **Lifetime** rounds 1 · lasts 0.1s
>             - **Bonus damage (Ceramic)** +6 damage vs Ceramic
>         - **Bounces to new target** distance 52.5 · min Distance 20 · max Bounces ∞ · expire If No Target Found yes
>         - **On hit (cluster)** pass On Collided With yes
>           - **Projectile (Cluster)** max pierce 1 · pierce 1
>             - **Splits into** fraction 1
>               - **Projectile (Explosion)** pierce 10 · can Collision Be Blocked By Map Los yes
>                 - **Damage** damage 4 · can't damage Black
>                 - **Lifetime** rounds 1 · lasts 0.1s
>                 - **Bonus damage (Ceramic)** +4 damage vs Ceramic
>             - **RandomRangeTravelStrait** min Range 15 · max Range 30 · speed 130
>           - **Emission** spread 360° · use Projectile Rotation yes · count 5
>         - **IgnoreCollisionAfterCollide** time After Collide 0.06
>     - **BloonsInRangeAttackSpeed** rate Increase Per Stack 0.01 · bloons Per Stack 2 · max Stacks 60
>     - **DuplicateProjectilePerEmit** for Projectile Count 10 · additional Projectiles 4 · angle Offset 45 · animation State 7 · animation State Before Changed Projectile 5 · effect Marker X 1.8 · effect Marker Y 6.75 · effect Marker Z 7.44
>       - **Projectile (GrenadeProjectile)** max pierce 4 · pierce 4
>         - **Travel** speed 300 · lasts 0.35s
>           - **Projectile (Explosion)** pierce 10 · can Collision Be Blocked By Map Los yes
>             - **Damage** damage 4 · can't damage Black
>             - **Lifetime** rounds 1 · lasts 0.1s
>             - **Bonus damage (Ceramic)** +6 damage vs Ceramic
>         - **Bounces to new target** distance 52.5 · min Distance 20 · max Bounces ∞ · expire If No Target Found yes
>         - **On hit (cluster)** pass On Collided With yes
>           - **Projectile (Cluster)** max pierce 1 · pierce 1
>             - **Splits into** fraction 1
>               - **Projectile (Explosion)** pierce 10 · can Collision Be Blocked By Map Los yes
>                 - **Damage** damage 4 · can't damage Black
>                 - **Lifetime** rounds 1 · lasts 0.1s
>                 - **Bonus damage (Ceramic)** +4 damage vs Ceramic
>             - **RandomRangeTravelStrait** min Range 15 · max Range 30 · speed 130
>           - **Emission** spread 360° · use Projectile Rotation yes · count 5
>         - **IgnoreCollisionAfterCollide** time After Collide 0.06
>     - **ChangeProjectilePerEmit** for Projectile Count 10 · animation State 7 · animation State Before Changed Projectile 5 · effect Marker X -1.8 · effect Marker Y 6.75 · effect Marker Z 7.44
>       - **Projectile (EnergyProjectile)** pierce 10
>         - **Damage** damage 15 · can't damage Purple
>         - **Travel** speed 300 · lasts 0.35s
>         - **Bonus damage (Moabs)** +45 damage vs Moabs
>       - **Projectile (PalmBlastProjectile)** pierce 100
>         - **Travel** speed 100 · lasts 0.6s
>           - **Projectile (PalmBlastExplosion)** pierce 30 · can Collision Be Blocked By Map Los yes
>             - **Damage** damage 120 · can't damage Purple
>             - **Lifetime** rounds 1 · lasts 0.1s
>             - **Applies to bloon** layers ∞ · lasts 9s · cascade Mutators yes
>               - **Damage over time** damage 3 · can't damage Purple · every 0.95
>             - **DamageModifierForBloonState** bloon State LaserShock2 · bloon States LaserShock2 · damage Multiplier 1 · damage Additive 120
>             - **Knockback** moab Multiplier 5 · lasts 0.35s
>         - **PushBack** push Amount 10 · multiplier MOAB 0.5 · multiplier BFB 0.25 · multiplier DDT 1
>         - **RefreshPierce** every 0.1
>         - **ClearHitBloons** every 0.1
>         - **Seeking** distance 80 · track New Targets yes · max Seek Angle 20 · turn Rate 360
> - **Ability (Scatter Missile)** cooldown 30s
>     - **Attack** camo ✗ · range ∞ · attack Through Walls yes
>       - **Weapon** cooldown 99999s
>         - **Projectile (OriginProjectile)** max pierce 1 · pierce 1
>           - **Instant** ignore Target Z yes
>           - **Lifetime** rounds ∞ · lasts 8.033s
>           - **CreateProjectilesInArea** range 35 · delay Before Effect Frames -18 · initial Delay Frames 24 · max Projectile Count 90
>             - **Projectile (ScatterExplosion)** pierce 30
>               - **FilterBloonIfDamageType** if Cant Hit Bloon Properties 2
>               - **Damage** damage 10 · can't damage Black
>               - **Lifetime** rounds 1 · lasts 0.1s
>                 - **FilterBloonIfDamageType** if Cant Hit Bloon Properties 2
>               - **Slow** layers ∞ · lasts 1s
>               - **Bonus damage (Moabs)** +5 damage vs Moabs
>               - **SlowModifierForTag** tag Moabs · slow Id Stun:Weak · prevent Mutation yes
>         - **AnimateAirUnitOnFire** animation State 8
> - **Ability (Flight Boost)** cooldown 35s
>   - **FlightBoostAbility** lasts 20s · move Speed Multiplier 1.3 · animation State On End 11
> - **Ability (Kinetic Charge)** cooldown 60s
>     - **Attack** camo ✓ · range ∞ · attack Through Walls yes
>       - **Weapon** cooldown 99999s
>         - **Projectile (KineticChargeProjectile)** max pierce ∞ · pierce ∞
>           - **KineticChargeProjectile** deploy Radius Max 30 · deploy Time 1 · deploy Time Frames 60 · duration 10 · duration Frames 600 · travel Speed 350 · max Additional Damage Amount 12000 · damage Taken Max Amount 16000 · attack State 1 · overlay KineticChargeDisplay
>             - **Projectile (Explosion)** pierce 500 · can Collision Be Blocked By Map Los yes
>               - **Damage** damage 4000 · can't damage Black
>               - **Lifetime** rounds 1 · lasts 0.1s
>           - **Lifetime** rounds 1 · use Round Time yes · lasts 60s
> - **AirUnit** is Air Unit Selectable yes · selectable Radius 6
>   - **RosaliaMovement** max Speed 84 · rotation Speed 0.5 · movement Force Start 375 · movement Force End 165 · movement Force End Squared 27225 · brake Force 95 · min Velocity Cap Scale 0.01 · tilt Angle 24 · pursuit Distance 38 · grouping Offset 24 · jump Up Time 0.1 · jump Up Time Frames 6 · jump Down Time 0.34 · jump Down Time Frames 20 · jump Up Animation State 1 · jump Relocate Animation State 2 · jump Down Animation State 3 · jump Speed Scale 1.5 · no Target Slowdown Distance 30 · no Target Velocity Scale 0.97
> - **Attack (RosaliaMoverAttack)** camo ✓ · attack Through Walls yes
>   - **RandomPosition** min Distance 4 · max Distance 60 · target Radius 4 · point Distance 4 · dont Use Tower Position yes · area Type Land · use Inverted yes · ideal Distance Within Track 24
