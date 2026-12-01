---
tags:
  - btd6/hero
cost: 650
cost_hard: 700
xp_scale: 1.425
range: 30
damage: 1
pierce: 4
cooldown: 0.5
camo: false
role: "Courtly Monkey"
---

# Dan D'Monke

[[Bloons TD 6]] › [[Heroes]] · **Courtly Monkey** · game data v57.4

> [!summary] At a glance
> *Dan D'Monke flourishes his blade with style and sophistication.*
> **Cost** **$650** · E $555 · H $700 · I $780 · **XP to level 20** 304,329 (×1.425 of Quincy, [[Costs and XP#Hero XP|hero XP]])
> **Placed on** land · **Range** 30 · **Damage** 1 · **Pierce** 4 · **Cooldown** 0.5s · **Camo** ✗

%% col-start %%
%% col-break:50,b:blue-soft,sb:1,bc:blue %%
**Level 1 stats**
- **Tower** range 30
- **Attack** camo ✗
  - **Weapon** cooldown 0.5s
    - **Projectile (BaseProjectile)** pierce 4
      - **Damage** damage 1 · can't damage Lead, Frozen
      - **Travel** speed 500 · lasts 0.075s
%% col-break:50,b:green-soft,sb:1,bc:green %%
**Levels**

| Lvl | XP | What it adds |
|---|---|---|
| 1 | 0 | Dan D'Monke stabs at Bloons with his sword. |
| 2 | 257 | Dan D'Monke gets his eye in and is able to wield his sword to hit more Bloons at once. |
| 3 | 913 | Dan D'Monke's fearsome thrusts occasionally send Bloons backwards. Transformation ability: Switch between Dan D'Monke and The Masqued Macaque with a surge of energy that damages nearby Bloons and increases attack speed briefly. |
| 4 | 2,338 | Intermediate swordplay techniques increase sword damage. Dan D'Monke occasionally throws a net trap on the track which can grab Bloons. |
| 5 | 4,989 | Upon a Bloon leaking, Dan D'Monke's intimidating presence reduces the damage taken while pushing back any more Bloons that try to escape. |
| 6 | 9,663 | Damage of sword attacks and Transformation ability increased. |
| 7 | 17,045 | Reposition ability: Dan D'Monke can move a Monkey to a new location, including himself. |
| 8 | 28,901 | Dan D'Monke occasionally unleashes his searing wit against the Bloons, distracting and weakening them, and dulling their attacks for a short time. |
| 9 | 42,268 | Dan D'Monke's advanced swordplay techniques allow him to unleash a flurry of jabs every few attacks. |
| 10 | 61,677 | Rabble Rouser ability: Dan D'Monke rouses nearby Monkeys. They attack slower, but deal more damage. Passive life loss abilities activate. Buffed Monkeys are immune to enemy debuff mechanics. |
| 11 | 85,019 | Dan D'Monke's sword attacks have extended range and increased pierce. |
| 12 | 105,539 | When a Bloon leaks, gain a short period of reduced lives lost, and up to 40 Bloons that would leak are distracted instead. Has a cooldown after triggering. Passive life loss abilities still trigger. |
| 13 | 129,265 | Dan D'Monke's masterful swordplay improves his flurry of jabs technique. |
| 14 | 150,555 | Dan D'Monke slowly recovers lives lost from the most recent Bloon to leak. This is disrupted and restarts when more Bloons leak. |
| 15 | 173,897 | Pierce of sword attacks increased. All Monkey distraction and wind effects blow Bloons back even more. |
| 16 | 199,291 | Damage of sword attacks and Transformation ability increased further. |
| 17 | 226,737 | Post-transformation buff duration increased. Level 7 and 10 ability cooldowns reduced. |
| 18 | 256,235 | Dan D'Monke's flurry of jabs technique performs extra strikes on 2nd and 3rd hits. |
| 19 | 279,705 | Each Bloon popped by Dan D'Monke generates Mana Shield. Dan D'Monke deals more damage per Mana Shield. |
| 20 | 304,329 | The more perilous the battle, the more powerful Dan D'Monke becomes. Damage increases the more Bloons there are, and attack speed increases the closer Bloons are to leaking. |
%% col-end %%

## Level by level

Each level compared to the one before. XP in the table is the total from level 1, before Monkey Knowledge.

### Level 2
*Dan D'Monke gets his eye in and is able to wield his sword to hit more Bloons at once.*

- **Attack › Weapon › Projectile (BaseProjectile)**: pierce 4 → pierce 6

### Level 3
*Dan D'Monke's fearsome thrusts occasionally send Bloons backwards. Transformation ability: Switch between Dan D'Monke and The Masqued Macaque with a surge of energy that damages nearby Bloons and increases attack speed briefly.*

- new **Attack › Weapon › AlternateProjectile**: every 4
- new **Attack › Weapon › AlternateProjectile › Projectile (DistractionProjectile)**: pierce 6
- new **Attack › Weapon › AlternateProjectile › Projectile (DistractionProjectile) › Damage**: damage 1 · can't damage Lead, Frozen
- new **Attack › Weapon › AlternateProjectile › Projectile (DistractionProjectile) › Travel**: speed 500 · lasts 0.075s
- new **Attack › Weapon › AlternateProjectile › Projectile (DistractionProjectile) › Wind**: distance Min 100 · distance Max 200 · chance 1 · affect Moab yes · distance Scale For Tags 0.05 · distance Scale For Tags Tags Moabs · distance Scale For Tags Tags List Moabs · speed Multiplier 1 · tag Filter Lead, Zomg, Ddt, Bad · tag Inclusive yes
- new **Ability (Transform Ability)**: cooldown 20s
- new **Ability (Transform Ability) › CreateProjectileOnAbilityActivate**: follow Tower yes
- new **Ability (Transform Ability) › CreateProjectileOnAbilityActivate › Projectile (LightningSpawner)**: max pierce 1 · pierce 1
- new **Ability (Transform Ability) › CreateProjectileOnAbilityActivate › Projectile (LightningSpawner) › Lifetime**: lasts 3s
- new **Ability (Transform Ability) › CreateProjectileOnAbilityActivate › Projectile (LightningSpawner) › CreateProjectileOnInterval**: only If Has Target yes · range 30
- new **Ability (Transform Ability) › CreateProjectileOnAbilityActivate › Projectile (LightningSpawner) › CreateProjectileOnInterval › Projectile (LightningProj)**: max pierce 5 · pierce 5
- new **Ability (Transform Ability) › CreateProjectileOnAbilityActivate › Projectile (LightningSpawner) › CreateProjectileOnInterval › Projectile (LightningProj) › Damage**: damage 1 · can't damage Purple
- new **Ability (Transform Ability) › CreateProjectileOnAbilityActivate › Projectile (LightningSpawner) › CreateProjectileOnInterval › Projectile (LightningProj) › Lightning**: splits 2 · split Range 86 · delay 0.05
- new **Ability (Transform Ability) › Attack speed boost**: multiplier 0.75 · dont Block Activation yes · lasts 9s · dont Remove Mutator On Destroy yes
- new **Ability (Transform Ability) › MorphTower**: mutate Self yes · max Tier ∞ · max Cost ∞ · max Towers 1 · can Tower Still Upgrade yes · save Mutator yes · animation Index During Morph Delay 6 · lasts -1s · morph Delay 3
- new **Ability (Transform Ability) › MorphTower › Tower (MasquedMacaque 3)**: tower MasquedMacaque 3

### Level 4
*Intermediate swordplay techniques increase sword damage. Dan D'Monke occasionally throws a net trap on the track which can grab Bloons.*

- **Attack › Weapon › Projectile (BaseProjectile) › Damage**: damage 1 → damage 2
- **Attack › Weapon › AlternateProjectile › Projectile (DistractionProjectile) › Damage**: damage 1 → damage 2
- **Ability (Transform Ability) › CreateProjectileOnAbilityActivate › Projectile (LightningSpawner) › CreateProjectileOnInterval › Projectile (LightningProj) › Damage**: damage 1 → damage 2
- new **Ability (Transform Ability) › MorphTower › Tower (MasquedMacaque 4)**: tower MasquedMacaque 4
- new **Attack (NetTrap)**: camo ✓
- new **Attack (NetTrap) › Weapon**: cooldown 9s
- new **Attack (NetTrap) › Weapon › Projectile (Collidable)**: pierce ∞
- new **Attack (NetTrap) › Weapon › Projectile (Collidable) › FilterOutTag**: tag Moabs
- new **Attack (NetTrap) › Weapon › Projectile (Collidable) › Filter › FilterOutTag**: tag Moabs
- new **Attack (NetTrap) › Weapon › Projectile (Collidable) › Lifetime**: use Round Time yes · lasts 45s
- new **Attack (NetTrap) › Weapon › Projectile (Collidable) › ArriveAtTarget**: time To Take 0.9
- new **Attack (NetTrap) › Weapon › Projectile (Collidable) › ClearHitBloons**: every 0.1
- new **Attack (NetTrap) › Weapon › Projectile (Collidable) › DestroyWhenCollidingWith**: collision Count 4
- new **Attack (NetTrap) › Weapon › Projectile (Collidable) › DestroyWhenCollidingWith › Projectile (ExplosionSpawner)**: max pierce 1 · pierce 1 · can Collision Be Blocked By Map Los yes · cant Create Sub Projectiles yes
- new **Attack (NetTrap) › Weapon › Projectile (Collidable) › DestroyWhenCollidingWith › Projectile (ExplosionSpawner) › Lifetime**: rounds 1 · lasts 5s
- new **Attack (NetTrap) › Weapon › Projectile (Collidable) › DestroyWhenCollidingWith › Projectile (ExplosionSpawner) › CreateProjectileOnInterval**: only Emit Once yes
- new **Attack (NetTrap) › Weapon › Projectile (Collidable) › DestroyWhenCollidingWith › Projectile (ExplosionSpawner) › CreateProjectileOnInterval › Projectile (Explosion)**: pierce 12 · can Collision Be Blocked By Map Los yes
- new **Attack (NetTrap) › Weapon › Projectile (Collidable) › DestroyWhenCollidingWith › Projectile (ExplosionSpawner) › CreateProjectileOnInterval › Projectile (Explosion) › FilterWithTags**: inclusive yes
- new **Attack (NetTrap) › Weapon › Projectile (Collidable) › DestroyWhenCollidingWith › Projectile (ExplosionSpawner) › CreateProjectileOnInterval › Projectile (Explosion) › Lifetime**: rounds 1 · lasts 0.1s
- new **Attack (NetTrap) › Weapon › Projectile (Collidable) › DestroyWhenCollidingWith › Projectile (ExplosionSpawner) › CreateProjectileOnInterval › Projectile (Explosion) › Filter › FilterWithTags**: inclusive yes
- new **Attack (NetTrap) › Weapon › Projectile (Collidable) › DestroyWhenCollidingWith › Projectile (ExplosionSpawner) › CreateProjectileOnInterval › Projectile (Explosion) › Slow**: layers ∞ · lasts 12s · multiplier 0.5
- new **Attack (NetTrap) › TargetTrack**: max Offset 2
- removed **Ability (Transform Ability) › MorphTower › Tower (MasquedMacaque 3)**

### Level 5
*Upon a Bloon leaking, Dan D'Monke's intimidating presence reduces the damage taken while pushing back any more Bloons that try to escape.*

- new **Ability (Transform Ability) › MorphTower › Tower (MasquedMacaque 5)**: tower MasquedMacaque 5
- new **Ability (Magic Barrier)**: activate On Pre Leak yes · cooldown 12s
- new **Ability (Magic Barrier) › CreateProjectileOnAbilityActivate › Projectile (MagicBarrierProjectile)**: pierce 30 · cant Create Sub Projectiles yes
- new **Ability (Magic Barrier) › CreateProjectileOnAbilityActivate › Projectile (MagicBarrierProjectile) › FilterBloonIfDamageType**: if Cant Hit Bloon Properties 9
- new **Ability (Magic Barrier) › CreateProjectileOnAbilityActivate › Projectile (MagicBarrierProjectile) › FilterBloonIfDamageType › Damage**: can't damage Lead, Purple
- new **Ability (Magic Barrier) › CreateProjectileOnAbilityActivate › Projectile (MagicBarrierProjectile) › FilterOutTag**: tag Moabs
- new **Ability (Magic Barrier) › CreateProjectileOnAbilityActivate › Projectile (MagicBarrierProjectile) › Damage**: can't damage Lead, Purple
- new **Ability (Magic Barrier) › CreateProjectileOnAbilityActivate › Projectile (MagicBarrierProjectile) › PushBack**: push Amount 20
- new **Ability (Magic Barrier) › CreateProjectileOnAbilityActivate › Projectile (MagicBarrierProjectile) › Lifetime**: use Round Time yes · lasts 12s
- new **Ability (Magic Barrier) › CreateProjectileOnAbilityActivate › Projectile (MagicBarrierProjectile) › Slow**: layers ∞ · lasts 3s
- new **Ability (Magic Barrier) › CreateProjectileOnAbilityActivate › Projectile (MagicBarrierProjectile) › Filter › FilterBloonIfDamageType**: if Cant Hit Bloon Properties 9
- new **Ability (Magic Barrier) › CreateProjectileOnAbilityActivate › Projectile (MagicBarrierProjectile) › Filter › FilterBloonIfDamageType › Damage**: can't damage Lead, Purple
- new **Ability (Magic Barrier) › CreateProjectileOnAbilityActivate › Projectile (MagicBarrierProjectile) › Filter › FilterOutTag**: tag Moabs
- new **Ability (Magic Barrier) › CreateProjectileOnAbilityActivate › SingleEmissionAtTrackExit**: distance From Edge 9
- new **Ability (Magic Barrier) › LeakDamageMultiplier**: multiplier 0.5 · mutation ID magicbarrier:leakdamage · duration Frames 3
- new **Ability (Magic Barrier) › LeakDamageMultiplier › FilterWithTags**: inclusive yes
- removed **Ability (Transform Ability) › MorphTower › Tower (MasquedMacaque 4)**

### Level 6
*Damage of sword attacks and Transformation ability increased.*

- **Attack › Weapon › Projectile (BaseProjectile) › Damage**: damage 2 → damage 3
- **Attack › Weapon › AlternateProjectile › Projectile (DistractionProjectile) › Damage**: damage 2 → damage 3
- new **Ability (Transform Ability) › MorphTower › Tower (MasquedMacaque 6)**: tower MasquedMacaque 6
- removed **Ability (Transform Ability) › MorphTower › Tower (MasquedMacaque 5)**

### Level 7
*Reposition ability: Dan D'Monke can move a Monkey to a new location, including himself.*

- new **Ability (Transform Ability) › MorphTower › Tower (MasquedMacaque 7)**: tower MasquedMacaque 7
- new **Ability (Teleport)**: cooldown 30s
- new **Ability (Teleport) › Redeploy**: tower Suspend Frames 15 · helper Message Invalid Locs Key DanDMonkeTeleportInvalidTarget
- removed **Ability (Transform Ability) › MorphTower › Tower (MasquedMacaque 6)**

### Level 8
*Dan D'Monke occasionally unleashes his searing wit against the Bloons, distracting and weakening them, and dulling their attacks for a short time.*

- new **Attack › Weapon › AlternateProjectile (Distraction)**: every 4
- new **Attack › Weapon › AlternateProjectile (Distraction) › Projectile (DistractionProjectile)**: pierce 6
- new **Attack › Weapon › AlternateProjectile (Distraction) › Projectile (DistractionProjectile) › Damage**: damage 3 · can't damage Lead, Frozen
- new **Attack › Weapon › AlternateProjectile (Distraction) › Projectile (DistractionProjectile) › Travel**: speed 500 · lasts 0.075s
- new **Attack › Weapon › AlternateProjectile (Distraction) › Projectile (DistractionProjectile) › Wind**: distance Min 100 · distance Max 200 · chance 1 · affect Moab yes · distance Scale For Tags 0.05 · distance Scale For Tags Tags Moabs · distance Scale For Tags Tags List Moabs · speed Multiplier 1 · tag Filter Lead, Zomg, Ddt, Bad · tag Inclusive yes
- new **Attack › Weapon › AlternateProjectile (Taunt)**: every 24
- new **Attack › Weapon › AlternateProjectile (Taunt) › Projectile (TauntProjectile)**: pierce 45
- new **Attack › Weapon › AlternateProjectile (Taunt) › Projectile (TauntProjectile) › FilterWithTags**: inclusive yes
- new **Attack › Weapon › AlternateProjectile (Taunt) › Projectile (TauntProjectile) › Wind**: distance Min 100 · distance Max 150 · chance 0.75 · affect Moab yes · distance Scale For Tags 0.25 · distance Scale For Tags Tags Moabs · distance Scale For Tags Tags List Moabs · speed Multiplier 1 · tag Filter Lead, Zomg, Ddt, Bad · tag Inclusive yes
- new **Attack › Weapon › AlternateProjectile (Taunt) › Projectile (TauntProjectile) › AddBonusDamagePerHitToBloon**: lasts 20s · per Hit Damage Addition 1 · layers ∞
- new **Attack › Weapon › AlternateProjectile (Taunt) › Projectile (TauntProjectile) › AddBonusDamagePerHitToBloon › FilterWithTags**: inclusive yes
- new **Attack › Weapon › AlternateProjectile (Taunt) › Projectile (TauntProjectile) › Applies to bloon**: layers ∞ · lasts -1s · stack Count 1
- new **Attack › Weapon › AlternateProjectile (Taunt) › Projectile (TauntProjectile) › Applies to bloon › FilterWithTags**: inclusive yes
- new **Attack › Weapon › AlternateProjectile (Taunt) › Projectile (TauntProjectile) › Applies to bloon › ReduceLeakDamage**: multiplier 0.5
- new **Attack › Weapon › AlternateProjectile (Taunt) › Projectile (TauntProjectile) › Lifetime**: lasts 0.05s
- new **Ability (Transform Ability) › MorphTower › Tower (MasquedMacaque 8)**: tower MasquedMacaque 8
- removed **Attack › Weapon › AlternateProjectile**
- removed **Attack › Weapon › AlternateProjectile › Projectile (DistractionProjectile)**
- removed **Attack › Weapon › AlternateProjectile › Projectile (DistractionProjectile) › Damage**
- removed **Attack › Weapon › AlternateProjectile › Projectile (DistractionProjectile) › Travel**
- removed **Attack › Weapon › AlternateProjectile › Projectile (DistractionProjectile) › Wind**
- removed **Ability (Transform Ability) › MorphTower › Tower (MasquedMacaque 7)**

### Level 9
*Dan D'Monke's advanced swordplay techniques allow him to unleash a flurry of jabs every few attacks.*

- new **Attack › Weapon › AlternateProjectile (Flurry)**: every 3
- new **Attack › Weapon › AlternateProjectile (Flurry) › Projectile (BaseProjectile)**: pierce 6
- new **Attack › Weapon › AlternateProjectile (Flurry) › Projectile (BaseProjectile) › Damage**: damage 3 · can't damage Lead, Frozen
- new **Attack › Weapon › AlternateProjectile (Flurry) › Projectile (BaseProjectile) › Travel**: speed 500 · lasts 0.075s
- new **Attack › Weapon › AlternateProjectile (Flurry) › EmissionOverTime**: count 2 · time Between 0.05
- new **Ability (Transform Ability) › MorphTower › Tower (MasquedMacaque 9)**: tower MasquedMacaque 9
- removed **Ability (Transform Ability) › MorphTower › Tower (MasquedMacaque 8)**

### Level 10
*Rabble Rouser ability: Dan D'Monke rouses nearby Monkeys. They attack slower, but deal more damage. Passive life loss abilities activate. Buffed Monkeys are immune to enemy debuff mechanics.*

- new **Ability (Transform Ability) › MorphTower › Tower (MasquedMacaque 10)**: tower MasquedMacaque 10
- new **Ability (Battlecry)**: cooldown 60s
- new **Ability (Battlecry) › ActivateIgnoreStunSupportZone**: range 30 · max Num Towers Modified ∞ · can Effect This Tower yes · lasts 10s · use Tower Range yes · one Shot In Range yes · stun Mutators DynamiteBloonStun, TowerStun
- new **Ability (Battlecry) › ActivateDamageModifierSupportZone**: range 30 · max Num Towers Modified ∞ · can Affect This Tower yes · one Shot In Range yes · lasts 10s
- new **Ability (Battlecry) › ActivateDamageModifierSupportZone › DamageModifierForBloonState**: damage Multiplier 1.5 · apply Over Max Damage yes
- new **Ability (Battlecry) › ActivateRateSupportZone**: range 30 · rate Modifier 1.2 · max Num Towers Modified ∞ · can Effect This Tower yes · lasts 10s · use Tower Range yes · one Shot In Range yes
- new **Ability (Battlecry) › ActivateNearbyOnLeakAbilitiesOnAbility**: range 30
- removed **Ability (Transform Ability) › MorphTower › Tower (MasquedMacaque 9)**

### Level 11
*Dan D'Monke's sword attacks have extended range and increased pierce.*

- **Tower**: range 30 → range 34.5
- **Attack › Weapon › Projectile (BaseProjectile)**: pierce 6 → pierce 8
- **Attack › Weapon › Projectile (BaseProjectile) › Travel**: lasts 0.075s → lasts 0.0862s
- **Attack › Weapon › AlternateProjectile (Distraction) › Projectile (DistractionProjectile)**: pierce 6 → pierce 8
- **Attack › Weapon › AlternateProjectile (Distraction) › Projectile (DistractionProjectile) › Travel**: lasts 0.075s → lasts 0.0862s
- **Attack › Weapon › AlternateProjectile (Flurry) › Projectile (BaseProjectile)**: pierce 6 → pierce 8
- **Attack › Weapon › AlternateProjectile (Flurry) › Projectile (BaseProjectile) › Travel**: lasts 0.075s → lasts 0.0862s
- **Ability (Transform Ability) › CreateProjectileOnAbilityActivate › Projectile (LightningSpawner) › CreateProjectileOnInterval**: range 30 → range 34.5
- **Ability (Transform Ability) › CreateProjectileOnAbilityActivate › Projectile (LightningSpawner) › CreateProjectileOnInterval › Projectile (LightningProj) › Damage**: damage 2 → damage 3
- new **Ability (Transform Ability) › MorphTower › Tower (MasquedMacaque 11)**: tower MasquedMacaque 11
- **Ability (Battlecry) › ActivateIgnoreStunSupportZone**: range 30 → range 34.5
- **Ability (Battlecry) › ActivateDamageModifierSupportZone**: range 30 → range 34.5
- **Ability (Battlecry) › ActivateRateSupportZone**: range 30 → range 34.5
- **Ability (Battlecry) › ActivateNearbyOnLeakAbilitiesOnAbility**: range 30 → range 34.5
- removed **Ability (Transform Ability) › MorphTower › Tower (MasquedMacaque 10)**

### Level 12
*When a Bloon leaks, gain a short period of reduced lives lost, and up to 40 Bloons that would leak are distracted instead. Has a cooldown after triggering. Passive life loss abilities still trigger.*

- new **Ability (Transform Ability) › MorphTower › Tower (MasquedMacaque 12)**: tower MasquedMacaque 12
- new **Ability (QuickThinking)**: activate On Pre Leak yes · cooldown 60s
- new **Ability (QuickThinking) › AbilityCancelLeak**: duration Frames 360
- new **Ability (QuickThinking) › CreateProjectileOnAbilityActivate**: chance 1
- new **Ability (QuickThinking) › CreateProjectileOnAbilityActivate › Projectile (QuickThinkingProjectile)**: max pierce 40 · pierce 40
- new **Ability (QuickThinking) › CreateProjectileOnAbilityActivate › Projectile (QuickThinkingProjectile) › Wind (WindBloon)**: distance Min 300 · distance Max 450 · chance 1 · speed Multiplier 5
- new **Ability (QuickThinking) › CreateProjectileOnAbilityActivate › Projectile (QuickThinkingProjectile) › Wind (WindMoab)**: distance Min 300 · distance Max 450 · chance 1 · affect Moab yes · distance Scale For Tags 0.75 · distance Scale For Tags Tags Moab · distance Scale For Tags Tags List Moab · speed Multiplier 5 · tag Filter Moab · tag Inclusive yes
- new **Ability (QuickThinking) › CreateProjectileOnAbilityActivate › Projectile (QuickThinkingProjectile) › Wind (WindDdt)**: distance Min 300 · distance Max 450 · chance 1 · affect Moab yes · distance Scale For Tags 0.75 · distance Scale For Tags Tags Ddt · distance Scale For Tags Tags List Ddt · speed Multiplier 5 · tag Filter Ddt · tag Inclusive yes
- new **Ability (QuickThinking) › CreateProjectileOnAbilityActivate › Projectile (QuickThinkingProjectile) › Wind (WindBfb)**: distance Min 300 · distance Max 450 · chance 1 · affect Moab yes · distance Scale For Tags 0.5 · distance Scale For Tags Tags Bfb · distance Scale For Tags Tags List Bfb · speed Multiplier 5 · tag Filter Bfb · tag Inclusive yes
- new **Ability (QuickThinking) › CreateProjectileOnAbilityActivate › Projectile (QuickThinkingProjectile) › Wind (WindZomg)**: distance Min 300 · distance Max 450 · chance 1 · affect Moab yes · distance Scale For Tags 0.3 · distance Scale For Tags Tags Zomg · distance Scale For Tags Tags List Zomg · speed Multiplier 5 · tag Filter Zomg · tag Inclusive yes
- new **Ability (QuickThinking) › CreateProjectileOnAbilityActivate › Projectile (QuickThinkingProjectile) › CollideExtraPierceReduction (PierceMoab)**: bloon Tag Moab · extra Amount 4
- new **Ability (QuickThinking) › CreateProjectileOnAbilityActivate › Projectile (QuickThinkingProjectile) › CollideExtraPierceReduction (PierceDdt)**: bloon Tag Ddt · extra Amount 5
- new **Ability (QuickThinking) › CreateProjectileOnAbilityActivate › Projectile (QuickThinkingProjectile) › CollideExtraPierceReduction (PierceBfb)**: bloon Tag Bfb · extra Amount 6
- new **Ability (QuickThinking) › CreateProjectileOnAbilityActivate › Projectile (QuickThinkingProjectile) › CollideExtraPierceReduction (PierceZomg)**: bloon Tag Zomg · extra Amount 19
- new **Ability (QuickThinking) › CreateProjectileOnAbilityActivate › Projectile (QuickThinkingProjectile) › Lifetime**: lasts 6s
- new **Ability (QuickThinking) › CreateProjectileOnAbilityActivate › SingleEmissionAtTrackExit**: distance From Edge 9
- new **Ability (QuickThinking) › LeakDamageMultiplier**: multiplier 0.5 · mutation ID QuickThinkingLeakReduction · duration Frames 360
- removed **Ability (Transform Ability) › MorphTower › Tower (MasquedMacaque 11)**

### Level 13
*Dan D'Monke's masterful swordplay improves his flurry of jabs technique.*

- new **Ability (Transform Ability) › MorphTower › Tower (MasquedMacaque 13)**: tower MasquedMacaque 13
- removed **Ability (Transform Ability) › MorphTower › Tower (MasquedMacaque 12)**

### Level 14
*Dan D'Monke slowly recovers lives lost from the most recent Bloon to leak. This is disrupted and restarts when more Bloons leak.*

- new **HealLeakOverTime**: tick Length 1 · health Per Tick 1 · max Health Recovered 100 · tick Length Frames 60
- new **Ability (Transform Ability) › MorphTower › Tower (MasquedMacaque 14)**: tower MasquedMacaque 14
- removed **Ability (Transform Ability) › MorphTower › Tower (MasquedMacaque 13)**

### Level 15
*Pierce of sword attacks increased. All Monkey distraction and wind effects blow Bloons back even more.*

- **Attack › Weapon › Projectile (BaseProjectile)**: pierce 8 → pierce 10
- **Attack › Weapon › AlternateProjectile (Distraction) › Projectile (DistractionProjectile)**: pierce 8 → pierce 10
- **Attack › Weapon › AlternateProjectile (Flurry) › Projectile (BaseProjectile)**: pierce 8 → pierce 10
- new **Ability (Transform Ability) › MorphTower › Tower (MasquedMacaque 15)**: tower MasquedMacaque 15
- new **BuffBlowbackZone**: range ∞ · multiplier 1.4
- removed **Ability (Transform Ability) › MorphTower › Tower (MasquedMacaque 14)**

### Level 16
*Damage of sword attacks and Transformation ability increased further.*

- **Attack › Weapon › Projectile (BaseProjectile) › Damage**: damage 3 → damage 4
- **Attack › Weapon › AlternateProjectile (Distraction) › Projectile (DistractionProjectile) › Damage**: damage 3 → damage 4
- **Attack › Weapon › AlternateProjectile (Flurry) › Projectile (BaseProjectile) › Damage**: damage 3 → damage 4
- **Ability (Transform Ability) › CreateProjectileOnAbilityActivate › Projectile (LightningSpawner) › CreateProjectileOnInterval › Projectile (LightningProj) › Damage**: damage 3 → damage 4
- new **Ability (Transform Ability) › MorphTower › Tower (MasquedMacaque 16)**: tower MasquedMacaque 16
- removed **Ability (Transform Ability) › MorphTower › Tower (MasquedMacaque 15)**

### Level 17
*Post-transformation buff duration increased. Level 7 and 10 ability cooldowns reduced.*

- **Ability (Transform Ability) › Attack speed boost**: lasts 9s → lasts 15s
- new **Ability (Transform Ability) › MorphTower › Tower (MasquedMacaque 17)**: tower MasquedMacaque 17
- **Ability (Teleport)**: cooldown 30s → cooldown 15s
- **Ability (Battlecry)**: cooldown 60s → cooldown 45s
- removed **Ability (Transform Ability) › MorphTower › Tower (MasquedMacaque 16)**

### Level 18
*Dan D'Monke's flurry of jabs technique performs extra strikes on 2nd and 3rd hits.*

- new **Attack › Weapon › AlternateProjectile (Flurry1)**: every 2
- new **Attack › Weapon › AlternateProjectile (Flurry1) › Projectile (BaseProjectile)**: pierce 10
- new **Attack › Weapon › AlternateProjectile (Flurry1) › Projectile (BaseProjectile) › Damage**: damage 4 · can't damage Lead, Frozen
- new **Attack › Weapon › AlternateProjectile (Flurry1) › Projectile (BaseProjectile) › Travel**: speed 500 · lasts 0.0862s
- new **Attack › Weapon › AlternateProjectile (Flurry1) › EmissionOverTime**: count 2 · time Between 0.05
- new **Attack › Weapon › AlternateProjectile (Flurry2)**: every 3
- new **Attack › Weapon › AlternateProjectile (Flurry2) › Projectile (BaseProjectile)**: pierce 10
- new **Attack › Weapon › AlternateProjectile (Flurry2) › Projectile (BaseProjectile) › Damage**: damage 4 · can't damage Lead, Frozen
- new **Attack › Weapon › AlternateProjectile (Flurry2) › Projectile (BaseProjectile) › Travel**: speed 500 · lasts 0.0862s
- new **Attack › Weapon › AlternateProjectile (Flurry2) › EmissionOverTime**: count 3 · time Between 0.05
- new **Ability (Transform Ability) › MorphTower › Tower (MasquedMacaque 18)**: tower MasquedMacaque 18
- removed **Attack › Weapon › AlternateProjectile (Flurry)**
- removed **Attack › Weapon › AlternateProjectile (Flurry) › Projectile (BaseProjectile)**
- removed **Attack › Weapon › AlternateProjectile (Flurry) › Projectile (BaseProjectile) › Damage**
- removed **Attack › Weapon › AlternateProjectile (Flurry) › Projectile (BaseProjectile) › Travel**
- removed **Attack › Weapon › AlternateProjectile (Flurry) › EmissionOverTime**
- removed **Ability (Transform Ability) › MorphTower › Tower (MasquedMacaque 17)**

### Level 19
*Each Bloon popped by Dan D'Monke generates Mana Shield. Dan D'Monke deals more damage per Mana Shield.*

- **Attack › Weapon › Projectile (BaseProjectile) › Damage**: damage 4 → damage 6
- new **Attack › Weapon › Projectile (BaseProjectile) › ProjectileCreateShieldOnPop**: shield Per Pop 1 · max Extra Shield 100
- new **Attack › Weapon › Projectile (BaseProjectile) › DamageModifierForManaShield**: percent Per Shield 1 · multiplier Per Shield 0.01
- **Attack › Weapon › AlternateProjectile (Distraction) › Projectile (DistractionProjectile) › Damage**: damage 4 → damage 6
- new **Attack › Weapon › AlternateProjectile (Distraction) › Projectile (DistractionProjectile) › ProjectileCreateShieldOnPop**: shield Per Pop 1 · max Extra Shield 100
- new **Attack › Weapon › AlternateProjectile (Distraction) › Projectile (DistractionProjectile) › DamageModifierForManaShield**: percent Per Shield 1 · multiplier Per Shield 0.01
- new **Attack › Weapon › AlternateProjectile (Taunt) › Projectile (TauntProjectile) › ProjectileCreateShieldOnPop**: shield Per Pop 1 · max Extra Shield 100
- new **Attack › Weapon › AlternateProjectile (Taunt) › Projectile (TauntProjectile) › DamageModifierForManaShield**: percent Per Shield 1 · multiplier Per Shield 0.01
- **Attack › Weapon › AlternateProjectile (Flurry1) › Projectile (BaseProjectile) › Damage**: damage 4 → damage 6
- new **Attack › Weapon › AlternateProjectile (Flurry1) › Projectile (BaseProjectile) › ProjectileCreateShieldOnPop**: shield Per Pop 1 · max Extra Shield 100
- new **Attack › Weapon › AlternateProjectile (Flurry1) › Projectile (BaseProjectile) › DamageModifierForManaShield**: percent Per Shield 1 · multiplier Per Shield 0.01
- **Attack › Weapon › AlternateProjectile (Flurry2) › Projectile (BaseProjectile) › Damage**: damage 4 → damage 6
- new **Attack › Weapon › AlternateProjectile (Flurry2) › Projectile (BaseProjectile) › ProjectileCreateShieldOnPop**: shield Per Pop 1 · max Extra Shield 100
- new **Attack › Weapon › AlternateProjectile (Flurry2) › Projectile (BaseProjectile) › DamageModifierForManaShield**: percent Per Shield 1 · multiplier Per Shield 0.01
- new **Ability (Transform Ability) › MorphTower › Tower (MasquedMacaque 19)**: tower MasquedMacaque 19
- removed **Ability (Transform Ability) › MorphTower › Tower (MasquedMacaque 18)**

### Level 20
*The more perilous the battle, the more powerful Dan D'Monke becomes. Damage increases the more Bloons there are, and attack speed increases the closer Bloons are to leaking.*

- new **Attack › Weapon › Projectile (BaseProjectile) › DamageModifierWrath**: rbe Threshold 20000 · damage 1 · max Damage Boost 15
- **Attack › Weapon › AlternateProjectile (Distraction) › Projectile (DistractionProjectile) › Damage**: damage 6 → damage 20
- new **Attack › Weapon › AlternateProjectile (Distraction) › Projectile (DistractionProjectile) › DamageModifierWrath**: rbe Threshold 20000 · damage 1 · max Damage Boost 15
- new **Attack › Weapon › AlternateProjectile (Taunt) › Projectile (TauntProjectile) › DamageModifierWrath**: rbe Threshold 20000 · damage 1 · max Damage Boost 15
- new **Attack › Weapon › AlternateProjectile (Flurry1) › Projectile (BaseProjectile) › DamageModifierWrath**: rbe Threshold 20000 · damage 1 · max Damage Boost 15
- new **Attack › Weapon › LeakDangerAttackSpeed**: max Rate Increase Percent 1
- new **Attack › Weapon › AlternateProjectile (Flurry2) › Projectile (BaseProjectile) › DamageModifierWrath**: rbe Threshold 20000 · damage 1 · max Damage Boost 15
- new **Ability (Transform Ability) › CreateProjectileOnAbilityActivate › Projectile (LightningSpawner) › CreateProjectileOnInterval › Projectile (LightningProj) › DamageModifierWrath**: rbe Threshold 20000 · damage 1 · max Damage Boost 15
- new **Ability (Transform Ability) › MorphTower › Tower (MasquedMacaque 20)**: tower MasquedMacaque 20
- removed **Ability (Transform Ability) › MorphTower › Tower (MasquedMacaque 19)**

> [!abstract]- Full stats at level 20
> - **Tower** range 34.5
> - **HealLeakOverTime** tick Length 1 · health Per Tick 1 · max Health Recovered 100 · tick Length Frames 60
> - **Attack** camo ✗
>   - **Weapon** cooldown 0.5s
>     - **Projectile (BaseProjectile)** pierce 10
>       - **Damage** damage 6 · can't damage Lead, Frozen
>       - **Travel** speed 500 · lasts 0.0862s
>       - **ProjectileCreateShieldOnPop** shield Per Pop 1 · max Extra Shield 100
>       - **DamageModifierWrath** rbe Threshold 20000 · damage 1 · max Damage Boost 15
>       - **DamageModifierForManaShield** percent Per Shield 1 · multiplier Per Shield 0.01
>     - **AlternateProjectile (Distraction)** every 4
>       - **Projectile (DistractionProjectile)** pierce 10
>         - **Damage** damage 20 · can't damage Lead, Frozen
>         - **Travel** speed 500 · lasts 0.0862s
>         - **Wind** distance Min 100 · distance Max 200 · chance 1 · affect Moab yes · distance Scale For Tags 0.05 · distance Scale For Tags Tags Moabs · distance Scale For Tags Tags List Moabs · speed Multiplier 1 · tag Filter Lead, Zomg, Ddt, Bad · tag Inclusive yes
>         - **ProjectileCreateShieldOnPop** shield Per Pop 1 · max Extra Shield 100
>         - **DamageModifierWrath** rbe Threshold 20000 · damage 1 · max Damage Boost 15
>         - **DamageModifierForManaShield** percent Per Shield 1 · multiplier Per Shield 0.01
>     - **AlternateProjectile (Taunt)** every 24
>       - **Projectile (TauntProjectile)** pierce 45
>         - **FilterWithTags** inclusive yes
>         - **Wind** distance Min 100 · distance Max 150 · chance 0.75 · affect Moab yes · distance Scale For Tags 0.25 · distance Scale For Tags Tags Moabs · distance Scale For Tags Tags List Moabs · speed Multiplier 1 · tag Filter Lead, Zomg, Ddt, Bad · tag Inclusive yes
>         - **AddBonusDamagePerHitToBloon** lasts 20s · per Hit Damage Addition 1 · layers ∞
>           - **FilterWithTags** inclusive yes
>         - **ProjectileCreateShieldOnPop** shield Per Pop 1 · max Extra Shield 100
>         - **Applies to bloon** layers ∞ · lasts -1s · stack Count 1
>           - **FilterWithTags** inclusive yes
>           - **ReduceLeakDamage** multiplier 0.5
>         - **Lifetime** lasts 0.05s
>         - **DamageModifierWrath** rbe Threshold 20000 · damage 1 · max Damage Boost 15
>         - **DamageModifierForManaShield** percent Per Shield 1 · multiplier Per Shield 0.01
>     - **AlternateProjectile (Flurry1)** every 2
>       - **Projectile (BaseProjectile)** pierce 10
>         - **Damage** damage 6 · can't damage Lead, Frozen
>         - **Travel** speed 500 · lasts 0.0862s
>         - **ProjectileCreateShieldOnPop** shield Per Pop 1 · max Extra Shield 100
>         - **DamageModifierWrath** rbe Threshold 20000 · damage 1 · max Damage Boost 15
>         - **DamageModifierForManaShield** percent Per Shield 1 · multiplier Per Shield 0.01
>       - **EmissionOverTime** count 2 · time Between 0.05
>     - **LeakDangerAttackSpeed** max Rate Increase Percent 1
>     - **AlternateProjectile (Flurry2)** every 3
>       - **Projectile (BaseProjectile)** pierce 10
>         - **Damage** damage 6 · can't damage Lead, Frozen
>         - **Travel** speed 500 · lasts 0.0862s
>         - **ProjectileCreateShieldOnPop** shield Per Pop 1 · max Extra Shield 100
>         - **DamageModifierWrath** rbe Threshold 20000 · damage 1 · max Damage Boost 15
>         - **DamageModifierForManaShield** percent Per Shield 1 · multiplier Per Shield 0.01
>       - **EmissionOverTime** count 3 · time Between 0.05
> - **Ability (Transform Ability)** cooldown 20s
>   - **CreateProjectileOnAbilityActivate** follow Tower yes
>     - **Projectile (LightningSpawner)** max pierce 1 · pierce 1
>       - **Lifetime** lasts 3s
>       - **CreateProjectileOnInterval** only If Has Target yes · range 34.5
>         - **Projectile (LightningProj)** max pierce 5 · pierce 5
>           - **Damage** damage 4 · can't damage Purple
>           - **Lightning** splits 2 · split Range 86 · delay 0.05
>           - **DamageModifierWrath** rbe Threshold 20000 · damage 1 · max Damage Boost 15
>   - **Attack speed boost** multiplier 0.75 · dont Block Activation yes · lasts 15s · dont Remove Mutator On Destroy yes
>   - **MorphTower** mutate Self yes · max Tier ∞ · max Cost ∞ · max Towers 1 · can Tower Still Upgrade yes · save Mutator yes · animation Index During Morph Delay 6 · lasts -1s · morph Delay 3
>     - **Tower (MasquedMacaque 20)** tower MasquedMacaque 20
> - **Attack (NetTrap)** camo ✓
>   - **Weapon** cooldown 9s
>     - **Projectile (Collidable)** pierce ∞
>       - **FilterOutTag** tag Moabs
>         - **FilterOutTag** tag Moabs
>       - **Lifetime** use Round Time yes · lasts 45s
>       - **ArriveAtTarget** time To Take 0.9
>       - **ClearHitBloons** every 0.1
>       - **DestroyWhenCollidingWith** collision Count 4
>         - **Projectile (ExplosionSpawner)** max pierce 1 · pierce 1 · can Collision Be Blocked By Map Los yes · cant Create Sub Projectiles yes
>           - **Lifetime** rounds 1 · lasts 5s
>           - **CreateProjectileOnInterval** only Emit Once yes
>             - **Projectile (Explosion)** pierce 12 · can Collision Be Blocked By Map Los yes
>               - **FilterWithTags** inclusive yes
>               - **Lifetime** rounds 1 · lasts 0.1s
>                 - **FilterWithTags** inclusive yes
>               - **Slow** layers ∞ · lasts 12s · multiplier 0.5
>   - **TargetTrack** max Offset 2
> - **Ability (Teleport)** cooldown 15s
>   - **Redeploy** tower Suspend Frames 15 · helper Message Invalid Locs Key DanDMonkeTeleportInvalidTarget
> - **Ability (Battlecry)** cooldown 45s
>   - **ActivateIgnoreStunSupportZone** range 34.5 · max Num Towers Modified ∞ · can Effect This Tower yes · lasts 10s · use Tower Range yes · one Shot In Range yes · stun Mutators DynamiteBloonStun, TowerStun
>   - **ActivateDamageModifierSupportZone** range 34.5 · max Num Towers Modified ∞ · can Affect This Tower yes · one Shot In Range yes · lasts 10s
>     - **DamageModifierForBloonState** damage Multiplier 1.5 · apply Over Max Damage yes
>   - **ActivateRateSupportZone** range 34.5 · rate Modifier 1.2 · max Num Towers Modified ∞ · can Effect This Tower yes · lasts 10s · use Tower Range yes · one Shot In Range yes
>   - **ActivateNearbyOnLeakAbilitiesOnAbility** range 34.5
> - **Ability (Magic Barrier)** activate On Pre Leak yes · cooldown 12s
>     - **Projectile (MagicBarrierProjectile)** pierce 30 · cant Create Sub Projectiles yes
>       - **FilterBloonIfDamageType** if Cant Hit Bloon Properties 9
>         - **Damage** can't damage Lead, Purple
>       - **FilterOutTag** tag Moabs
>       - **Damage** can't damage Lead, Purple
>       - **PushBack** push Amount 20
>       - **Lifetime** use Round Time yes · lasts 12s
>       - **Slow** layers ∞ · lasts 3s
>         - **FilterBloonIfDamageType** if Cant Hit Bloon Properties 9
>           - **Damage** can't damage Lead, Purple
>         - **FilterOutTag** tag Moabs
>     - **SingleEmissionAtTrackExit** distance From Edge 9
>   - **LeakDamageMultiplier** multiplier 0.5 · mutation ID magicbarrier:leakdamage · duration Frames 3
>     - **FilterWithTags** inclusive yes
> - **Ability (QuickThinking)** activate On Pre Leak yes · cooldown 60s
>   - **AbilityCancelLeak** duration Frames 360
>   - **CreateProjectileOnAbilityActivate** chance 1
>     - **Projectile (QuickThinkingProjectile)** max pierce 40 · pierce 40
>       - **Wind (WindBloon)** distance Min 300 · distance Max 450 · chance 1 · speed Multiplier 5
>       - **Wind (WindMoab)** distance Min 300 · distance Max 450 · chance 1 · affect Moab yes · distance Scale For Tags 0.75 · distance Scale For Tags Tags Moab · distance Scale For Tags Tags List Moab · speed Multiplier 5 · tag Filter Moab · tag Inclusive yes
>       - **Wind (WindDdt)** distance Min 300 · distance Max 450 · chance 1 · affect Moab yes · distance Scale For Tags 0.75 · distance Scale For Tags Tags Ddt · distance Scale For Tags Tags List Ddt · speed Multiplier 5 · tag Filter Ddt · tag Inclusive yes
>       - **Wind (WindBfb)** distance Min 300 · distance Max 450 · chance 1 · affect Moab yes · distance Scale For Tags 0.5 · distance Scale For Tags Tags Bfb · distance Scale For Tags Tags List Bfb · speed Multiplier 5 · tag Filter Bfb · tag Inclusive yes
>       - **Wind (WindZomg)** distance Min 300 · distance Max 450 · chance 1 · affect Moab yes · distance Scale For Tags 0.3 · distance Scale For Tags Tags Zomg · distance Scale For Tags Tags List Zomg · speed Multiplier 5 · tag Filter Zomg · tag Inclusive yes
>       - **CollideExtraPierceReduction (PierceMoab)** bloon Tag Moab · extra Amount 4
>       - **CollideExtraPierceReduction (PierceDdt)** bloon Tag Ddt · extra Amount 5
>       - **CollideExtraPierceReduction (PierceBfb)** bloon Tag Bfb · extra Amount 6
>       - **CollideExtraPierceReduction (PierceZomg)** bloon Tag Zomg · extra Amount 19
>       - **Lifetime** lasts 6s
>     - **SingleEmissionAtTrackExit** distance From Edge 9
>   - **LeakDamageMultiplier** multiplier 0.5 · mutation ID QuickThinkingLeakReduction · duration Frames 360
> - **BuffBlowbackZone** range ∞ · multiplier 1.4
