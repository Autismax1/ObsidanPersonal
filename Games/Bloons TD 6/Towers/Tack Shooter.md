---
tags:
  - btd6/tower
  - btd6/tower/primary
category: "Primary"
cost: 260
cost_hard: 280
range: 23
damage: 1
pierce: 1
cooldown: 1.12
camo: false
cant_damage:
  - Lead
  - Frozen
path_1:
  - Faster Shooting
  - Even Faster Shooting
  - Hot Shots
  - Ring of Fire
  - Inferno Ring
path_2:
  - Long Range Tacks
  - Super Range Tacks
  - Blade Shooter
  - Blade Maelstrom
  - Super Maelstrom
path_3:
  - More Tacks
  - Even More Tacks
  - Tack Sprayer
  - Overdrive
  - The Tack Zone
paragon: "Crucible of Steel and Flame"
---

# Tack Shooter

[[Bloons TD 6]] › [[Towers]] · **Primary** · game data v57.4

> [!summary] At a glance
> *Shoots a short-range volley of sharp tacks in 8 directions.*
> **Cost** **$260** · E $220 · H $280 · I $310 ([[Costs and XP|difficulty prices]])
> **Placed on** land · **Range** 23 · **Damage** 1 · **Pierce** 1 · **Cooldown** 1.12s · **Camo** ✗ · **Can't damage** Lead, Frozen ([[Damage and Immunities|types]])

%% col-start %%
%% col-break:50,b:blue-soft,sb:1,bc:blue %%
**Base stats** (0-0-0)
- **Tower** range 23
- **Attack** camo ✗
  - **Weapon** cooldown 1.12s
    - **Emission** spread 360° · count 8
    - **Projectile** pierce 1
      - **Damage** damage 1 · max damage -1 · can't damage Lead, Frozen
      - **Travel** speed 160 · lasts 0.2s
%% col-break:50,b:green-soft,sb:1,bc:green %%
**Upgrades** (Medium price, cumulative incl. tower)
- **Path 1** Faster Shooting $150 → Even Faster Shooting $220 → Hot Shots $600 → Ring of Fire $3,500 → Inferno Ring $45,500
  total for 500: $50,230
- **Path 2** Long Range Tacks $100 → Super Range Tacks $225 → Blade Shooter $550 → Blade Maelstrom $2,700 → Super Maelstrom $15,000
  total for 050: $18,835
- **Path 3** More Tacks $150 → Even More Tacks $150 → Tack Sprayer $450 → Overdrive $3,200 → The Tack Zone $20,000
  total for 005: $24,210
