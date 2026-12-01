---
tags:
  - btd6/hero
cost: 900
cost_hard: 970
xp_scale: 1.425
range: 50
damage: 2
pierce: 3
cooldown: 0.8
camo: false
role: "Naval Commander"
---

# Admiral Brickell

[[Bloons TD 6]] › [[Heroes]] · **Naval Commander** · game data v57.4

> [!summary] At a glance
> *Command all your water-based Monkeys to decisive victory. Requires water to place.*
> **Cost** **$900** · E $765 · H $970 · I $1,080 · **XP to level 20** 304,329 (×1.425 of Quincy, [[Costs and XP#Hero XP|hero XP]])
> **Placed on** water · **Range** 50 · **Damage** 2 · **Pierce** 3 · **Cooldown** 0.8s · **Camo** ✗

%% col-start %%
%% col-break:50,b:blue-soft,sb:1,bc:blue %%
**Level 1 stats**
- **Tower** range 50
- **ChurchillBaseRotation** rotation Speed 0.5
- **Attack** camo ✗
  - **Weapon** cooldown 0.8s
    - **Projectile (BaseProjectile)** max pierce 1 · pierce 1
      - **Splits into** fraction 1
        - **Projectile (BaseProjectileAOE)** pierce 3 · can Collision Be Blocked By Map Los yes
          - **Damage** damage 2 · can't damage Lead, Frozen
          - **Lifetime** rounds 1 · lasts 0.1s
- **Attack (AttackSeaMine)** camo ✗ · attack Through Walls yes
  - **Weapon** cooldown 3s
    - **EmissionClosestOffset** animation Origin State 1
      - **ThrowMarkerOffset (Left)** rotation 270
      - **ThrowMarkerOffset (Right)** rotation 90
    - **Projectile (SeaMineThrowing)** max pierce 1 · pierce 1
        - **Projectile (SeaMineSet)** max pierce 1 · pierce 1
          - **Lifetime** rounds 1 · use Round Time yes · lasts 120s
          - **On hit** dont Create At Bloon yes · pass On Direction To Contact yes
            - **Projectile (SeaMineSeeking)** max pierce 1 · pierce 1
              - **Damage** damage 1
              - **Splits into** fraction 1
                - **Projectile (Explosion)** pierce 20 · can Collision Be Blocked By Map Los yes
                  - **Damage** damage 1 · can't damage Black
                  - **Lifetime** rounds 1 · lasts 0.1s
              - **Seeking** distance 40 · ignore Seek Angle yes · turn Rate ∞
              - **Travel** speed 200 · lasts 0.3s
          - **BrickellFreezeOtherMines** freeze Duration 0.4
      - **Lifetime** lasts ∞s
    - **ThrowMarkerOffset (Left)** rotation 270
    - **ThrowMarkerOffset (Right)** rotation 90
  - **RandomPosition** min Distance 7 · max Distance 50 · target Radius 6 · point Distance 6 · dont Use Tower Position yes · area Type water · ideal Distance Within Track 39
%% col-break:50,b:green-soft,sb:1,bc:green %%
**Levels**

| Lvl | XP | What it adds |
|---|---|---|
| 1 | 0 | Drops powerful sea mines that seek out and destroy Bloons. |
| 2 | 257 | Increased attack speed. |
| 3 | 913 | Naval Tactics: greatly increases attack speed of Brickell and nearby Monkey Subs and Monkey Buccaneers for a short time. |
| 4 | 2,338 | Water towers in radius gain extra pierce. |
| 5 | 4,989 | Naval Tactics increases popping power and allows affected Monkeys to hit all Bloon types except Camo. |
| 6 | 9,663 | Increases the damage of Sea Mines and Pistol attacks. |
| 7 | 17,045 | Blast Chain: Sea mines fire off quicker for a short time. Brickell gains increased attack range and Camo Bloon detection. |
| 8 | 28,901 | Naval Tactics can apply to all water towers, and allows affected Monkeys to hit Camo Bloons. |
| 9 | 42,268 | Sea Mines do extra damage. |
| 10 | 61,677 | Mega Mine: deploys to any water area a devastating Mine that triggers on MOABs and stuns nearby Bloons. Mega Mines last 3 rounds. |
| 11 | 85,019 | Faster deploy speed and deploy rate for Sea Mines. |
| 12 | 105,539 | Pistol attack increased speed and damage, Sea Mines increased damage. |
| 13 | 129,265 | Mega Mine ability cooldown reduced, and placed Mega Mines last longer. |
| 14 | 150,555 | Naval Tactics duration increased and gives affected Monkeys bonus damage. |
| 15 | 173,897 | Enhanced Sea Mines have larger explosion, can damage Black Bloons and remove Camo property. Pistol does more damage. |
| 16 | 199,291 | Naval Tactics gives affected Monkeys even more attack speed. |
| 17 | 226,737 | Sea Mines do greatly increased damage. Pistol does more damage. |
| 18 | 256,235 | Mega Mine cooldown reduced even further. |
| 19 | 279,705 | Naval Tactics range extends globally. |
| 20 | 304,329 | Mega Mine does massively increased damage and longer stun. |
%% col-end %%

## Level by level

Each level compared to the one before. XP in the table is the total from level 1, before Monkey Knowledge.

### Level 2
*Increased attack speed.*

- **Attack › Weapon**: cooldown 0.8s → cooldown 0.65s
- **Attack (AttackSeaMine) › Weapon**: cooldown 3s → cooldown 2.8s

### Level 3
*Naval Tactics: greatly increases attack speed of Brickell and nearby Monkey Subs and Monkey Buccaneers for a short time.*

- new **Ability (Naval Tactics)**: cooldown 50s
- new **Ability (Naval Tactics) › ActivateRateSupportZone**: rate Modifier 0.66 · max Num Towers Modified ∞ · can Effect This Tower yes · lasts 8s · use Tower Range yes
- new **Ability (Naval Tactics) › ActivateRateSupportZone › FilterTowerByPlaceableArea**: exclusive yes

### Level 4
*Water towers in radius gain extra pierce.*

- new **Pierce buff**: pierce 1

### Level 5
*Naval Tactics increases popping power and allows affected Monkeys to hit all Bloon types except Camo.*

- new **Ability (Naval Tactics) › ActivatePierceSupportZone**: pierce Increase 1 · max Num Towers Modified ∞ · can Effect This Tower yes · lasts 8s · use Tower Range yes
- new **Ability (Naval Tactics) › ActivatePierceSupportZone › FilterTowerByPlaceableArea**: exclusive yes
- new **Ability (Naval Tactics) › ActivateTowerDamageSupportZone**: max Num Towers Modified ∞ · can Effect This Tower yes · lasts 8s · replace Immune Bloon Properties yes · use Tower Range yes
- new **Ability (Naval Tactics) › ActivateTowerDamageSupportZone › FilterTowerByPlaceableArea**: exclusive yes

### Level 6
*Increases the damage of Sea Mines and Pistol attacks.*

- **Attack › Weapon › Projectile (BaseProjectile) › Splits into › Projectile (BaseProjectileAOE) › Damage**: damage 2 → damage 6
- **Attack (AttackSeaMine) › Weapon › Projectile (SeaMineThrowing) › On expire › Projectile (SeaMineSet) › On hit › Projectile (SeaMineSeeking) › Damage**: damage 1 → damage 2
- **Attack (AttackSeaMine) › Weapon › Projectile (SeaMineThrowing) › On expire › Projectile (SeaMineSet) › On hit › Projectile (SeaMineSeeking) › Splits into › Projectile (Explosion) › Damage**: damage 1 → damage 2

### Level 7
*Blast Chain: Sea mines fire off quicker for a short time. Brickell gains increased attack range and Camo Bloon detection.*

- **Tower**: range 50 → range 58
- **Attack**: camo ✗ → camo ✓
- **Attack (AttackSeaMine) › RandomPosition**: max Distance 50 → max Distance 58
- new **Ability (Blast Chain Ability)**: cooldown 45s
- new **Ability (Blast Chain Ability) › BrickellFreezeMinesAbilityBuff**: multiplier 0.2 · projectile Speed Multiplier 2 · lasts 15s

### Level 8
*Naval Tactics can apply to all water towers, and allows affected Monkeys to hit Camo Bloons.*

- new **Ability (Naval Tactics) › ActivateVisibilitySupportZone**: max Num Towers Modified ∞ · can Effect This Tower yes · lasts 8s · use Tower Range yes
- removed **Ability (Naval Tactics) › ActivateRateSupportZone › FilterTowerByPlaceableArea**
- removed **Ability (Naval Tactics) › ActivatePierceSupportZone › FilterTowerByPlaceableArea**
- removed **Ability (Naval Tactics) › ActivateTowerDamageSupportZone › FilterTowerByPlaceableArea**

### Level 9
*Sea Mines do extra damage.*

- **Attack (AttackSeaMine) › Weapon › Projectile (SeaMineThrowing) › On expire › Projectile (SeaMineSet) › On hit › Projectile (SeaMineSeeking) › Damage**: damage 2 → damage 7
- **Attack (AttackSeaMine) › Weapon › Projectile (SeaMineThrowing) › On expire › Projectile (SeaMineSet) › On hit › Projectile (SeaMineSeeking) › Splits into › Projectile (Explosion) › Damage**: damage 2 → damage 7

### Level 10
*Mega Mine: deploys to any water area a devastating Mine that triggers on MOABs and stuns nearby Bloons. Mega Mines last 3 rounds.*

- new **Ability (Mega Mine)**: cooldown 60s
- new **Ability (Mega Mine) › PlaceProjectileAt**: placement Radius 2 · range Circle Radius 40 · delay 1 · effect At Tower Pos X -0.9 · effect At Tower Pos Y -18.23 · effect At Tower Pos Z 15.8
- new **Ability (Mega Mine) › PlaceProjectileAt › Projectile (MegaMineSet)**: max pierce 1 · pierce 1
- new **Ability (Mega Mine) › PlaceProjectileAt › Projectile (MegaMineSet) › FilterWithTag**: moab Tag yes · tag Moabs · has Moab Tag yes
- new **Ability (Mega Mine) › PlaceProjectileAt › Projectile (MegaMineSet) › Lifetime**: rounds 3 · use Round Time yes · lasts 120s
- new **Ability (Mega Mine) › PlaceProjectileAt › Projectile (MegaMineSet) › Filter › FilterWithTag**: moab Tag yes · tag Moabs · has Moab Tag yes
- new **Ability (Mega Mine) › PlaceProjectileAt › Projectile (MegaMineSet) › On hit**: dont Create At Bloon yes · pass On Direction To Contact yes
- new **Ability (Mega Mine) › PlaceProjectileAt › Projectile (MegaMineSet) › On hit › Projectile (MegaMineSeeking)**: max pierce 1 · pierce 1
- new **Ability (Mega Mine) › PlaceProjectileAt › Projectile (MegaMineSet) › On hit › Projectile (MegaMineSeeking) › Splits into**: fraction 1
- new **Ability (Mega Mine) › PlaceProjectileAt › Projectile (MegaMineSet) › On hit › Projectile (MegaMineSeeking) › Splits into › Projectile (MegaMineExplosion)**: pierce 100
- new **Ability (Mega Mine) › PlaceProjectileAt › Projectile (MegaMineSet) › On hit › Projectile (MegaMineSeeking) › Splits into › Projectile (MegaMineExplosion) › Damage**: damage 4000
- new **Ability (Mega Mine) › PlaceProjectileAt › Projectile (MegaMineSet) › On hit › Projectile (MegaMineSeeking) › Splits into › Projectile (MegaMineExplosion) › Lifetime**: rounds 1 · lasts 0.1s
- new **Ability (Mega Mine) › PlaceProjectileAt › Projectile (MegaMineSet) › On hit › Projectile (MegaMineSeeking) › Splits into › Projectile (MegaMineExplosion) › Slow**: layers ∞ · lasts 5s
- new **Ability (Mega Mine) › PlaceProjectileAt › Projectile (MegaMineSet) › On hit › Projectile (MegaMineSeeking) › Splits into › Projectile (MegaMineExplosion) › CollideExtraPierceReduction**: bloon Tag Moabs · extra Amount 1
- new **Ability (Mega Mine) › PlaceProjectileAt › Projectile (MegaMineSet) › On hit › Projectile (MegaMineSeeking) › Seeking**: distance 40 · ignore Seek Angle yes · turn Rate ∞
- new **Ability (Mega Mine) › PlaceProjectileAt › Projectile (MegaMineSet) › On hit › Projectile (MegaMineSeeking) › Travel**: speed 200 · lasts 0.3s
- new **Ability (Mega Mine) › PlaceProjectileAt › Tower**: tower 

### Level 11
*Faster deploy speed and deploy rate for Sea Mines.*

- **Attack (AttackSeaMine) › Weapon**: cooldown 2.8s → cooldown 2.5s
- **Attack (AttackSeaMine) › Weapon › Projectile (SeaMineThrowing) › On expire › Projectile (SeaMineSet) › On hit › Projectile (SeaMineSeeking) › Travel**: speed 200 → speed 300 · lasts 0.3s → lasts 0.2s
- **Ability (Mega Mine) › PlaceProjectileAt › Projectile (MegaMineSet) › On hit › Projectile (MegaMineSeeking) › Travel**: speed 200 → speed 300 · lasts 0.3s → lasts 0.2s

### Level 12
*Pistol attack increased speed and damage, Sea Mines increased damage.*

- **Attack › Weapon**: cooldown 0.65s → cooldown 0.35s
- **Attack › Weapon › Projectile (BaseProjectile) › Splits into › Projectile (BaseProjectileAOE) › Damage**: damage 6 → damage 12
- **Attack (AttackSeaMine) › Weapon › Projectile (SeaMineThrowing) › On expire › Projectile (SeaMineSet) › On hit › Projectile (SeaMineSeeking) › Damage**: damage 7 → damage 12
- **Attack (AttackSeaMine) › Weapon › Projectile (SeaMineThrowing) › On expire › Projectile (SeaMineSet) › On hit › Projectile (SeaMineSeeking) › Splits into › Projectile (Explosion) › Damage**: damage 7 → damage 12

### Level 13
*Mega Mine ability cooldown reduced, and placed Mega Mines last longer.*

- **Ability (Mega Mine)**: cooldown 60s → cooldown 50s

### Level 14
*Naval Tactics duration increased and gives affected Monkeys bonus damage.*

- **Ability (Naval Tactics) › ActivateRateSupportZone**: lasts 8s → lasts 10s
- **Ability (Naval Tactics) › ActivatePierceSupportZone**: lasts 8s → lasts 10s
- **Ability (Naval Tactics) › ActivateTowerDamageSupportZone**: damage Increase 1 · lasts 8s → lasts 10s
- **Ability (Naval Tactics) › ActivateVisibilitySupportZone**: lasts 8s → lasts 10s

### Level 15
*Enhanced Sea Mines have larger explosion, can damage Black Bloons and remove Camo property. Pistol does more damage.*

- **Attack › Weapon › Projectile (BaseProjectile) › Splits into › Projectile (BaseProjectileAOE) › Damage**: damage 12 → damage 18
- **Attack (AttackSeaMine) › Weapon › Projectile (SeaMineThrowing) › On expire › Projectile (SeaMineSet) › On hit › Projectile (SeaMineSeeking) › Splits into › Projectile (Explosion) › Damage**: ~~can't damage Black~~
- new **Attack (AttackSeaMine) › Weapon › Projectile (SeaMineThrowing) › On expire › Projectile (SeaMineSet) › On hit › Projectile (SeaMineSeeking) › Splits into › Projectile (Explosion) › RemoveBloonModifiers**: cleanse Camo yes · bloon Tag Exclude List false
- new **Attack (AttackSeaMine) › Weapon › Projectile (SeaMineThrowing) › On expire › Projectile (SeaMineSet) › On hit › Projectile (SeaMineSeeking) › RemoveBloonModifiers**: cleanse Camo yes · bloon Tag Exclude List false

### Level 16
*Naval Tactics gives affected Monkeys even more attack speed.*

- **Ability (Naval Tactics) › ActivateRateSupportZone**: rate Modifier 0.66 → rate Modifier 0.5

### Level 17
*Sea Mines do greatly increased damage. Pistol does more damage.*

- **Attack › Weapon › Projectile (BaseProjectile) › Splits into › Projectile (BaseProjectileAOE) › Damage**: damage 18 → damage 40
- **Attack (AttackSeaMine) › Weapon › Projectile (SeaMineThrowing) › On expire › Projectile (SeaMineSet) › On hit › Projectile (SeaMineSeeking) › Damage**: damage 12 → damage 22
- **Attack (AttackSeaMine) › Weapon › Projectile (SeaMineThrowing) › On expire › Projectile (SeaMineSet) › On hit › Projectile (SeaMineSeeking) › Splits into › Projectile (Explosion) › Damage**: damage 12 → damage 22

### Level 18
*Mega Mine cooldown reduced even further.*

- **Ability (Mega Mine)**: cooldown 50s → cooldown 40s
- **Ability (Mega Mine) › PlaceProjectileAt › Projectile (MegaMineSet) › Lifetime**: lasts 120s → lasts 150s

### Level 19
*Naval Tactics range extends globally.*

- **Ability (Naval Tactics) › ActivateRateSupportZone**: range 2000 · ~~use Tower Range yes~~
- **Ability (Naval Tactics) › ActivatePierceSupportZone**: range 2000 · ~~use Tower Range yes~~
- **Ability (Naval Tactics) › ActivateTowerDamageSupportZone**: range 2000 · ~~use Tower Range yes~~
- **Ability (Naval Tactics) › ActivateVisibilitySupportZone**: range 2000 · ~~use Tower Range yes~~

### Level 20
*Mega Mine does massively increased damage and longer stun.*

- **Ability (Mega Mine) › PlaceProjectileAt › Projectile (MegaMineSet) › On hit › Projectile (MegaMineSeeking) › Splits into › Projectile (MegaMineExplosion)**: pierce 100 → pierce 150
- **Ability (Mega Mine) › PlaceProjectileAt › Projectile (MegaMineSet) › On hit › Projectile (MegaMineSeeking) › Splits into › Projectile (MegaMineExplosion) › Damage**: damage 4000 → damage 11000
- **Ability (Mega Mine) › PlaceProjectileAt › Projectile (MegaMineSet) › On hit › Projectile (MegaMineSeeking) › Splits into › Projectile (MegaMineExplosion) › Slow**: lasts 5s → lasts 10s

> [!abstract]- Full stats at level 20
> - **Tower** range 58
> - **ChurchillBaseRotation** rotation Speed 0.5
> - **Attack** camo ✓
>   - **Weapon** cooldown 0.35s
>     - **Projectile (BaseProjectile)** max pierce 1 · pierce 1
>       - **Splits into** fraction 1
>         - **Projectile (BaseProjectileAOE)** pierce 3 · can Collision Be Blocked By Map Los yes
>           - **Damage** damage 40 · can't damage Lead, Frozen
>           - **Lifetime** rounds 1 · lasts 0.1s
> - **Attack (AttackSeaMine)** camo ✗ · attack Through Walls yes
>   - **Weapon** cooldown 2.5s
>     - **EmissionClosestOffset** animation Origin State 1
>       - **ThrowMarkerOffset (Left)** rotation 270
>       - **ThrowMarkerOffset (Right)** rotation 90
>     - **Projectile (SeaMineThrowing)** max pierce 1 · pierce 1
>         - **Projectile (SeaMineSet)** max pierce 1 · pierce 1
>           - **Lifetime** rounds 1 · use Round Time yes · lasts 120s
>           - **On hit** dont Create At Bloon yes · pass On Direction To Contact yes
>             - **Projectile (SeaMineSeeking)** max pierce 1 · pierce 1
>               - **Damage** damage 22
>               - **Splits into** fraction 1
>                 - **Projectile (Explosion)** pierce 20 · can Collision Be Blocked By Map Los yes
>                   - **Damage** damage 22
>                   - **Lifetime** rounds 1 · lasts 0.1s
>                   - **RemoveBloonModifiers** cleanse Camo yes · bloon Tag Exclude List false
>               - **Seeking** distance 40 · ignore Seek Angle yes · turn Rate ∞
>               - **Travel** speed 300 · lasts 0.2s
>               - **RemoveBloonModifiers** cleanse Camo yes · bloon Tag Exclude List false
>           - **BrickellFreezeOtherMines** freeze Duration 0.4
>       - **Lifetime** lasts ∞s
>     - **ThrowMarkerOffset (Left)** rotation 270
>     - **ThrowMarkerOffset (Right)** rotation 90
>   - **RandomPosition** min Distance 7 · max Distance 58 · target Radius 6 · point Distance 6 · dont Use Tower Position yes · area Type water · ideal Distance Within Track 39
> - **Ability (Naval Tactics)** cooldown 50s
>   - **ActivateRateSupportZone** range 2000 · rate Modifier 0.5 · max Num Towers Modified ∞ · can Effect This Tower yes · lasts 10s
>   - **ActivatePierceSupportZone** range 2000 · pierce Increase 1 · max Num Towers Modified ∞ · can Effect This Tower yes · lasts 10s
>   - **ActivateTowerDamageSupportZone** range 2000 · damage Increase 1 · max Num Towers Modified ∞ · can Effect This Tower yes · lasts 10s · replace Immune Bloon Properties yes
>   - **ActivateVisibilitySupportZone** range 2000 · max Num Towers Modified ∞ · can Effect This Tower yes · lasts 10s
> - **Ability (Mega Mine)** cooldown 40s
>   - **PlaceProjectileAt** placement Radius 2 · range Circle Radius 40 · delay 1 · effect At Tower Pos X -0.9 · effect At Tower Pos Y -18.23 · effect At Tower Pos Z 15.8
>     - **Projectile (MegaMineSet)** max pierce 1 · pierce 1
>       - **FilterWithTag** moab Tag yes · tag Moabs · has Moab Tag yes
>       - **Lifetime** rounds 3 · use Round Time yes · lasts 150s
>         - **FilterWithTag** moab Tag yes · tag Moabs · has Moab Tag yes
>       - **On hit** dont Create At Bloon yes · pass On Direction To Contact yes
>         - **Projectile (MegaMineSeeking)** max pierce 1 · pierce 1
>           - **Splits into** fraction 1
>             - **Projectile (MegaMineExplosion)** pierce 150
>               - **Damage** damage 11000
>               - **Lifetime** rounds 1 · lasts 0.1s
>               - **Slow** layers ∞ · lasts 10s
>               - **CollideExtraPierceReduction** bloon Tag Moabs · extra Amount 1
>           - **Seeking** distance 40 · ignore Seek Angle yes · turn Rate ∞
>           - **Travel** speed 300 · lasts 0.2s
>     - **Tower** tower 
> - **Pierce buff** pierce 1
> - **Ability (Blast Chain Ability)** cooldown 45s
>   - **BrickellFreezeMinesAbilityBuff** multiplier 0.2 · projectile Speed Multiplier 2 · lasts 15s
