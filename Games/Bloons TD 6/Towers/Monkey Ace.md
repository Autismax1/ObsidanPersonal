---
tags:
  - btd6/tower
  - btd6/tower/military
category: "Military"
cost: 800
cost_hard: 865
range: 22
damage: 1
pierce: 5
cooldown: 1.68
camo: false
cant_damage:
  - Lead
  - Frozen
path_1:
  - Rapid Fire
  - Lots More Darts
  - Fighter Plane
  - "Operation: Dart Storm"
  - Sky Shredder
path_2:
  - Exploding Pineapple
  - Spy Plane
  - Bomber Ace
  - Ground Zero
  - Tsar Bomba
path_3:
  - Sharper Darts
  - Centered Path
  - Neva-Miss Targeting
  - Spectre
  - Flying Fortress
paragon: "Goliath Doomship"
---

# Monkey Ace

[[Bloons TD 6]] › [[Towers]] · **Military** · game data v57.4

> [!summary] At a glance
> *Flies above the ground shooting volleys of high-pierce darts.*
> **Cost** **$800** · E $680 · H $865 · I $960 ([[Costs and XP|difficulty prices]])
> **Placed on** land · **Range** 22 · **Damage** 1 · **Pierce** 5 · **Cooldown** 1.68s · **Camo** ✗ · **Can't damage** Lead, Frozen ([[Damage and Immunities|types]])

%% col-start %%
%% col-break:50,b:blue-soft,sb:1,bc:blue %%
**Base stats** (0-0-0)
- **Tower** range 22
- **AttackAirUnit** camo ✗ · attack Through Walls yes
  - **Weapon** cooldown 1.68s
    - **Emission** spread 360° · count 8
    - **Projectile (MainProjectile)** pierce 5
      - **Damage** damage 1 · can't damage Lead, Frozen
      - **Travel** speed 120 · lasts 1.4s
  - **CirclePattern** display Count 30
  - **FigureEightPattern (FigureEight)** display Count 30 · use Tower Position yes
  - **FigureEightPattern (FigureInfinite)** rotated yes · display Count 30 · use Tower Position yes
  - **PathMovement** speed 60 · rotation 360 · bank Rotation 70 · bank Rotation Mul 0.45 · catch Up Speed 1.2 · take Off Time 1 · take Off Exponent 2.5 · take Off Anim Time 1.75 · take Off Scale 0.7 · take Off Scale Exponent 2.5 · take Off Pitch 45 · take Off Pitch Exponent 1
%% col-break:50,b:green-soft,sb:1,bc:green %%
**Upgrades** (Medium price, cumulative incl. tower)
- **Path 1** Rapid Fire $450 → Lots More Darts $550 → Fighter Plane $1,000 → Operation: Dart Storm $3,300 → Sky Shredder $42,500
  total for 500: $48,600
- **Path 2** Exploding Pineapple $200 → Spy Plane $350 → Bomber Ace $900 → Ground Zero $16,000 → Tsar Bomba $26,000
  total for 050: $44,250
- **Path 3** Sharper Darts $500 → Centered Path $550 → Neva-Miss Targeting $2,550 → Spectre $23,400 → Flying Fortress $90,000
  total for 005: $117,800