- **Paragon** [[#Paragon|Crucible of Steel and Flame]] $200,000
%% col-end %%

Stats below are each tier on its own path (crosspaths change them further; the game shows those). Values: range in game units, cooldown in seconds between attacks, speed in units/s. Read [[Reading Stat Blocks]] for the terms.

## Path 1

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 1 · Faster Shooting**
**$150** · E $130 · H $160 · I $180
Total $410 · XP to unlock 150
*Shoots tacks faster.*
%% col-break:68 %%
**Changes** (100)
- **Attack › Weapon**: cooldown 1.12s → cooldown 0.84s
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 2 · Even Faster Shooting**
**$220** · E $190 · H $235 · I $265
Total $630 · XP to unlock 550
*Shoots tacks even faster.*
%% col-break:68 %%
**Changes** (200)
- **Attack › Weapon**: cooldown 0.84s → cooldown 0.63s
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 3 · Hot Shots**
**$600** · E $510 · H $650 · I $720
Total $1,230 · XP to unlock 2,400
*Shoots superhot tacks that do extra damage and can pop Lead Bloons.*
%% col-break:68 %%
**Changes** (300)
- **Attack › Weapon › Projectile › Damage**: damage 1 → damage 3 · ~~can't damage Lead, Frozen~~

> [!abstract]- Full stats at 300
> - **Tower** range 23
> - **Attack** camo ✗
>   - **Weapon** cooldown 0.63s
>     - **Emission** spread 360° · count 8
>     - **Projectile** pierce 1
>       - **Damage** damage 3 · max damage -1
>       - **Travel** speed 160 · lasts 0.2s
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 4 · Ring of Fire**
**$3,500** · E $2,975 · H $3,780 · I $4,200
Total $4,730 · XP to unlock 9,500
*Damages many more Bloons with a deadly ring of flame instead of tacks.*
%% col-break:68 %%
**Changes** (400)
- new **LinkProjectileRadiusToTowerRange**: base Tower Range 23 · projectile Radius Offset 2 · display Radius 25
- new **LinkProjectileRadiusToTowerRange › Projectile**: pierce 30
- new **LinkProjectileRadiusToTowerRange › Projectile › FilterBloonIfDamageType**: if Cant Hit Bloon Properties 8
- new **LinkProjectileRadiusToTowerRange › Projectile › Damage**: damage 5 · max damage -1 · can't damage Purple
- new **LinkProjectileRadiusToTowerRange › Projectile › Lifetime**: lasts 0.05s
- new **LinkProjectileRadiusToTowerRange › Projectile › Filter › FilterBloonIfDamageType**: if Cant Hit Bloon Properties 8
- **Attack › Weapon**: cooldown 0.63s → cooldown 0.315s
- **Attack › Weapon › Projectile**: pierce 1 → pierce 30
- new **Attack › Weapon › Projectile › FilterBloonIfDamageType**: if Cant Hit Bloon Properties 8
- **Attack › Weapon › Projectile › Damage**: damage 3 → damage 5 · can't damage Purple
- new **Attack › Weapon › Projectile › Lifetime**: lasts 0.05s
- new **Attack › Weapon › Projectile › Filter › FilterBloonIfDamageType**: if Cant Hit Bloon Properties 8
- removed **Attack › Weapon › Emission**
- removed **Attack › Weapon › Projectile › Travel**

> [!abstract]- Full stats at 400
> - **Tower** range 23
> - **LinkProjectileRadiusToTowerRange** base Tower Range 23 · projectile Radius Offset 2 · display Radius 25
>   - **Projectile** pierce 30
>     - **FilterBloonIfDamageType** if Cant Hit Bloon Properties 8
>     - **Damage** damage 5 · max damage -1 · can't damage Purple
>     - **Lifetime** lasts 0.05s
>       - **FilterBloonIfDamageType** if Cant Hit Bloon Properties 8
> - **Attack** camo ✗
>   - **Weapon** cooldown 0.315s
>     - **Projectile** pierce 30
>       - **FilterBloonIfDamageType** if Cant Hit Bloon Properties 8
>       - **Damage** damage 5 · max damage -1 · can't damage Purple
>       - **Lifetime** lasts 0.05s
>         - **FilterBloonIfDamageType** if Cant Hit Bloon Properties 8
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 5 · Inferno Ring**
**$45,500** · E $38,675 · H $49,140 · I $54,600
Total $50,230 · XP to unlock 32,500
*Deadly inferno of flame roasts Bloons into oblivion.*
%% col-break:68 %%
**Changes** (500)
- **Tower**: range 23 → range 34.5
- **LinkProjectileRadiusToTowerRange**: base Tower Range 23 → base Tower Range 34.5 · display Radius 25 → display Radius 34.5
- **LinkProjectileRadiusToTowerRange › Projectile**: pierce 30 → pierce 45
- **LinkProjectileRadiusToTowerRange › Projectile › Damage**: damage 5 → damage 8
- new **LinkProjectileRadiusToTowerRange › Projectile › Bonus damage (Moabs)**: +4 damage vs Moabs
- new **SwitchTargetSupplierOnUpgrade**: target Supplier Name First
- **Attack › Weapon**: cooldown 0.315s → cooldown 0.1s
- **Attack › Weapon › Projectile**: pierce 30 → pierce 45
- **Attack › Weapon › Projectile › Damage**: damage 5 → damage 8
- new **Attack › Weapon › Projectile › Bonus damage (Moabs)**: +4 damage vs Moabs
- new **Attack (AttackHomingMeteor)**: camo ✗ · range ∞ · attack Through Walls yes
- new **Attack (AttackHomingMeteor) › Weapon**: cooldown 4s
- new **Attack (AttackHomingMeteor) › Weapon › Projectile (FireballProjectile)**: pierce 1
- new **Attack (AttackHomingMeteor) › Weapon › Projectile (FireballProjectile) › Damage**: damage 700 · can't damage Purple
- new **Attack (AttackHomingMeteor) › Weapon › Projectile (FireballProjectile) › Travel**: speed 100 · lasts 1e+05s
- new **Attack (AttackHomingMeteor) › Weapon › Projectile (FireballProjectile) › Lifetime**: lasts 20s
- new **Attack (AttackHomingMeteor) › Weapon › Projectile (FireballProjectile) › Seeking**: distance ∞ · track New Targets yes · max Seek Angle 360 · turn Rate 130
- new **Attack (AttackHomingMeteor) › Weapon › Projectile (FireballProjectile) › On hit › Projectile (Explosion)**: pierce 10
- new **Attack (AttackHomingMeteor) › Weapon › Projectile (FireballProjectile) › On hit › Projectile (Explosion) › Damage**: damage 50 · can't damage Black
- new **Attack (AttackHomingMeteor) › Weapon › Projectile (FireballProjectile) › On hit › Projectile (Explosion) › Lifetime**: lasts 0.1s
- new **Attack (AttackHomingMeteor) › Weapon › Projectile (FireballProjectile) › On hit › Projectile (Explosion) › Applies to bloon**: layers ∞ · lasts 4.1s · cascade Mutators yes · apply Only If Damaged yes
- new **Attack (AttackHomingMeteor) › Weapon › Projectile (FireballProjectile) › On hit › Projectile (Explosion) › Applies to bloon › Damage over time**: damage 50 · can't damage Purple · every 1 · is Fire Based yes

> [!abstract]- Full stats at 500
> - **Tower** range 34.5
> - **LinkProjectileRadiusToTowerRange** base Tower Range 34.5 · projectile Radius Offset 2 · display Radius 34.5
>   - **Projectile** pierce 45
>     - **FilterBloonIfDamageType** if Cant Hit Bloon Properties 8
>     - **Damage** damage 8 · max damage -1 · can't damage Purple
>     - **Lifetime** lasts 0.05s
>       - **FilterBloonIfDamageType** if Cant Hit Bloon Properties 8
>     - **Bonus damage (Moabs)** +4 damage vs Moabs
> - **SwitchTargetSupplierOnUpgrade** target Supplier Name First
> - **Attack** camo ✗
>   - **Weapon** cooldown 0.1s
>     - **Projectile** pierce 45
>       - **FilterBloonIfDamageType** if Cant Hit Bloon Properties 8
>       - **Damage** damage 8 · max damage -1 · can't damage Purple
>       - **Lifetime** lasts 0.05s
>         - **FilterBloonIfDamageType** if Cant Hit Bloon Properties 8
>       - **Bonus damage (Moabs)** +4 damage vs Moabs
> - **Attack (AttackHomingMeteor)** camo ✗ · range ∞ · attack Through Walls yes
>   - **Weapon** cooldown 4s
>     - **Projectile (FireballProjectile)** pierce 1
>       - **Damage** damage 700 · can't damage Purple
>       - **Travel** speed 100 · lasts 1e+05s
>       - **Lifetime** lasts 20s
>       - **Seeking** distance ∞ · track New Targets yes · max Seek Angle 360 · turn Rate 130
>         - **Projectile (Explosion)** pierce 10
>           - **Damage** damage 50 · can't damage Black
>           - **Lifetime** lasts 0.1s
>           - **Applies to bloon** layers ∞ · lasts 4.1s · cascade Mutators yes · apply Only If Damaged yes
>             - **Damage over time** damage 50 · can't damage Purple · every 1 · is Fire Based yes
%% col-end %%

## Path 2

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 1 · Long Range Tacks**
**$100** · E $85 · H $110 · I $120
Total $360 · XP to unlock 140
*Tacks fly out further than normal.*
%% col-break:68 %%
**Changes** (010)
- **Tower**: range 23 → range 26.91
- **Attack › Weapon › Projectile › Travel**: speed 160 → speed 187.2 · lasts 0.2s → lasts 0.234s
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 2 · Super Range Tacks**
**$225** · E $190 · H $245 · I $270
Total $585 · XP to unlock 500
*Even longer range tacks that can pop more Bloons.*
%% col-break:68 %%
**Changes** (020)
- **Tower**: range 26.91 → range 30.82
- **Attack › Weapon › Projectile**: pierce 1 → pierce 4
- **Attack › Weapon › Projectile › Travel**: lasts 0.234s → lasts 0.2631s
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 3 · Blade Shooter**
**$550** · E $470 · H $595 · I $660
Total $1,135 · XP to unlock 2,300
*Switches tacks out for ultra-sharp, high pierce blades that can shatter frozen Bloons.*
%% col-break:68 %%
**Changes** (030)
- **Tower**: range 30.82 → range 46
- **Attack › Weapon › Projectile**: pierce 4 → pierce 8
- **Attack › Weapon › Projectile › Damage**: can't damage Lead, Frozen → can't damage Lead
- **Attack › Weapon › Projectile › Travel**: lasts 0.2631s → lasts 0.3419s

> [!abstract]- Full stats at 030
> - **Tower** range 46
> - **Attack** camo ✗
>   - **Weapon** cooldown 1.12s
>     - **Emission** spread 360° · count 8
>     - **Projectile** pierce 8
>       - **Damage** damage 1 · max damage -1 · can't damage Lead
>       - **Travel** speed 187.2 · lasts 0.3419s
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 4 · Blade Maelstrom**
**$2,700** · E $2,295 · H $2,915 · I $3,240
Total $3,835 · XP to unlock 9,000
*Blade Maelstrom ability: Covers the area in a storm of blades.*
%% col-break:68 %%
**Changes** (040)
- **Attack › Weapon › Projectile › Damage**: damage 1 → damage 2
- new **Ability (Blade Maelstrom)**: cooldown 20s
- new **Ability (Blade Maelstrom) › Activates attack**: lasts 3s
- new **Ability (Blade Maelstrom) › Activates attack › Attack**: camo ✓ · range 999 · attack Through Walls yes
- new **Ability (Blade Maelstrom) › Activates attack › Attack › Weapon**: cooldown 0.045s
- new **Ability (Blade Maelstrom) › Activates attack › Attack › Weapon › Emission**: spread 180° · count 2
- new **Ability (Blade Maelstrom) › Activates attack › Attack › Weapon › Projectile**: pierce 100
- new **Ability (Blade Maelstrom) › Activates attack › Attack › Weapon › Projectile › Damage**: damage 2 · max damage -1 · can't damage Lead
- new **Ability (Blade Maelstrom) › Activates attack › Attack › Weapon › Projectile › Travel**: speed 150 · lasts 2s

> [!abstract]- Full stats at 040
> - **Tower** range 46
> - **Attack** camo ✗
>   - **Weapon** cooldown 1.12s
>     - **Emission** spread 360° · count 8
>     - **Projectile** pierce 8
>       - **Damage** damage 2 · max damage -1 · can't damage Lead
>       - **Travel** speed 187.2 · lasts 0.3419s
> - **Ability (Blade Maelstrom)** cooldown 20s
>   - **Activates attack** lasts 3s
>     - **Attack** camo ✓ · range 999 · attack Through Walls yes
>       - **Weapon** cooldown 0.045s
>         - **Emission** spread 180° · count 2
>         - **Projectile** pierce 100
>           - **Damage** damage 2 · max damage -1 · can't damage Lead
>           - **Travel** speed 150 · lasts 2s
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 5 · Super Maelstrom**
**$15,000** · E $12,750 · H $16,200 · I $18,000
Total $18,835 · XP to unlock 28,000
*Even more powerful Maelstrom ability and lasts longer.*
%% col-break:68 %%
**Changes** (050)
- **Attack › Weapon › Projectile › Damage**: damage 2 → damage 5 · ~~can't damage Lead~~
- new **Attack › Weapon › Projectile › Bonus damage (Ceramic)**: +5 damage vs Ceramic
- new **Ability (Super Maelstrom)**: cooldown 20s
- new **Ability (Super Maelstrom) › Activates attack**: lasts 9s
- new **Ability (Super Maelstrom) › Activates attack › Attack**: camo ✓ · range 999 · attack Through Walls yes
- new **Ability (Super Maelstrom) › Activates attack › Attack › Weapon**: cooldown 0.045s
- new **Ability (Super Maelstrom) › Activates attack › Attack › Weapon › Emission**: spread 360° · count 4
- new **Ability (Super Maelstrom) › Activates attack › Attack › Weapon › Projectile**: pierce 300
- new **Ability (Super Maelstrom) › Activates attack › Attack › Weapon › Projectile › Damage**: damage 2 · max damage -1 · can't damage Lead
- new **Ability (Super Maelstrom) › Activates attack › Attack › Weapon › Projectile › Travel**: speed 150 · lasts 2s
- new **Ability (Super Maelstrom) › Activates attack › Attack › Weapon › Projectile › Bonus damage (Ceramic)**: +8 damage vs Ceramic
- removed **Ability (Blade Maelstrom)**
- removed **Ability (Blade Maelstrom) › Activates attack**
- removed **Ability (Blade Maelstrom) › Activates attack › Attack**
- removed **Ability (Blade Maelstrom) › Activates attack › Attack › Weapon**
- removed **Ability (Blade Maelstrom) › Activates attack › Attack › Weapon › Emission**
- removed **Ability (Blade Maelstrom) › Activates attack › Attack › Weapon › Projectile**
- removed **Ability (Blade Maelstrom) › Activates attack › Attack › Weapon › Projectile › Damage**
- removed **Ability (Blade Maelstrom) › Activates attack › Attack › Weapon › Projectile › Travel**

> [!abstract]- Full stats at 050
> - **Tower** range 46
> - **Attack** camo ✗
>   - **Weapon** cooldown 1.12s
>     - **Emission** spread 360° · count 8
>     - **Projectile** pierce 8
>       - **Damage** damage 5 · max damage -1
>       - **Travel** speed 187.2 · lasts 0.3419s
>       - **Bonus damage (Ceramic)** +5 damage vs Ceramic
> - **Ability (Super Maelstrom)** cooldown 20s
>   - **Activates attack** lasts 9s
>     - **Attack** camo ✓ · range 999 · attack Through Walls yes
>       - **Weapon** cooldown 0.045s
>         - **Emission** spread 360° · count 4
>         - **Projectile** pierce 300
>           - **Damage** damage 2 · max damage -1 · can't damage Lead
>           - **Travel** speed 150 · lasts 2s
>           - **Bonus damage (Ceramic)** +8 damage vs Ceramic
%% col-end %%

## Path 3

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 1 · More Tacks**
**$150** · E $130 · H $160 · I $180
Total $410 · XP to unlock 150
*Shoots 10 tacks instead of 8, plus increases Ring of Fire damage.*
%% col-break:68 %%
**Changes** (001)
- **Attack › Weapon › Emission**: count 8 → count 10
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 2 · Even More Tacks**
**$150** · E $130 · H $160 · I $180
Total $560 · XP to unlock 490
*Shoots out 12 tacks per shot and increases Ring of Fire damage further.*
%% col-break:68 %%
**Changes** (002)
- **Attack › Weapon › Emission**: count 10 → count 12
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 3 · Tack Sprayer**
**$450** · E $385 · H $485 · I $540
Total $1,010 · XP to unlock 2,450
*Sprays out 16 higher pierce tacks per volley.*
%% col-break:68 %%
**Changes** (003)
- **Attack › Weapon › Emission**: count 12 → count 16
- **Attack › Weapon › Projectile**: pierce 1 → pierce 2

> [!abstract]- Full stats at 003
> - **Tower** range 23
> - **Attack** camo ✗
>   - **Weapon** cooldown 1.12s
>     - **Emission** spread 360° · count 16
>     - **Projectile** pierce 2
>       - **Damage** damage 1 · max damage -1 · can't damage Lead, Frozen
>       - **Travel** speed 160 · lasts 0.2s
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 4 · Overdrive**
**$3,200** · E $2,720 · H $3,455 · I $3,840
Total $4,210 · XP to unlock 8,750
*Shoots incredibly fast.*
%% col-break:68 %%
**Changes** (004)
- **Attack › Weapon**: cooldown 1.12s → cooldown 0.3733s

> [!abstract]- Full stats at 004
> - **Tower** range 23
> - **Attack** camo ✗
>   - **Weapon** cooldown 0.3733s
>     - **Emission** spread 360° · count 16
>     - **Projectile** pierce 2
>       - **Damage** damage 1 · max damage -1 · can't damage Lead, Frozen
>       - **Travel** speed 160 · lasts 0.2s
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 5 · The Tack Zone**
**$20,000** · E $17,000 · H $21,600 · I $24,000
Total $24,210 · XP to unlock 26,500
*Many, many tacks.*
%% col-break:68 %%
**Changes** (005)
- **Tower**: range 23 → range 30
- **Attack › Weapon**: cooldown 0.3733s → cooldown 0.224s
- **Attack › Weapon › Emission**: count 16 → count 32
- **Attack › Weapon › Projectile › Travel**: speed 160 → speed 240
- new **Attack › Weapon › Projectile › Bonus damage (Moabs)**: +1 damage vs Moabs

> [!abstract]- Full stats at 005
> - **Tower** range 30
> - **Attack** camo ✗
>   - **Weapon** cooldown 0.224s
>     - **Emission** spread 360° · count 32
>     - **Projectile** pierce 2
>       - **Damage** damage 1 · max damage -1 · can't damage Lead, Frozen
>       - **Travel** speed 240 · lasts 0.2s
>       - **Bonus damage (Moabs)** +1 damage vs Moabs
%% col-end %%

## Paragon

**Crucible of Steel and Flame** · **$200,000** · E $170,000 · H $216,000 · I $240,000
*Spinning blades of Bloon immolation!*
Needs a 5xx, x5x and xx5 of this tower on the map; their worth and pops raise the paragon degree.

> [!abstract]- Full stats (degree 1)
> - **Tower** range 42.32
> - **SwitchTargetSupplierOnUpgrade** target Supplier Name Strong
> - **ParagonAssetSwap (TackShooter-Paragon)** display Degree 3
> - **ParagonAssetSwap (TackShooter-Paragon) #2** display Degree 4 · apply To All Above yes
> - **ParagonAssetSwap (TackShooter-Paragon) #3** display Degree 3
> - **ParagonAssetSwap (TackShooter-Paragon) #4** display Degree 4 · apply To All Above yes
> - **ParagonAssetSwap (TackShooter-Paragon) #5** display Degree 3
> - **ParagonAssetSwap (TackShooter-Paragon) #6** display Degree 4 · apply To All Above yes
> - **ParagonAssetSwap (TackShooter-Paragon) #7** display Degree 3
> - **ParagonAssetSwap (TackShooter-Paragon) #8** display Degree 4 · apply To All Above yes
> - **ParagonAssetSwap (TackShooter-Paragon) #9** display Degree 3
> - **ParagonAssetSwap (TackShooter-Paragon) #10** display Degree 4 · apply To All Above yes
> - **Attack** camo ✗ · range 999 · attack Through Walls yes
>   - **Weapon** cooldown 0.0325s
>     - **Emission** spread 180° · count 2
>     - **Projectile** pierce 5
>       - **Damage** damage 20 · max damage -1
>       - **Travel** speed 140 · lasts 0.25s
>       - **Bonus damage (Boss)** +30 damage vs Boss
>       - **Splits into** fraction 1 · pass On Collided With yes
>         - **Projectile (SubProjectile)** pierce 3
>           - **Damage** damage 10 · max damage -1
>           - **Travel** speed 120 · lasts 0.15s
>           - **Bonus damage (Boss)** +20 damage vs Boss
>         - **Emission** spread 360° · count 8
>   - **Weapon (WeaponInverse)** cooldown 0.0325s
>     - **Emission** spread 180° · count 2
>     - **Projectile** pierce 5
>       - **Damage** damage 20 · max damage -1
>       - **Travel** speed 140 · lasts 0.25s
>       - **Bonus damage (Boss)** +30 damage vs Boss
>       - **Splits into** fraction 1 · pass On Collided With yes
>         - **Projectile (SubProjectile)** pierce 3
>           - **Damage** damage 10 · max damage -1
>           - **Travel** speed 120 · lasts 0.15s
>           - **Bonus damage (Boss)** +20 damage vs Boss
>         - **Emission** spread 360° · count 8
> - **Ability (Eruption)** cooldown 20s
>   - **Activates attack** lasts 9.05s
>     - **Attack** camo ✓ · range 999 · attack Through Walls yes
>       - **Weapon** cooldown 1s
>         - **Projectile** pierce 80
>           - **Damage** damage 250 · max damage -1
>           - **Bonus damage (Boss)** +250 damage vs Boss
>           - **Lifetime** rounds 1 · lasts 0.1s
>   - **Eruption** projectile Lifespan Mult 2.5
> - **Ability (Meteor Impact)** cooldown 60s
>     - **Attack** camo ✗ · range ∞ · attack Through Walls yes
>       - **Weapon** cooldown 99999s
>         - **Projectile** max pierce 1 · pierce 1
>           - **Lifetime** lasts 0.6s
>             - **Projectile (Explosion)** pierce 500
>               - **Damage** damage 60000
>               - **Lifetime** rounds 1 · lasts 0.05s
>               - **Splits into** fraction 1 · pass On Collided With yes
>                 - **Projectile (HomingProjectile)** pierce 2
>                   - **Damage** damage 900
>                   - **Travel** speed 40 · lasts 50s
>                   - **Seeking** distance 2000 · track New Targets yes · max Seek Angle 360 · ignore Seek Angle yes · turn Rate 360
>                   - **AdoraTrackTarget** rotation 4 · minimum Speed 20 · maximum Speed 80 · acceleration 2 · accelerate In Angle 5 · start Decelerating If Angle Greater Than 20 · lasts 5s
>                   - **ClearHitBloons** every 0.5
>                 - **Emission** spread 360° · count 32