- **Paragon** [[#Paragon|Goliath Doomship]] $900,000
%% col-end %%

Stats below are each tier on its own path (crosspaths change them further; the game shows those). Values: range in game units, cooldown in seconds between attacks, speed in units/s. Read [[Reading Stat Blocks]] for the terms.

## Path 1

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 1 · Rapid Fire**
**$450** · E $385 · H $485 · I $540
Total $1,250 · XP to unlock 160
*Shoots faster than normal.*
%% col-break:68 %%
**Changes** (100)
- **AttackAirUnit › Weapon**: cooldown 1.68s → cooldown 1.26s
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 2 · Lots More Darts**
**$550** · E $470 · H $595 · I $660
Total $1,800 · XP to unlock 750
*Shoots 12 darts at a time.*
%% col-break:68 %%
**Changes** (200)
- **AttackAirUnit › Weapon › Emission**: count 8 → count 12
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 3 · Fighter Plane**
**$1,000** · E $850 · H $1,080 · I $1,200
Total $2,800 · XP to unlock 2,700
*Flies fast and launches anti-MOAB missiles.*
%% col-break:68 %%
**Changes** (300)
- new **AttackAirUnit (Attack)**: camo ✗ · attack Through Walls yes
- new **AttackAirUnit (Attack) › Weapon**: cooldown 1.26s
- new **AttackAirUnit (Attack) › Weapon › Emission**: spread 360° · count 12
- new **AttackAirUnit (Attack) › Weapon › Projectile (MainProjectile)**: pierce 5
- new **AttackAirUnit (Attack) › Weapon › Projectile (MainProjectile) › Damage**: damage 1 · can't damage Lead, Frozen
- new **AttackAirUnit (Attack) › Weapon › Projectile (MainProjectile) › Travel**: speed 120 · lasts 1.4s
- new **AttackAirUnit (Attack) › CirclePattern**: display Count 30
- new **AttackAirUnit (Attack) › FigureEightPattern (FigureEight)**: display Count 30 · use Tower Position yes
- new **AttackAirUnit (Attack) › FigureEightPattern (FigureInfinite)**: rotated yes · display Count 30 · use Tower Position yes
- new **AttackAirUnit (Anti-MoabMissile)**: camo ✗ · range ∞ · attack Through Walls yes
- new **AttackAirUnit (Anti-MoabMissile) › Weapon**: cooldown 3s
- new **AttackAirUnit (Anti-MoabMissile) › Weapon › Emission**: projectile Count 2 · rotate Projectile With Tower yes · spread Projectiles Across Markers yes
- new **AttackAirUnit (Anti-MoabMissile) › Weapon › Projectile**: max pierce 1 · pierce 1
- new **AttackAirUnit (Anti-MoabMissile) › Weapon › Projectile › FilterWithTag**: moab Tag yes · tag Moabs · has Moab Tag yes
- new **AttackAirUnit (Anti-MoabMissile) › Weapon › Projectile › Travel**: speed 25 · lasts 16.8s
- new **AttackAirUnit (Anti-MoabMissile) › Weapon › Projectile › Filter › FilterWithTag**: moab Tag yes · tag Moabs · has Moab Tag yes
- new **AttackAirUnit (Anti-MoabMissile) › Weapon › Projectile › Seeking**: distance ∞ · track New Targets yes · max Seek Angle 360 · ignore Seek Angle yes · turn Rate 25
- new **AttackAirUnit (Anti-MoabMissile) › Weapon › Projectile › Accelerate**: acceleration 160 · max Speed 400 · turn Rate Change 150 · max Turn Rate 500
- new **AttackAirUnit (Anti-MoabMissile) › Weapon › Projectile › On hit › Projectile (Explosion)**: pierce 4
- new **AttackAirUnit (Anti-MoabMissile) › Weapon › Projectile › On hit › Projectile (Explosion) › FilterWithTag**: moab Tag yes · tag Moabs · has Moab Tag yes
- new **AttackAirUnit (Anti-MoabMissile) › Weapon › Projectile › On hit › Projectile (Explosion) › Lifetime**: lasts 0.05s
- new **AttackAirUnit (Anti-MoabMissile) › Weapon › Projectile › On hit › Projectile (Explosion) › Damage**: damage 18 · can't damage Black
- new **AttackAirUnit (Anti-MoabMissile) › Weapon › Projectile › On hit › Projectile (Explosion) › Filter › FilterWithTag**: moab Tag yes · tag Moabs · has Moab Tag yes
- new **AttackAirUnit (Anti-MoabMissile) › Filter › FilterWithTag**: moab Tag yes · tag Moabs · has Moab Tag yes
- **AirUnit › PathMovement**: speed 60 → speed 75
- removed **AttackAirUnit**
- removed **AttackAirUnit › Weapon**
- removed **AttackAirUnit › Weapon › Emission**
- removed **AttackAirUnit › Weapon › Projectile (MainProjectile)**
- removed **AttackAirUnit › Weapon › Projectile (MainProjectile) › Damage**
- removed **AttackAirUnit › Weapon › Projectile (MainProjectile) › Travel**
- removed **AttackAirUnit › CirclePattern**
- removed **AttackAirUnit › FigureEightPattern (FigureEight)**
- removed **AttackAirUnit › FigureEightPattern (FigureInfinite)**

> [!abstract]- Full stats at 300
> - **Tower** range 22
> - **AttackAirUnit (Attack)** camo ✗ · attack Through Walls yes
>   - **Weapon** cooldown 1.26s
>     - **Emission** spread 360° · count 12
>     - **Projectile (MainProjectile)** pierce 5
>       - **Damage** damage 1 · can't damage Lead, Frozen
>       - **Travel** speed 120 · lasts 1.4s
>   - **CirclePattern** display Count 30
>   - **FigureEightPattern (FigureEight)** display Count 30 · use Tower Position yes
>   - **FigureEightPattern (FigureInfinite)** rotated yes · display Count 30 · use Tower Position yes
> - **AttackAirUnit (Anti-MoabMissile)** camo ✗ · range ∞ · attack Through Walls yes
>   - **Weapon** cooldown 3s
>     - **Emission** projectile Count 2 · rotate Projectile With Tower yes · spread Projectiles Across Markers yes
>     - **Projectile** max pierce 1 · pierce 1
>       - **FilterWithTag** moab Tag yes · tag Moabs · has Moab Tag yes
>       - **Travel** speed 25 · lasts 16.8s
>         - **FilterWithTag** moab Tag yes · tag Moabs · has Moab Tag yes
>       - **Seeking** distance ∞ · track New Targets yes · max Seek Angle 360 · ignore Seek Angle yes · turn Rate 25
>       - **Accelerate** acceleration 160 · max Speed 400 · turn Rate Change 150 · max Turn Rate 500
>         - **Projectile (Explosion)** pierce 4
>           - **FilterWithTag** moab Tag yes · tag Moabs · has Moab Tag yes
>           - **Lifetime** lasts 0.05s
>           - **Damage** damage 18 · can't damage Black
>             - **FilterWithTag** moab Tag yes · tag Moabs · has Moab Tag yes
>     - **FilterWithTag** moab Tag yes · tag Moabs · has Moab Tag yes
>   - **PathMovement** speed 75 · rotation 360 · bank Rotation 70 · bank Rotation Mul 0.45 · catch Up Speed 1.2 · take Off Time 1 · take Off Exponent 2.5 · take Off Anim Time 1.75 · take Off Scale 0.7 · take Off Scale Exponent 2.5 · take Off Pitch 45 · take Off Pitch Exponent 1
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 4 · Operation: Dart Storm**
**$3,300** · E $2,805 · H $3,565 · I $3,960
Total $6,100 · XP to unlock 8,000
*Shoots 16 darts per volley, and twice as fast.*
%% col-break:68 %%
**Changes** (400)
- **AttackAirUnit (Attack) › Weapon**: cooldown 1.26s → cooldown 0.63s
- **AttackAirUnit (Attack) › Weapon › Emission**: count 12 → count 16
- **AttackAirUnit (Anti-MoabMissile) › Weapon**: cooldown 3s → cooldown 1.5s
- **AttackAirUnit (Anti-MoabMissile) › Weapon › Projectile › On hit › Projectile (Explosion) › Damage**: damage 18 → damage 24
- **AirUnit › PathMovement**: bank Rotation 70 → bank Rotation 50

> [!abstract]- Full stats at 400
> - **Tower** range 22
> - **AttackAirUnit (Attack)** camo ✗ · attack Through Walls yes
>   - **Weapon** cooldown 0.63s
>     - **Emission** spread 360° · count 16
>     - **Projectile (MainProjectile)** pierce 5
>       - **Damage** damage 1 · can't damage Lead, Frozen
>       - **Travel** speed 120 · lasts 1.4s
>   - **CirclePattern** display Count 30
>   - **FigureEightPattern (FigureEight)** display Count 30 · use Tower Position yes
>   - **FigureEightPattern (FigureInfinite)** rotated yes · display Count 30 · use Tower Position yes
> - **AttackAirUnit (Anti-MoabMissile)** camo ✗ · range ∞ · attack Through Walls yes
>   - **Weapon** cooldown 1.5s
>     - **Emission** projectile Count 2 · rotate Projectile With Tower yes · spread Projectiles Across Markers yes
>     - **Projectile** max pierce 1 · pierce 1
>       - **FilterWithTag** moab Tag yes · tag Moabs · has Moab Tag yes
>       - **Travel** speed 25 · lasts 16.8s
>         - **FilterWithTag** moab Tag yes · tag Moabs · has Moab Tag yes
>       - **Seeking** distance ∞ · track New Targets yes · max Seek Angle 360 · ignore Seek Angle yes · turn Rate 25
>       - **Accelerate** acceleration 160 · max Speed 400 · turn Rate Change 150 · max Turn Rate 500
>         - **Projectile (Explosion)** pierce 4
>           - **FilterWithTag** moab Tag yes · tag Moabs · has Moab Tag yes
>           - **Lifetime** lasts 0.05s
>           - **Damage** damage 24 · can't damage Black
>             - **FilterWithTag** moab Tag yes · tag Moabs · has Moab Tag yes
>     - **FilterWithTag** moab Tag yes · tag Moabs · has Moab Tag yes
>   - **PathMovement** speed 75 · rotation 360 · bank Rotation 50 · bank Rotation Mul 0.45 · catch Up Speed 1.2 · take Off Time 1 · take Off Exponent 2.5 · take Off Anim Time 1.75 · take Off Scale 0.7 · take Off Scale Exponent 2.5 · take Off Pitch 45 · take Off Pitch Exponent 1
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 5 · Sky Shredder**
**$42,500** · E $36,125 · H $45,900 · I $51,000
Total $48,600 · XP to unlock 35,000
*The Bloons will wish they had never come.*
%% col-break:68 %%
**Changes** (500)
- **AttackAirUnit (Attack) › Weapon**: cooldown 0.63s → cooldown 0.315s
- **AttackAirUnit (Attack) › Weapon › Emission**: count 16 → count 32
- **AttackAirUnit (Attack) › Weapon › Projectile (MainProjectile)**: pierce 5 → pierce 8
- **AttackAirUnit (Attack) › Weapon › Projectile (MainProjectile) › Damage**: damage 1 → damage 3 · ~~can't damage Lead, Frozen~~
- **AttackAirUnit (Attack) › Weapon › Projectile (MainProjectile) › Travel**: speed 120 → speed 360
- new **AttackAirUnit (Attack) › Weapon › Projectile (MainProjectile) › Bonus damage (Ceramic)**: +2 damage vs Ceramic
- **AttackAirUnit (Anti-MoabMissile) › Weapon › Projectile › On hit › Projectile (Explosion)**: pierce 4 → pierce 5
- **AttackAirUnit (Anti-MoabMissile) › Weapon › Projectile › On hit › Projectile (Explosion) › Damage**: damage 24 → damage 150 · ~~can't damage Black~~
- new **AttackAirUnit (Anti-MoabMissile) › Weapon › Projectile › On hit › Projectile (Explosion) › Bonus damage (Ceramic)**: +2 damage vs Ceramic

> [!abstract]- Full stats at 500
> - **Tower** range 22
> - **AttackAirUnit (Attack)** camo ✗ · attack Through Walls yes
>   - **Weapon** cooldown 0.315s
>     - **Emission** spread 360° · count 32
>     - **Projectile (MainProjectile)** pierce 8
>       - **Damage** damage 3
>       - **Travel** speed 360 · lasts 1.4s
>       - **Bonus damage (Ceramic)** +2 damage vs Ceramic
>   - **CirclePattern** display Count 30
>   - **FigureEightPattern (FigureEight)** display Count 30 · use Tower Position yes
>   - **FigureEightPattern (FigureInfinite)** rotated yes · display Count 30 · use Tower Position yes
> - **AttackAirUnit (Anti-MoabMissile)** camo ✗ · range ∞ · attack Through Walls yes
>   - **Weapon** cooldown 1.5s
>     - **Emission** projectile Count 2 · rotate Projectile With Tower yes · spread Projectiles Across Markers yes
>     - **Projectile** max pierce 1 · pierce 1
>       - **FilterWithTag** moab Tag yes · tag Moabs · has Moab Tag yes
>       - **Travel** speed 25 · lasts 16.8s
>         - **FilterWithTag** moab Tag yes · tag Moabs · has Moab Tag yes
>       - **Seeking** distance ∞ · track New Targets yes · max Seek Angle 360 · ignore Seek Angle yes · turn Rate 25
>       - **Accelerate** acceleration 160 · max Speed 400 · turn Rate Change 150 · max Turn Rate 500
>         - **Projectile (Explosion)** pierce 5
>           - **FilterWithTag** moab Tag yes · tag Moabs · has Moab Tag yes
>           - **Lifetime** lasts 0.05s
>           - **Damage** damage 150
>             - **FilterWithTag** moab Tag yes · tag Moabs · has Moab Tag yes
>           - **Bonus damage (Ceramic)** +2 damage vs Ceramic
>     - **FilterWithTag** moab Tag yes · tag Moabs · has Moab Tag yes
>   - **PathMovement** speed 75 · rotation 360 · bank Rotation 50 · bank Rotation Mul 0.45 · catch Up Speed 1.2 · take Off Time 1 · take Off Exponent 2.5 · take Off Anim Time 1.75 · take Off Scale 0.7 · take Off Scale Exponent 2.5 · take Off Pitch 45 · take Off Pitch Exponent 1
%% col-end %%

## Path 2

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 1 · Exploding Pineapple**
**$200** · E $170 · H $215 · I $240
Total $1,000 · XP to unlock 120
*Drops pineapples to the ground that explode violently after a few seconds. Ace's explosive attacks are improved.*
%% col-break:68 %%
**Changes** (010)
- new **AttackAirUnit (Attack)**: camo ✗ · attack Through Walls yes
- new **AttackAirUnit (Attack) › Weapon**: cooldown 1.68s
- new **AttackAirUnit (Attack) › Weapon › Emission**: spread 360° · count 8
- new **AttackAirUnit (Attack) › Weapon › Projectile (MainProjectile)**: pierce 5
- new **AttackAirUnit (Attack) › Weapon › Projectile (MainProjectile) › Damage**: damage 1 · can't damage Lead, Frozen
- new **AttackAirUnit (Attack) › Weapon › Projectile (MainProjectile) › Travel**: speed 120 · lasts 1.4s
- new **AttackAirUnit (Attack) › CirclePattern**: display Count 30
- new **AttackAirUnit (Attack) › FigureEightPattern (FigureEight)**: display Count 30 · use Tower Position yes
- new **AttackAirUnit (Attack) › FigureEightPattern (FigureInfinite)**: rotated yes · display Count 30 · use Tower Position yes
- new **AttackAirUnit (PineappleBombs)**: camo ✓ · range ∞
- new **AttackAirUnit (PineappleBombs) › Weapon (PineappleWeapon)**: cooldown 1.6s
- new **AttackAirUnit (PineappleBombs) › Weapon (PineappleWeapon) › Projectile**: pierce 1
- new **AttackAirUnit (PineappleBombs) › Weapon (PineappleWeapon) › Projectile › Splits into**: fraction 1
- new **AttackAirUnit (PineappleBombs) › Weapon (PineappleWeapon) › Projectile › Splits into › Projectile (Explosion)**: pierce 20
- new **AttackAirUnit (PineappleBombs) › Weapon (PineappleWeapon) › Projectile › Splits into › Projectile (Explosion) › Lifetime**: lasts 0.05s
- new **AttackAirUnit (PineappleBombs) › Weapon (PineappleWeapon) › Projectile › Splits into › Projectile (Explosion) › Damage**: damage 1 · can't damage Black
- new **AttackAirUnit (PineappleBombs) › Weapon (PineappleWeapon) › Projectile › FallToGround**: time To Take 2 · ground Offset 25
- new **AttackAirUnit (PineappleBombs) › Weapon (PineappleWeapon) › Projectile › Lifetime**: lasts 2s
- removed **AttackAirUnit**
- removed **AttackAirUnit › Weapon**
- removed **AttackAirUnit › Weapon › Emission**
- removed **AttackAirUnit › Weapon › Projectile (MainProjectile)**
- removed **AttackAirUnit › Weapon › Projectile (MainProjectile) › Damage**
- removed **AttackAirUnit › Weapon › Projectile (MainProjectile) › Travel**
- removed **AttackAirUnit › CirclePattern**
- removed **AttackAirUnit › FigureEightPattern (FigureEight)**
- removed **AttackAirUnit › FigureEightPattern (FigureInfinite)**
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 2 · Spy Plane**
**$350** · E $300 · H $380 · I $420
Total $1,350 · XP to unlock 600
*Allows Monkey Ace to hit Camo Bloons and do more damage to them.*
%% col-break:68 %%
**Changes** (020)
- **AttackAirUnit (Attack)**: camo ✗ → camo ✓
- **AttackAirUnit (Attack) › Weapon › Projectile (MainProjectile) › Bonus damage (Camo)**: +1 damage vs Camo
- **AttackAirUnit (PineappleBombs) › Weapon (PineappleWeapon) › Projectile › Splits into › Projectile (Explosion) › Bonus damage (Camo)**: +1 damage vs Camo
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 3 · Bomber Ace**
**$900** · E $765 · H $970 · I $1,080
Total $2,250 · XP to unlock 2,500
*Drops a line of bombs when crossing the Bloon track.*
%% col-break:68 %%
**Changes** (030)
- new **AttackAirUnit (PineappleBombs) › Weapon (PineappleWeapon) › EmissionOverTime**: count 4 · time Between 0.17
- **AttackAirUnit (PineappleBombs) › Weapon (PineappleWeapon) › Projectile › Splits into › Projectile (Explosion) › Damage**: damage 1 → damage 3
- **AttackAirUnit (PineappleBombs) › Weapon (PineappleWeapon) › Projectile › Splits into › Projectile (Explosion) › Bonus damage (Camo)**: +1 damage vs Camo → +3 damage vs Camo
- **AttackAirUnit (PineappleBombs) › Weapon (PineappleWeapon) › Projectile › FallToGround**: expire On Contact yes · ~~ground Offset 25~~
- new **AttackAirUnit (PineappleBombs) › Weapon (PineappleWeapon) › CheckAirUnitOverTrack**: future Time 0.2
- removed **AttackAirUnit (PineappleBombs) › Weapon (PineappleWeapon) › Projectile › Lifetime**

> [!abstract]- Full stats at 030
> - **Tower** range 22
> - **AttackAirUnit (Attack)** camo ✓ · attack Through Walls yes
>   - **Weapon** cooldown 1.68s
>     - **Emission** spread 360° · count 8
>     - **Projectile (MainProjectile)** pierce 5
>       - **Damage** damage 1 · can't damage Lead, Frozen
>       - **Travel** speed 120 · lasts 1.4s
>       - **Bonus damage (Camo)** +1 damage vs Camo
>   - **CirclePattern** display Count 30
>   - **FigureEightPattern (FigureEight)** display Count 30 · use Tower Position yes
>   - **FigureEightPattern (FigureInfinite)** rotated yes · display Count 30 · use Tower Position yes
> - **AttackAirUnit (PineappleBombs)** camo ✓ · range ∞
>   - **Weapon (PineappleWeapon)** cooldown 1.6s
>     - **EmissionOverTime** count 4 · time Between 0.17
>     - **Projectile** pierce 1
>       - **Splits into** fraction 1
>         - **Projectile (Explosion)** pierce 20
>           - **Lifetime** lasts 0.05s
>           - **Damage** damage 3 · can't damage Black
>           - **Bonus damage (Camo)** +3 damage vs Camo
>       - **FallToGround** time To Take 2 · expire On Contact yes
>     - **CheckAirUnitOverTrack** future Time 0.2
>   - **PathMovement** speed 60 · rotation 360 · bank Rotation 70 · bank Rotation Mul 0.45 · catch Up Speed 1.2 · take Off Time 1 · take Off Exponent 2.5 · take Off Anim Time 1.75 · take Off Scale 0.7 · take Off Scale Exponent 2.5 · take Off Pitch 45 · take Off Pitch Exponent 1
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 4 · Ground Zero**
**$16,000** · E $13,600 · H $17,280 · I $19,200
Total $18,250 · XP to unlock 15,000
*Bomb damage increased significantly. Ground Zero Ability: Drops a huge bomb that destroys most things on screen.*
%% col-break:68 %%
**Changes** (040)
- **AttackAirUnit (PineappleBombs) › Weapon (PineappleWeapon) › Projectile › Splits into › Projectile (Explosion)**: pierce 20 → pierce 40
- **AttackAirUnit (PineappleBombs) › Weapon (PineappleWeapon) › Projectile › Splits into › Projectile (Explosion) › Damage**: damage 3 → damage 15
- **AttackAirUnit (PineappleBombs) › Weapon (PineappleWeapon) › Projectile › Splits into › Projectile (Explosion) › Bonus damage (Camo)**: +3 damage vs Camo → +15 damage vs Camo
- **AirUnit › PathMovement**: bank Rotation 70 → bank Rotation 60
- new **Ability (Ground Zero)**: cooldown 35s
- new **Ability (Ground Zero) › Activates attack › AttackAirUnit**: camo ✓ · attack Through Walls yes
- new **Ability (Ground Zero) › Activates attack › AttackAirUnit › Weapon**: cooldown 99999s
- new **Ability (Ground Zero) › Activates attack › AttackAirUnit › Weapon › Projectile**: max pierce 1 · pierce 1
- new **Ability (Ground Zero) › Activates attack › AttackAirUnit › Weapon › Projectile › Lifetime**: rounds ∞ · lasts 0.7s
- new **Ability (Ground Zero) › Activates attack › AttackAirUnit › Weapon › Projectile › On expire › Projectile (Explosion)**: pierce 2000
- new **Ability (Ground Zero) › Activates attack › AttackAirUnit › Weapon › Projectile › On expire › Projectile (Explosion) › Damage**: damage 700 · override Distribute Blocker yes
- new **Ability (Ground Zero) › Activates attack › AttackAirUnit › Weapon › Projectile › On expire › Projectile (Explosion) › Lifetime**: lasts 0.05s
- new **Ability (Ground Zero) › Activates attack › AttackAirUnit › Weapon › Projectile › On expire › Projectile (Explosion) › Bonus damage (Camo)**: +700 damage vs Camo

> [!abstract]- Full stats at 040
> - **Tower** range 22
> - **AttackAirUnit (Attack)** camo ✓ · attack Through Walls yes
>   - **Weapon** cooldown 1.68s
>     - **Emission** spread 360° · count 8
>     - **Projectile (MainProjectile)** pierce 5
>       - **Damage** damage 1 · can't damage Lead, Frozen
>       - **Travel** speed 120 · lasts 1.4s
>       - **Bonus damage (Camo)** +1 damage vs Camo
>   - **CirclePattern** display Count 30
>   - **FigureEightPattern (FigureEight)** display Count 30 · use Tower Position yes
>   - **FigureEightPattern (FigureInfinite)** rotated yes · display Count 30 · use Tower Position yes
> - **AttackAirUnit (PineappleBombs)** camo ✓ · range ∞
>   - **Weapon (PineappleWeapon)** cooldown 1.6s
>     - **EmissionOverTime** count 4 · time Between 0.17
>     - **Projectile** pierce 1
>       - **Splits into** fraction 1
>         - **Projectile (Explosion)** pierce 40
>           - **Lifetime** lasts 0.05s
>           - **Damage** damage 15 · can't damage Black
>           - **Bonus damage (Camo)** +15 damage vs Camo
>       - **FallToGround** time To Take 2 · expire On Contact yes
>     - **CheckAirUnitOverTrack** future Time 0.2
>   - **PathMovement** speed 60 · rotation 360 · bank Rotation 60 · bank Rotation Mul 0.45 · catch Up Speed 1.2 · take Off Time 1 · take Off Exponent 2.5 · take Off Anim Time 1.75 · take Off Scale 0.7 · take Off Scale Exponent 2.5 · take Off Pitch 45 · take Off Pitch Exponent 1
> - **Ability (Ground Zero)** cooldown 35s
>     - **AttackAirUnit** camo ✓ · attack Through Walls yes
>       - **Weapon** cooldown 99999s
>         - **Projectile** max pierce 1 · pierce 1
>           - **Lifetime** rounds ∞ · lasts 0.7s
>             - **Projectile (Explosion)** pierce 2000
>               - **Damage** damage 700 · override Distribute Blocker yes
>               - **Lifetime** lasts 0.05s
>               - **Bonus damage (Camo)** +700 damage vs Camo
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 5 · Tsar Bomba**
**$26,000** · E $22,100 · H $28,080 · I $31,200
Total $44,250 · XP to unlock 30,000
*A very, very large bomb. Someone put a stop to this craziness!*
%% col-break:68 %%
**Changes** (050)
- **AttackAirUnit (PineappleBombs) › Weapon (PineappleWeapon) › Projectile › Splits into › Projectile (Explosion) › Damage**: damage 15 → damage 20
- **AttackAirUnit (PineappleBombs) › Weapon (PineappleWeapon) › Projectile › Splits into › Projectile (Explosion) › Bonus damage (Camo)**: +15 damage vs Camo → +20 damage vs Camo
- new **AttackAirUnit (PineappleBombs) › Weapon (PineappleWeapon) › Projectile › Splits into › Projectile (Explosion) › Bonus damage (Ceramic)**: +10 damage vs Ceramic
- new **Ability (Tsar Bomba)**: cooldown 35s
- new **Ability (Tsar Bomba) › Activates attack › AttackAirUnit**: camo ✓ · attack Through Walls yes
- new **Ability (Tsar Bomba) › Activates attack › AttackAirUnit › Weapon**: cooldown 99999s
- new **Ability (Tsar Bomba) › Activates attack › AttackAirUnit › Weapon › Projectile**: max pierce 1 · pierce 1
- new **Ability (Tsar Bomba) › Activates attack › AttackAirUnit › Weapon › Projectile › Lifetime**: rounds ∞ · lasts 0.7s
- new **Ability (Tsar Bomba) › Activates attack › AttackAirUnit › Weapon › Projectile › On expire › Projectile (Explosion)**: pierce 5000
- new **Ability (Tsar Bomba) › Activates attack › AttackAirUnit › Weapon › Projectile › On expire › Projectile (Explosion) › Damage**: damage 3000 · override Distribute Blocker yes
- new **Ability (Tsar Bomba) › Activates attack › AttackAirUnit › Weapon › Projectile › On expire › Projectile (Explosion) › Lifetime**: lasts 0.05s
- new **Ability (Tsar Bomba) › Activates attack › AttackAirUnit › Weapon › Projectile › On expire › Projectile (Explosion) › Slow**: layers ∞ · lasts 8s
- new **Ability (Tsar Bomba) › Activates attack › AttackAirUnit › Weapon › Projectile › On expire › Projectile (Explosion) › Bonus damage (Camo)**: +3000 damage vs Camo
- removed **Ability (Ground Zero)**
- removed **Ability (Ground Zero) › Activates attack › AttackAirUnit**
- removed **Ability (Ground Zero) › Activates attack › AttackAirUnit › Weapon**
- removed **Ability (Ground Zero) › Activates attack › AttackAirUnit › Weapon › Projectile**
- removed **Ability (Ground Zero) › Activates attack › AttackAirUnit › Weapon › Projectile › Lifetime**
- removed **Ability (Ground Zero) › Activates attack › AttackAirUnit › Weapon › Projectile › On expire › Projectile (Explosion)**
- removed **Ability (Ground Zero) › Activates attack › AttackAirUnit › Weapon › Projectile › On expire › Projectile (Explosion) › Damage**
- removed **Ability (Ground Zero) › Activates attack › AttackAirUnit › Weapon › Projectile › On expire › Projectile (Explosion) › Lifetime**
- removed **Ability (Ground Zero) › Activates attack › AttackAirUnit › Weapon › Projectile › On expire › Projectile (Explosion) › Bonus damage (Camo)**

> [!abstract]- Full stats at 050
> - **Tower** range 22
> - **AttackAirUnit (Attack)** camo ✓ · attack Through Walls yes
>   - **Weapon** cooldown 1.68s
>     - **Emission** spread 360° · count 8
>     - **Projectile (MainProjectile)** pierce 5
>       - **Damage** damage 1 · can't damage Lead, Frozen
>       - **Travel** speed 120 · lasts 1.4s
>       - **Bonus damage (Camo)** +1 damage vs Camo
>   - **CirclePattern** display Count 30
>   - **FigureEightPattern (FigureEight)** display Count 30 · use Tower Position yes
>   - **FigureEightPattern (FigureInfinite)** rotated yes · display Count 30 · use Tower Position yes
> - **AttackAirUnit (PineappleBombs)** camo ✓ · range ∞
>   - **Weapon (PineappleWeapon)** cooldown 1.6s
>     - **EmissionOverTime** count 4 · time Between 0.17
>     - **Projectile** pierce 1
>       - **Splits into** fraction 1
>         - **Projectile (Explosion)** pierce 40
>           - **Lifetime** lasts 0.05s
>           - **Damage** damage 20 · can't damage Black
>           - **Bonus damage (Camo)** +20 damage vs Camo
>           - **Bonus damage (Ceramic)** +10 damage vs Ceramic
>       - **FallToGround** time To Take 2 · expire On Contact yes
>     - **CheckAirUnitOverTrack** future Time 0.2
>   - **PathMovement** speed 60 · rotation 360 · bank Rotation 60 · bank Rotation Mul 0.45 · catch Up Speed 1.2 · take Off Time 1 · take Off Exponent 2.5 · take Off Anim Time 1.75 · take Off Scale 0.7 · take Off Scale Exponent 2.5 · take Off Pitch 45 · take Off Pitch Exponent 1
> - **Ability (Tsar Bomba)** cooldown 35s
>     - **AttackAirUnit** camo ✓ · attack Through Walls yes
>       - **Weapon** cooldown 99999s
>         - **Projectile** max pierce 1 · pierce 1
>           - **Lifetime** rounds ∞ · lasts 0.7s
>             - **Projectile (Explosion)** pierce 5000
>               - **Damage** damage 3000 · override Distribute Blocker yes
>               - **Lifetime** lasts 0.05s
>               - **Slow** layers ∞ · lasts 8s
>               - **Bonus damage (Camo)** +3000 damage vs Camo
%% col-end %%

## Path 3

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 1 · Sharper Darts**
**$500** · E $425 · H $540 · I $600
Total $1,300 · XP to unlock 160
*Darts can pop 8 Bloons each.*
%% col-break:68 %%
**Changes** (001)
- **AttackAirUnit › Weapon › Projectile (MainProjectile)**: pierce 5 → pierce 8
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 2 · Centered Path**
**$550** · E $470 · H $595 · I $660
Total $1,850 · XP to unlock 600
*New central flight path for maximum map coverage.*
%% col-break:68 %%
**Changes** (002)
- new **AttackAirUnit › CenterElipsePattern**: width Radius 90 · height Radius 90 · display Count 30 · can Select Point yes
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 3 · Neva-Miss Targeting**
**$2,550** · E $2,170 · H $2,755 · I $3,060
Total $4,400 · XP to unlock 3,000
*Darts automatically seek out and pop Bloons by themselves.*
%% col-break:68 %%
**Changes** (003)
- **AttackAirUnit › Weapon › Projectile (MainProjectile) › Travel**: speed 120 → speed 180 · lasts 1.4s → lasts 3.333s
- new **AttackAirUnit › Weapon › Projectile (MainProjectile) › AdoraTrackTarget**: rotation 9 · minimum Speed 20 · maximum Speed 350 · acceleration 50 · accelerate In Angle 1 · start Decelerating If Angle Greater Than 30 · lasts 1s

> [!abstract]- Full stats at 003
> - **Tower** range 22
> - **AttackAirUnit** camo ✗ · attack Through Walls yes
>   - **Weapon** cooldown 1.68s
>     - **Emission** spread 360° · count 8
>     - **Projectile (MainProjectile)** pierce 8
>       - **Damage** damage 1 · can't damage Lead, Frozen
>       - **Travel** speed 180 · lasts 3.333s
>       - **AdoraTrackTarget** rotation 9 · minimum Speed 20 · maximum Speed 350 · acceleration 50 · accelerate In Angle 1 · start Decelerating If Angle Greater Than 30 · lasts 1s
>   - **CirclePattern** display Count 30
>   - **FigureEightPattern (FigureEight)** display Count 30 · use Tower Position yes
>   - **FigureEightPattern (FigureInfinite)** rotated yes · display Count 30 · use Tower Position yes
>   - **CenterElipsePattern** width Radius 90 · height Radius 90 · display Count 30 · can Select Point yes
>   - **PathMovement** speed 60 · rotation 360 · bank Rotation 70 · bank Rotation Mul 0.45 · catch Up Speed 1.2 · take Off Time 1 · take Off Exponent 2.5 · take Off Anim Time 1.75 · take Off Scale 0.7 · take Off Scale Exponent 2.5 · take Off Pitch 45 · take Off Pitch Exponent 1
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 4 · Spectre**
**$23,400** · E $19,890 · H $25,270 · I $28,080
Total $27,800 · XP to unlock 19,000
*Rapidly fires darts and bombs, dominating most Bloon types easily.*
%% col-break:68 %%
**Changes** (004)
- new **AttackAirUnit (SpectreAttack)**: camo ✗ · range 600 · attack Through Walls yes
- new **AttackAirUnit (SpectreAttack) › Weapon**: cooldown 0.06s
- new **AttackAirUnit (SpectreAttack) › Weapon › Projectile (SpectreDartProjectile)**: pierce 4
- new **AttackAirUnit (SpectreAttack) › Weapon › Projectile (SpectreDartProjectile) › Damage**: damage 6 · can't damage Lead, Frozen
- new **AttackAirUnit (SpectreAttack) › Weapon › Projectile (SpectreDartProjectile) › Travel**: speed 400 · lasts 1.125s
- new **AttackAirUnit (SpectreAttack) › Weapon › Projectile (SpectreDartProjectile) › Seeking**: distance ∞ · max Seek Angle 30 · turn Rate ∞
- new **AttackAirUnit (SpectreAttack) › Weapon › AlternateProjectile**: every 2
- new **AttackAirUnit (SpectreAttack) › Weapon › AlternateProjectile › Projectile (BombProjectile)**: max pierce 1 · pierce 1
- new **AttackAirUnit (SpectreAttack) › Weapon › AlternateProjectile › Projectile (BombProjectile) › Travel**: speed 300 · lasts 2s
- new **AttackAirUnit (SpectreAttack) › Weapon › AlternateProjectile › Projectile (BombProjectile) › On hit › Projectile (BombExplosion)**: pierce 20
- new **AttackAirUnit (SpectreAttack) › Weapon › AlternateProjectile › Projectile (BombProjectile) › On hit › Projectile (BombExplosion) › Lifetime**: lasts 0.05s
- new **AttackAirUnit (SpectreAttack) › Weapon › AlternateProjectile › Projectile (BombProjectile) › On hit › Projectile (BombExplosion) › Damage**: damage 3 · can't damage Black
- new **AttackAirUnit (SpectreAttack) › Weapon › AlternateProjectile › Projectile (BombProjectile) › On hit › Projectile (BombExplosion) › Bonus damage (Ceramic)**: +4 damage vs Ceramic
- new **AttackAirUnit (SpectreAttack) › Weapon › AlternateProjectile › Projectile (BombProjectile) › Seeking**: distance ∞ · max Seek Angle 45 · ignore Seek Angle yes · turn Rate 45
- new **AttackAirUnit (Attack)**: camo ✗ · attack Through Walls yes
- new **AttackAirUnit (Attack) › Weapon**: cooldown 1.68s
- new **AttackAirUnit (Attack) › Weapon › Emission**: spread 360° · count 8
- new **AttackAirUnit (Attack) › Weapon › Projectile (MainProjectile)**: pierce 8
- new **AttackAirUnit (Attack) › Weapon › Projectile (MainProjectile) › Damage**: damage 3 · can't damage Lead, Frozen
- new **AttackAirUnit (Attack) › Weapon › Projectile (MainProjectile) › Travel**: speed 180 · lasts 5s
- new **AttackAirUnit (Attack) › Weapon › Projectile (MainProjectile) › AdoraTrackTarget**: rotation 9 · minimum Speed 20 · maximum Speed 350 · acceleration 50 · accelerate In Angle 1 · start Decelerating If Angle Greater Than 30 · lasts 1s
- new **AttackAirUnit (Attack) › CirclePattern**: display Count 30
- new **AttackAirUnit (Attack) › FigureEightPattern (FigureEight)**: display Count 30 · use Tower Position yes
- new **AttackAirUnit (Attack) › FigureEightPattern (FigureInfinite)**: rotated yes · display Count 30 · use Tower Position yes
- new **AttackAirUnit (Attack) › CenterElipsePattern**: width Radius 90 · height Radius 90 · display Count 30 · can Select Point yes
- **AirUnit › PathMovement**: bank Rotation 70 → bank Rotation 50
- removed **AttackAirUnit**
- removed **AttackAirUnit › Weapon**
- removed **AttackAirUnit › Weapon › Emission**
- removed **AttackAirUnit › Weapon › Projectile (MainProjectile)**
- removed **AttackAirUnit › Weapon › Projectile (MainProjectile) › Damage**
- removed **AttackAirUnit › Weapon › Projectile (MainProjectile) › Travel**
- removed **AttackAirUnit › Weapon › Projectile (MainProjectile) › AdoraTrackTarget**
- removed **AttackAirUnit › CirclePattern**
- removed **AttackAirUnit › FigureEightPattern (FigureEight)**
- removed **AttackAirUnit › FigureEightPattern (FigureInfinite)**
- removed **AttackAirUnit › CenterElipsePattern**

> [!abstract]- Full stats at 004
> - **Tower** range 22
> - **AttackAirUnit (SpectreAttack)** camo ✗ · range 600 · attack Through Walls yes
>   - **Weapon** cooldown 0.06s
>     - **Projectile (SpectreDartProjectile)** pierce 4
>       - **Damage** damage 6 · can't damage Lead, Frozen
>       - **Travel** speed 400 · lasts 1.125s
>       - **Seeking** distance ∞ · max Seek Angle 30 · turn Rate ∞
>     - **AlternateProjectile** every 2
>       - **Projectile (BombProjectile)** max pierce 1 · pierce 1
>         - **Travel** speed 300 · lasts 2s
>           - **Projectile (BombExplosion)** pierce 20
>             - **Lifetime** lasts 0.05s
>             - **Damage** damage 3 · can't damage Black
>             - **Bonus damage (Ceramic)** +4 damage vs Ceramic
>         - **Seeking** distance ∞ · max Seek Angle 45 · ignore Seek Angle yes · turn Rate 45
> - **AttackAirUnit (Attack)** camo ✗ · attack Through Walls yes
>   - **Weapon** cooldown 1.68s
>     - **Emission** spread 360° · count 8
>     - **Projectile (MainProjectile)** pierce 8
>       - **Damage** damage 3 · can't damage Lead, Frozen
>       - **Travel** speed 180 · lasts 5s
>       - **AdoraTrackTarget** rotation 9 · minimum Speed 20 · maximum Speed 350 · acceleration 50 · accelerate In Angle 1 · start Decelerating If Angle Greater Than 30 · lasts 1s
>   - **CirclePattern** display Count 30
>   - **FigureEightPattern (FigureEight)** display Count 30 · use Tower Position yes
>   - **FigureEightPattern (FigureInfinite)** rotated yes · display Count 30 · use Tower Position yes
>   - **CenterElipsePattern** width Radius 90 · height Radius 90 · display Count 30 · can Select Point yes
>   - **PathMovement** speed 60 · rotation 360 · bank Rotation 50 · bank Rotation Mul 0.45 · catch Up Speed 1.2 · take Off Time 1 · take Off Exponent 2.5 · take Off Anim Time 1.75 · take Off Scale 0.7 · take Off Scale Exponent 2.5 · take Off Pitch 45 · take Off Pitch Exponent 1
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 5 · Flying Fortress**
**$90,000** · E $76,500 · H $97,200 · I $108,000
Total $117,800 · XP to unlock 45,000
*This is a BIG plane.*
%% col-break:68 %%
**Changes** (005)
- **AttackAirUnit (SpectreAttack) › Weapon**: cooldown 0.06s → cooldown 0.04s
- **AttackAirUnit (SpectreAttack) › Weapon › Projectile (SpectreDartProjectile) › Damage**: ~~can't damage Lead, Frozen~~
- new **AttackAirUnit (SpectreAttack) › Weapon › Projectile (SpectreDartProjectile) › Bonus damage (Moabs)**: +14 damage vs Moabs
- **AttackAirUnit (SpectreAttack) › Weapon › AlternateProjectile › Projectile (BombProjectile) › On hit › Projectile (BombExplosion)**: pierce 20 → pierce 30
- **AttackAirUnit (SpectreAttack) › Weapon › AlternateProjectile › Projectile (BombProjectile) › On hit › Projectile (BombExplosion) › Damage**: damage 3 → damage 5 · ~~can't damage Black~~
- new **AttackAirUnit (SpectreAttackCenter)**: camo ✗ · range 600 · attack Through Walls yes
- new **AttackAirUnit (SpectreAttackCenter) › Weapon**: cooldown 0.04s
- new **AttackAirUnit (SpectreAttackCenter) › Weapon › Projectile (SpectreDartProjectile)**: pierce 4
- new **AttackAirUnit (SpectreAttackCenter) › Weapon › Projectile (SpectreDartProjectile) › Damage**: damage 6
- new **AttackAirUnit (SpectreAttackCenter) › Weapon › Projectile (SpectreDartProjectile) › Travel**: speed 400 · lasts 1.5s
- new **AttackAirUnit (SpectreAttackCenter) › Weapon › Projectile (SpectreDartProjectile) › Seeking**: distance ∞ · max Seek Angle 30 · turn Rate ∞
- new **AttackAirUnit (SpectreAttackCenter) › Weapon › Projectile (SpectreDartProjectile) › Bonus damage (Moabs)**: +14 damage vs Moabs
- new **AttackAirUnit (SpectreAttackCenter) › Weapon › AlternateProjectile**: every 2
- new **AttackAirUnit (SpectreAttackCenter) › Weapon › AlternateProjectile › Projectile (BombProjectile)**: max pierce 1 · pierce 1
- new **AttackAirUnit (SpectreAttackCenter) › Weapon › AlternateProjectile › Projectile (BombProjectile) › Travel**: speed 300 · lasts 2s
- new **AttackAirUnit (SpectreAttackCenter) › Weapon › AlternateProjectile › Projectile (BombProjectile) › On hit › Projectile (BombExplosion)**: pierce 30
- new **AttackAirUnit (SpectreAttackCenter) › Weapon › AlternateProjectile › Projectile (BombProjectile) › On hit › Projectile (BombExplosion) › Lifetime**: lasts 0.05s
- new **AttackAirUnit (SpectreAttackCenter) › Weapon › AlternateProjectile › Projectile (BombProjectile) › On hit › Projectile (BombExplosion) › Damage**: damage 5
- new **AttackAirUnit (SpectreAttackCenter) › Weapon › AlternateProjectile › Projectile (BombProjectile) › On hit › Projectile (BombExplosion) › Bonus damage (Ceramic)**: +4 damage vs Ceramic
- new **AttackAirUnit (SpectreAttackCenter) › Weapon › AlternateProjectile › Projectile (BombProjectile) › Seeking**: distance ∞ · max Seek Angle 45 · ignore Seek Angle yes · turn Rate 45
- new **AttackAirUnit (SpectreAttackRear)**: camo ✗ · range 600 · attack Through Walls yes
- new **AttackAirUnit (SpectreAttackRear) › Weapon**: cooldown 0.04s
- new **AttackAirUnit (SpectreAttackRear) › Weapon › Projectile (SpectreDartProjectile)**: pierce 4
- new **AttackAirUnit (SpectreAttackRear) › Weapon › Projectile (SpectreDartProjectile) › Damage**: damage 6
- new **AttackAirUnit (SpectreAttackRear) › Weapon › Projectile (SpectreDartProjectile) › Travel**: speed 400 · lasts 1.5s
- new **AttackAirUnit (SpectreAttackRear) › Weapon › Projectile (SpectreDartProjectile) › Seeking**: distance ∞ · max Seek Angle 30 · turn Rate ∞
- new **AttackAirUnit (SpectreAttackRear) › Weapon › Projectile (SpectreDartProjectile) › Bonus damage (Moabs)**: +14 damage vs Moabs
- new **AttackAirUnit (SpectreAttackRear) › Weapon › AlternateProjectile**: every 2
- new **AttackAirUnit (SpectreAttackRear) › Weapon › AlternateProjectile › Projectile (BombProjectile)**: max pierce 1 · pierce 1
- new **AttackAirUnit (SpectreAttackRear) › Weapon › AlternateProjectile › Projectile (BombProjectile) › Travel**: speed 300 · lasts 2s
- new **AttackAirUnit (SpectreAttackRear) › Weapon › AlternateProjectile › Projectile (BombProjectile) › On hit › Projectile (BombExplosion)**: pierce 30
- new **AttackAirUnit (SpectreAttackRear) › Weapon › AlternateProjectile › Projectile (BombProjectile) › On hit › Projectile (BombExplosion) › Lifetime**: lasts 0.05s
- new **AttackAirUnit (SpectreAttackRear) › Weapon › AlternateProjectile › Projectile (BombProjectile) › On hit › Projectile (BombExplosion) › Damage**: damage 5
- new **AttackAirUnit (SpectreAttackRear) › Weapon › AlternateProjectile › Projectile (BombProjectile) › On hit › Projectile (BombExplosion) › Bonus damage (Ceramic)**: +4 damage vs Ceramic
- new **AttackAirUnit (SpectreAttackRear) › Weapon › AlternateProjectile › Projectile (BombProjectile) › Seeking**: distance ∞ · max Seek Angle 45 · ignore Seek Angle yes · turn Rate 45
- **AttackAirUnit (Attack) › Weapon › Projectile (MainProjectile) › Damage**: damage 3 → damage 6 · ~~can't damage Lead, Frozen~~
- **AirUnit › PathMovement**: bank Rotation 50 → bank Rotation 40

> [!abstract]- Full stats at 005
> - **Tower** range 22
> - **AttackAirUnit (SpectreAttack)** camo ✗ · range 600 · attack Through Walls yes
>   - **Weapon** cooldown 0.04s
>     - **Projectile (SpectreDartProjectile)** pierce 4
>       - **Damage** damage 6
>       - **Travel** speed 400 · lasts 1.125s
>       - **Seeking** distance ∞ · max Seek Angle 30 · turn Rate ∞
>       - **Bonus damage (Moabs)** +14 damage vs Moabs
>     - **AlternateProjectile** every 2
>       - **Projectile (BombProjectile)** max pierce 1 · pierce 1
>         - **Travel** speed 300 · lasts 2s
>           - **Projectile (BombExplosion)** pierce 30
>             - **Lifetime** lasts 0.05s
>             - **Damage** damage 5
>             - **Bonus damage (Ceramic)** +4 damage vs Ceramic
>         - **Seeking** distance ∞ · max Seek Angle 45 · ignore Seek Angle yes · turn Rate 45
> - **AttackAirUnit (SpectreAttackCenter)** camo ✗ · range 600 · attack Through Walls yes
>   - **Weapon** cooldown 0.04s
>     - **Projectile (SpectreDartProjectile)** pierce 4
>       - **Damage** damage 6
>       - **Travel** speed 400 · lasts 1.5s
>       - **Seeking** distance ∞ · max Seek Angle 30 · turn Rate ∞
>       - **Bonus damage (Moabs)** +14 damage vs Moabs
>     - **AlternateProjectile** every 2
>       - **Projectile (BombProjectile)** max pierce 1 · pierce 1
>         - **Travel** speed 300 · lasts 2s
>           - **Projectile (BombExplosion)** pierce 30
>             - **Lifetime** lasts 0.05s
>             - **Damage** damage 5
>             - **Bonus damage (Ceramic)** +4 damage vs Ceramic
>         - **Seeking** distance ∞ · max Seek Angle 45 · ignore Seek Angle yes · turn Rate 45
> - **AttackAirUnit (SpectreAttackRear)** camo ✗ · range 600 · attack Through Walls yes
>   - **Weapon** cooldown 0.04s
>     - **Projectile (SpectreDartProjectile)** pierce 4
>       - **Damage** damage 6
>       - **Travel** speed 400 · lasts 1.5s
>       - **Seeking** distance ∞ · max Seek Angle 30 · turn Rate ∞
>       - **Bonus damage (Moabs)** +14 damage vs Moabs
>     - **AlternateProjectile** every 2
>       - **Projectile (BombProjectile)** max pierce 1 · pierce 1
>         - **Travel** speed 300 · lasts 2s
>           - **Projectile (BombExplosion)** pierce 30
>             - **Lifetime** lasts 0.05s
>             - **Damage** damage 5
>             - **Bonus damage (Ceramic)** +4 damage vs Ceramic
>         - **Seeking** distance ∞ · max Seek Angle 45 · ignore Seek Angle yes · turn Rate 45
> - **AttackAirUnit (Attack)** camo ✗ · attack Through Walls yes
>   - **Weapon** cooldown 1.68s
>     - **Emission** spread 360° · count 8
>     - **Projectile (MainProjectile)** pierce 8
>       - **Damage** damage 6
>       - **Travel** speed 180 · lasts 5s
>       - **AdoraTrackTarget** rotation 9 · minimum Speed 20 · maximum Speed 350 · acceleration 50 · accelerate In Angle 1 · start Decelerating If Angle Greater Than 30 · lasts 1s
>   - **CirclePattern** display Count 30
>   - **FigureEightPattern (FigureEight)** display Count 30 · use Tower Position yes
>   - **FigureEightPattern (FigureInfinite)** rotated yes · display Count 30 · use Tower Position yes
>   - **CenterElipsePattern** width Radius 90 · height Radius 90 · display Count 30 · can Select Point yes
>   - **PathMovement** speed 60 · rotation 360 · bank Rotation 40 · bank Rotation Mul 0.45 · catch Up Speed 1.2 · take Off Time 1 · take Off Exponent 2.5 · take Off Anim Time 1.75 · take Off Scale 0.7 · take Off Scale Exponent 2.5 · take Off Pitch 45 · take Off Pitch Exponent 1
%% col-end %%

## Paragon

**Goliath Doomship** · **$900,000** · E $765,000 · H $972,000 · I $1,080,000
*A flying shadow of darkness spells Bloon obliteration.*
Needs a 5xx, x5x and xx5 of this tower on the map; their worth and pops raise the paragon degree.

> [!abstract]- Full stats (degree 1)
> - **Tower** range 22
> - **AttackAirUnit (Attack)** camo ✓ · attack Through Walls yes
>   - **Weapon** cooldown 0.66s
>     - **Emission** spread 360° · count 12
>     - **Projectile (MainProjectile)** pierce 35
>       - **Damage** damage 200
>       - **Travel** speed 150 · lasts 3s
>       - **Bonus damage (Boss)** +200 damage vs Boss
>       - **Splits into** fraction 1
>         - **Projectile** pierce 1 · check Collision Interval -1
>           - **Lifetime** lasts 0.05s
>           - **Damage** damage 300
>           - **Bonus damage (Boss)** +300 damage vs Boss
>   - **CirclePattern** display Count 30
>   - **FigureEightPattern (FigureEight)** display Count 30 · use Tower Position yes
>   - **FigureEightPattern (FigureInfinite)** rotated yes · display Count 30 · use Tower Position yes
>   - **CenterElipsePattern** width Radius 90 · height Radius 90 · display Count 30 · can Select Point yes
> - **AttackAirUnit (Attack-Seeking)** camo ✓ · attack Through Walls yes
>   - **Weapon** cooldown 0.66s
>     - **Emission** spread 360° · offset 22.5 · count 8
>     - **Projectile (MainProjectile)** max pierce 1 · pierce 1
>       - **Damage** damage 200
>       - **Travel** speed 150 · lasts 3s
>       - **Bonus damage (Boss)** +200 damage vs Boss
>       - **Splits into** fraction 1
>         - **Projectile** pierce 35 · check Collision Interval -1
>           - **Lifetime** lasts 3.5s
>           - **Damage** damage 300
>           - **Bonus damage (Boss)** +300 damage vs Boss
>       - **Seeking** distance ∞ · track New Targets yes · max Seek Angle 360 · ignore Seek Angle yes · turn Rate 160
>     - **FilterWithTag** moab Tag yes · tag Moabs · has Moab Tag yes
> - **AttackAirUnit (Attack-RedTippedDarts)** camo ✓ · range ∞ · attack Through Walls yes
>   - **Weapon** cooldown 0.11s
>     - **ParallelEmission** spread Length 3 · count 2 · offset Start -1.5
>     - **Projectile (RedTippedDart)** pierce 50
>       - **Damage** damage 150
>       - **Travel** speed 350 · lasts 1.286s
>       - **Bonus damage (Boss)** +150 damage vs Boss
>       - **Seeking** distance ∞ · max Seek Angle 45 · ignore Seek Angle yes · turn Rate 90
>     - **FilterTargetAngle** field Of View 60
> - **Ability (Carpet Bomb)** cooldown 60s
>   - **CarpetBombAbility** point Switch Distance 5 · point Switch Distance Squared 25 · min Path Distance 10 · min Path Distance Squared 100 · dot Spacing 12 · dot Offset 18 · num Projectiles 8 · bomber Drop Delay 0.5 · bomber Eject Locations 0.7, -20, 6.2, 20.3, -20, -19.4, -21.4, -20, -6.8 · line Delay 0.2
>     - **Projectile (ProjectileFallingEffect)** pierce 1
>       - **Lifetime** lasts 1.5s
>       - **Splits into** fraction 0.5
>         - **Projectile (ProjectileDamage)** pierce 150
>           - **Damage** damage 30000 · override Distribute Blocker yes
>           - **Lifetime** lasts 0.05s
>           - **Slow** layers ∞ · lasts 8s
>   - **PathMovement** speed 40 · rotation 360 · bank Rotation 50 · bank Rotation Mul 0.45 · catch Up Speed 1.2 · take Off Time 1 · take Off Exponent 2.5 · take Off Anim Time 1.75 · take Off Scale 0.7 · take Off Scale Exponent 2.5 · take Off Pitch 45 · take Off Pitch Exponent 1
