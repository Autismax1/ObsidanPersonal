---
tags:
  - btd6/hero
cost: 850
cost_hard: 920
xp_scale: 1.5
range: 55
pierce: 10
cooldown: 1.4
camo: true
role: "Ice Shaper"
---

# Silas

[[Bloons TD 6]] › [[Heroes]] · **Ice Shaper** · game data v57.4

> [!summary] At a glance
> *Silas developed his calm demeanor surviving alone in harsh conditions. Commands the power of ice and boosts the power of ice attacks. Can be placed on land or water.*
> **Cost** **$850** · E $725 · H $920 · I $1,020 · **XP to level 20** 320,340 (×1.5 of Quincy, [[Costs and XP#Hero XP|hero XP]])
> **Placed on** land, water · **Range** 55 · **Damage** — · **Pierce** 10 · **Cooldown** 1.4s · **Camo** ✓

%% col-start %%
%% col-break:50,b:blue-soft,sb:1,bc:blue %%
**Level 1 stats**
- **Tower** range 55
- **FreezeNearbyWater** display Priority 1
- **Attack** camo ✓
  - **Weapon** cooldown 1.4s
    - **EmitFromSharedTowers** shared Tower Types IceMonkey
    - **Projectile (BaseProjectile)** pierce 10
      - **Damage** can't damage White, Purple
      - **SilasTrackTarget** rotation 9 · minimum Speed 20 · maximum Speed 600 · acceleration 10 · lasts 2.5s · spawn Marker 0, 5.7 · projectile Wait Time 0.5
      - **SilasApplyRime** speed Modifier 0.5 · moab Speed Modifier 0.95 · ddt Speed Modifier 0.95 · bfb Speed Modifier 0.95 · zomg Speed Modifier 0.95 · rime Mutation Id Silas:Rime · rime Overlay Type RimeOverlay · mutation Prio 4 · freeze Layers 3 · freeze Mutation Id Ice:Regular:Freeze · freeze Cascade Mutators yes · freeze Apply After Damage yes · freeze Lifespan 2.5 · freeze Overlay Type Ice
        - **IncreaseDamageFromType** amount 1 · damage Types Cold, Frigid, Shatter, Glacier · use Original Type yes
        - **Damage** can't damage White, Purple
        - **Projectile (Explosion)** pierce 3
          - **Damage** damage 1 · can't damage Lead, White
          - **Lifetime** lasts 0.1s
          - **DamageModifierForBloonState** bloon State Freeze · bloon States Freeze · damage Multiplier 1 · damage Additive 1 · apply Over Max Damage yes · must Be Modified yes
      - **Bounces to new target** distance 55 · min Distance 1 · max Bounces ∞
- **SlowBloonsZone** zone Radius 30 · speed Scale 0.85
  - **FilterWithTags** inclusive yes
%% col-break:50,b:green-soft,sb:1,bc:green %%
**Levels**

| Lvl | XP | What it adds |
|---|---|---|
| 1 | 0 | Silas attacks with magical ice. Hit Bloons are rimed. Already rimed Bloons are frozen. Already rimed and frozen Bloons burst in an icy explosion. Bloons are slowed near Silas. |
| 2 | 270 | Ice Monkeys in radius create orbiting Ice Fragment projectiles when they attack. |
| 3 | 960 | Frostbite ability: Silas can hit all Bloons while active. When hitting frozen Bloons, target takes extra damage based on remaining freeze time. |
| 4 | 2,460 | Ice Walls form on the track near Silas. Ice Walls push back and freeze Bloons. MOABs are frozen for less time. |
| 5 | 5,250 | White Bloons are less resistant to Ice attacks. Monkeys that freeze Bloons freeze them for longer. |
| 6 | 10,170 | Silas can attack Bloons in the range of Ice Monkeys anywhere. |
| 7 | 17,940 | Frozen Cascade ability: Creates a shattering blast of ice around Silas then other Ice Monkeys and Coldchain Skywardens, spreading out from Silas. Frozen Bloons take extra damage from ability. |
| 8 | 30,420 | Buffs the ranges of all Ice Monkeys and Coldchain Skywardens, and grants more Hero XP for each Tier 3 Ice Monkey. |
| 9 | 44,490 | Frozen Bloons damaged during Frostbite take more damage. Ice Fragment damage & pierce increased. |
| 10 | 64,920 | Frozen Burial ability: Immediately freezes and damages all Bloons, dealing far more damage to already frozen Bloons. Then fills the track with Ice Walls. |
| 11 | 89,490 | Slowing aura around Silas slows Bloons more, and can slow MOABs. Rime slows MOABs by more. |
| 12 | 111,090 | Ice Walls can hit more Bloons and last longer. Rime explosion does more damage. |
| 13 | 136,065 | Ice Monkey Tier 5s are cheaper, and you can build a 4th Tier 5 of any path. White Bloons lose all resistance to Ice attacks. |
| 14 | 158,475 | Ice Monkeys create more orbiting Ice Fragments when they attack. |
| 15 | 183,045 | Frozen Bloons take more damage from all abilities. Frostbite lasts longer, and Frozen Cascade and Frozen Burial have shorter cooldowns. |
| 16 | 209,775 | Rime explosion does even more damage, and orbiting Ice Fragments do more damage to frozen Bloons. |
| 17 | 238,665 | Tier 3 Ice Monkeys create even more orbiting Ice Fragments. |
| 18 | 269,715 | Slowing aura around Silas slows Bloons even more. Rimed Bloons take even more damage from Ice attacks, rime explosion damage increased even further. |
| 19 | 294,420 | Ice Walls have more pierce & lifespan. Ice Fragments pierce more and deal even more damage to frozen Bloons. |
| 20 | 320,340 | Frozen Bloons take even more damage during Frostbite. Silas creates Ice Walls more often. Monkeys that freeze Bloons freeze them yet longer again. |
%% col-end %%

## Level by level

Each level compared to the one before. XP in the table is the total from level 1, before Monkey Knowledge.

### Level 2
*Ice Monkeys in radius create orbiting Ice Fragment projectiles when they attack.*

- new **AddBehaviorToTowerTypeSupport**: tower Type Ids IceMonkey
- new **AddBehaviorToTowerTypeSupport › FilterInBaseTowerId**: base Ids IceMonkey
- new **AddBehaviorToTowerTypeSupport › SilasIceFragments**: ice Fragment Level 1 · inner Orbit Rotation Time 1 · inner Orbit Distance 20 · max Inner Orbit Shards 3 · is Inner Orbit Counter Clockwise yes · middle Orbit Rotation Time 1 · middle Orbit Distance 30 · max Middle Orbit Shards 3 · middle Orbit Minimum Tower Tier 2 · outer Orbit Rotation Time 1 · outer Orbit Distance 40 · max Outer Orbit Shards 3 · is Outer Orbit Counter Clockwise yes · outer Orbit Minimum Tower Tier 3
- new **AddBehaviorToTowerTypeSupport › SilasIceFragments › Projectile (IceFragment)**: pierce 6
- new **AddBehaviorToTowerTypeSupport › SilasIceFragments › Projectile (IceFragment) › FilterBloonIfDamageType**: if Cant Hit Bloon Properties 4
- new **AddBehaviorToTowerTypeSupport › SilasIceFragments › Projectile (IceFragment) › Damage**: damage 1 · can't damage White, Purple
- new **AddBehaviorToTowerTypeSupport › SilasIceFragments › Projectile (IceFragment) › TrackManuallyGivenTarget**: turn Rate 6 · minumum Speed 120 · maximum Speed 360 · acceleration Speed 70 · projectile Life Span 10
- new **AddBehaviorToTowerTypeSupport › SilasIceFragments › Projectile (IceFragment) › DamageModifierForBloonState**: bloon State Freeze · bloon States Freeze · damage Multiplier 1 · damage Additive 1 · apply Over Max Damage yes · must Be Modified yes
- new **AddBehaviorToTowerTypeSupport › SilasIceFragments › Projectile (IceFragment) › ClearHitBloons**: every 1
- new **SilasIceFragments**: ice Fragment Level 1 · inner Orbit Rotation Time 1 · inner Orbit Distance 20 · max Inner Orbit Shards 3 · is Inner Orbit Counter Clockwise yes · middle Orbit Rotation Time 1 · middle Orbit Distance 30 · max Middle Orbit Shards 3 · middle Orbit Minimum Tower Tier 2 · outer Orbit Rotation Time 1 · outer Orbit Distance 40 · max Outer Orbit Shards 3 · is Outer Orbit Counter Clockwise yes · outer Orbit Minimum Tower Tier 3
- new **SilasIceFragments › Projectile (IceFragment)**: pierce 6
- new **SilasIceFragments › Projectile (IceFragment) › FilterBloonIfDamageType**: if Cant Hit Bloon Properties 4
- new **SilasIceFragments › Projectile (IceFragment) › Damage**: damage 1 · can't damage White, Purple
- new **SilasIceFragments › Projectile (IceFragment) › TrackManuallyGivenTarget**: turn Rate 6 · minumum Speed 120 · maximum Speed 360 · acceleration Speed 70 · projectile Life Span 10
- new **SilasIceFragments › Projectile (IceFragment) › DamageModifierForBloonState**: bloon State Freeze · bloon States Freeze · damage Multiplier 1 · damage Additive 1 · apply Over Max Damage yes · must Be Modified yes
- new **SilasIceFragments › Projectile (IceFragment) › ClearHitBloons**: every 1

### Level 3
*Frostbite ability: Silas can hit all Bloons while active. When hitting frozen Bloons, target takes extra damage based on remaining freeze time.*

- new **Ability (Frostbite)**: cooldown 30s
- new **Ability (Frostbite) › ChangeDamageType**: cant Be Absorbed yes
- new **Ability (Frostbite) › MutateProjectileOnAbility**: cant Be Absorbed yes
- new **Ability (Frostbite) › MutateProjectileOnAbility › Projectile (BaseProjectile)**: pierce 10
- new **Ability (Frostbite) › MutateProjectileOnAbility › Projectile (BaseProjectile) › Damage**: can't damage White, Purple
- new **Ability (Frostbite) › MutateProjectileOnAbility › Projectile (BaseProjectile) › SilasTrackTarget**: rotation 9 · minimum Speed 20 · maximum Speed 600 · acceleration 10 · lasts 2.5s · spawn Marker 0, 5.7 · projectile Wait Time 0.5
- new **Ability (Frostbite) › MutateProjectileOnAbility › Projectile (BaseProjectile) › SilasApplyRime**: speed Modifier 0.5 · moab Speed Modifier 0.95 · ddt Speed Modifier 0.95 · bfb Speed Modifier 0.95 · zomg Speed Modifier 0.95 · rime Mutation Id Silas:Rime · rime Overlay Type RimeOverlay · mutation Prio 4 · freeze Layers 3 · freeze Mutation Id Ice:Regular:Freeze · freeze Cascade Mutators yes · freeze Apply After Damage yes · freeze Lifespan 2.5 · freeze Overlay Type Ice
- new **Ability (Frostbite) › MutateProjectileOnAbility › Projectile (BaseProjectile) › SilasApplyRime › IncreaseDamageFromType**: amount 1 · damage Types Cold, Frigid, Shatter, Glacier · use Original Type yes
- new **Ability (Frostbite) › MutateProjectileOnAbility › Projectile (BaseProjectile) › SilasApplyRime › Damage**: can't damage White, Purple
- new **Ability (Frostbite) › MutateProjectileOnAbility › Projectile (BaseProjectile) › SilasApplyRime › Projectile (Explosion)**: pierce 3
- new **Ability (Frostbite) › MutateProjectileOnAbility › Projectile (BaseProjectile) › SilasApplyRime › Projectile (Explosion) › Damage**: damage 1 · can't damage Lead, White
- new **Ability (Frostbite) › MutateProjectileOnAbility › Projectile (BaseProjectile) › SilasApplyRime › Projectile (Explosion) › Lifetime**: lasts 0.1s
- new **Ability (Frostbite) › MutateProjectileOnAbility › Projectile (BaseProjectile) › SilasApplyRime › Projectile (Explosion) › DamageModifierForBloonState**: bloon State Freeze · bloon States Freeze · damage Multiplier 1 · damage Additive 1 · apply Over Max Damage yes · must Be Modified yes
- new **Ability (Frostbite) › MutateProjectileOnAbility › Projectile (BaseProjectile) › Bounces to new target**: distance 55 · min Distance 1 · max Bounces ∞

### Level 4
*Ice Walls form on the track near Silas. Ice Walls push back and freeze Bloons. MOABs are frozen for less time.*

- new **Attack (Icewall)**: camo ✓ · range 45
- new **Attack (Icewall) › Weapon**: cooldown 10s
- new **Attack (Icewall) › Weapon › Projectile**: pierce 15
- new **Attack (Icewall) › Weapon › Projectile › FilterWithTags**: inclusive yes
- new **Attack (Icewall) › Weapon › Projectile › Filter › FilterWithTags**: inclusive yes
- new **Attack (Icewall) › Weapon › Projectile › Lifetime**: rounds 1 · use Round Time yes · lasts 15s
- new **Attack (Icewall) › Weapon › Projectile › ClearHitBloons**: every 3
- new **Attack (Icewall) › Weapon › Projectile › Freeze**: layers 10 · can Freeze Moabs yes · lasts 3s
- new **Attack (Icewall) › Weapon › Projectile › FreezeModifierForTags**: freeze Id Silas:Regular:Freeze · freeze Time Multiplier 0.3333
- new **Attack (Icewall) › Weapon › Projectile › CollideExtraPierceReduction**: bloon Tag Moabs · extra Amount 29 · destroy Projectile If Pierce Not Enough yes
- new **Attack (Icewall) › Weapon › Projectile › Knockback**: moab Multiplier 5 · lasts 0.1s
- new **Attack (Icewall) › TargetTrack**: max Offset 0.5 · only Target Paths With Bloons yes

### Level 5
*White Bloons are less resistant to Ice attacks. Monkeys that freeze Bloons freeze them for longer.*

- new **AddBehaviorToBloonInZone**: zone Radius ∞
- new **AddBehaviorToBloonInZone › IgnoreDmgImmunity**: remove Bloon Properties 4 · chance 0.5
- new **FreezeDurationSupport**: is Global yes · multiplier 0.5
- new **FreezeDurationSupport › FilterTowerBehavior**: tower Behaviors FreezeModel, ChilledModel · is Inclusive yes

### Level 6
*Silas can attack Bloons in the range of Ice Monkeys anywhere.*

- **Attack › Weapon › EmitFromSharedTowers**: is Using Shared Range yes
- **Attack › Weapon › Projectile (BaseProjectile) › SilasTrackTarget**: is Using Shared Range yes
- **Ability (Frostbite) › MutateProjectileOnAbility › Projectile (BaseProjectile) › SilasTrackTarget**: is Using Shared Range yes

### Level 7
*Frozen Cascade ability: Creates a shattering blast of ice around Silas then other Ice Monkeys and Coldchain Skywardens, spreading out from Silas. Frozen Bloons take extra damage from ability.*

- new **Ability (Frozen Cascade)**: cooldown 60s
- new **Ability (Frozen Cascade) › FrozenCascade**: tower Id IceMonkey,Skywarden · max Explosions 10 · time Scale 2
- new **Ability (Frozen Cascade) › FrozenCascade › Projectile (Explosion)**: pierce 45 · can Collision Be Blocked By Map Los yes
- new **Ability (Frozen Cascade) › FrozenCascade › Projectile (Explosion) › Damage**: damage 12 · can't damage Lead
- new **Ability (Frozen Cascade) › FrozenCascade › Projectile (Explosion) › Lifetime**: lasts 0.1s
- new **Ability (Frozen Cascade) › FrozenCascade › Projectile (Explosion) › DamageModifierForBloonState**: bloon State Freeze · bloon States Freeze · damage Multiplier 1 · damage Additive 8
- new **Ability (Frozen Cascade) › FrozenCascade › Projectile (Explosion) › Freeze**: layers 10 · cascade Mutators yes · apply After Damage yes · lasts 9s
- new **Ability (Frozen Cascade) › FrozenCascade › Projectile (Explosion) › Freeze › Damage**: damage 12 · can't damage Lead
- new **Ability (Frozen Cascade) › FrozenCascade › Projectile (Explosion) › AddHeatToBloon**: heat Amount -500

### Level 8
*Buffs the ranges of all Ice Monkeys and Coldchain Skywardens, and grants more Hero XP for each Tier 3 Ice Monkey.*

- new **ScaleHeroXpWithTowerCount**: tower Ids IceMonkey,Skywarden · percent Per Tower 5 · max Percent 50
- new **Range buff (Support_IceMonkey)**: is Global yes · additive 5
- new **Range buff (Support_IceMonkey) › FilterInBaseTowerId**: base Ids IceMonkey
- new **Range buff (RangeSupportSkywarden_SilasColdchainRange)**: is Global yes · multiplier 0.1
- new **Range buff (RangeSupportSkywarden_SilasColdchainRange) › FilterInBaseTowerId**: base Ids Skywarden
- new **Range buff (RangeSupportSkywarden_SilasColdchainRange) › FilterInTowerTiers**: path1 Max Tier ∞ · path2 Max Tier ∞ · path3 Min Tier 3 · path3 Max Tier ∞

### Level 9
*Frozen Bloons damaged during Frostbite take more damage. Ice Fragment damage & pierce increased.*

- **Ability (Frostbite) › MutateProjectileOnAbility**: mutator Priority 1
- **AddBehaviorToTowerTypeSupport › SilasIceFragments › Projectile (IceFragment)**: pierce 6 → pierce 12
- **AddBehaviorToTowerTypeSupport › SilasIceFragments › Projectile (IceFragment) › DamageModifierForBloonState**: damage Additive 1 → damage Additive 2
- **SilasIceFragments › Projectile (IceFragment)**: pierce 6 → pierce 12
- **SilasIceFragments › Projectile (IceFragment) › DamageModifierForBloonState**: damage Additive 1 → damage Additive 2

### Level 10
*Frozen Burial ability: Immediately freezes and damages all Bloons, dealing far more damage to already frozen Bloons. Then fills the track with Ice Walls.*

- new **Ability (Frozen Burial)**: cooldown 90s
- new **Ability (Frozen Burial) › CreateProjectileOnAbilityActivate › Projectile (FrozenBurialExplosion)**: pierce ∞
- new **Ability (Frozen Burial) › CreateProjectileOnAbilityActivate › Projectile (FrozenBurialExplosion) › Damage**: damage 1 · can't damage White
- new **Ability (Frozen Burial) › CreateProjectileOnAbilityActivate › Projectile (FrozenBurialExplosion) › Lifetime**: lasts 0.1s
- new **Ability (Frozen Burial) › CreateProjectileOnAbilityActivate › Projectile (FrozenBurialExplosion) › DamageModifierForBloonState**: bloon State Freeze · bloon States Freeze · damage Multiplier 1 · damage Additive 40
- new **Ability (Frozen Burial) › CreateProjectileOnAbilityActivate › Projectile (FrozenBurialExplosion) › Freeze**: layers 10 · can Freeze Moabs yes · cascade Mutators yes · apply After Damage yes · lasts 6s
- new **Ability (Frozen Burial) › CreateProjectileOnAbilityActivate › Projectile (FrozenBurialExplosion) › Freeze › Damage**: damage 1 · can't damage White
- new **Ability (Frozen Burial) › CreateProjectileOnAbilityActivate › Projectile (FrozenBurialExplosion) › FreezeModifierForTags**: freeze Id Silas:Regular:Freeze · freeze Time Multiplier 0.5
- new **Ability (Frozen Burial) › CreateProjectileOnAbilityActivate › Projectile (FrozenBurialExplosion) › AddHeatToBloon**: heat Amount -8000
- new **Ability (Frozen Burial) › FrozenBurial**: icewall Spacing 300 · icewall Delay 30 · time Per Icewall 3
- new **Ability (Frozen Burial) › FrozenBurial › Projectile**: pierce 15
- new **Ability (Frozen Burial) › FrozenBurial › Projectile › FilterWithTags**: inclusive yes
- new **Ability (Frozen Burial) › FrozenBurial › Projectile › Filter › FilterWithTags**: inclusive yes
- new **Ability (Frozen Burial) › FrozenBurial › Projectile › Lifetime**: rounds 1 · use Round Time yes · lasts 15s
- new **Ability (Frozen Burial) › FrozenBurial › Projectile › ClearHitBloons**: every 3
- new **Ability (Frozen Burial) › FrozenBurial › Projectile › Freeze**: layers 10 · can Freeze Moabs yes · lasts 3s
- new **Ability (Frozen Burial) › FrozenBurial › Projectile › FreezeModifierForTags**: freeze Id Silas:Regular:Freeze · freeze Time Multiplier 0.3333
- new **Ability (Frozen Burial) › FrozenBurial › Projectile › CollideExtraPierceReduction**: bloon Tag Moabs · extra Amount 29 · destroy Projectile If Pierce Not Enough yes
- new **Ability (Frozen Burial) › FrozenBurial › Projectile › Knockback**: moab Multiplier 5 · lasts 0.1s

### Level 11
*Slowing aura around Silas slows Bloons more, and can slow MOABs. Rime slows MOABs by more.*

- **Attack › Weapon › Projectile (BaseProjectile) › SilasApplyRime**: moab Speed Modifier 0.95 → moab Speed Modifier 0.7 · ddt Speed Modifier 0.95 → ddt Speed Modifier 0.8 · bfb Speed Modifier 0.95 → bfb Speed Modifier 0.8
- **Ability (Frostbite) › MutateProjectileOnAbility › Projectile (BaseProjectile) › SilasApplyRime**: moab Speed Modifier 0.95 → moab Speed Modifier 0.7 · ddt Speed Modifier 0.95 → ddt Speed Modifier 0.8 · bfb Speed Modifier 0.95 → bfb Speed Modifier 0.8
- new **SlowBloonsZone (silasSlowAuraNormal)**: zone Radius 30 · speed Scale 0.8 · bloon Tag Moabs · bloon Tags Moabs
- new **SlowBloonsZone (silasSlowAuraNormal) › FilterWithTags**: inclusive yes
- new **SlowBloonsZone (silasSlowAuraMoab)**: zone Radius 30 · speed Scale 0.9 · bloon Tag Moabs · bloon Tags Moabs · inclusive yes
- removed **SlowBloonsZone**
- removed **SlowBloonsZone › FilterWithTags**

### Level 12
*Ice Walls can hit more Bloons and last longer. Rime explosion does more damage.*

- **Attack › Weapon › Projectile (BaseProjectile) › SilasApplyRime › Projectile (Explosion) › Damage**: damage 1 → damage 5
- **Attack (Icewall) › Weapon › Projectile**: pierce 15 → pierce 30
- **Attack (Icewall) › Weapon › Projectile › Lifetime**: lasts 15s → lasts 20s
- new **Attack (Icewall) › Weapon › Projectile › CollideExtraPierceReduction (PierceDdt)**: bloon Tag Ddt · extra Amount 7 · destroy Projectile If Pierce Not Enough yes
- new **Attack (Icewall) › Weapon › Projectile › CollideExtraPierceReduction (PierceMoab)**: bloon Tag Moab · extra Amount 4 · destroy Projectile If Pierce Not Enough yes
- new **Attack (Icewall) › Weapon › Projectile › CollideExtraPierceReduction (PierceBfb)**: bloon Tag Bfb · extra Amount 14 · destroy Projectile If Pierce Not Enough yes
- new **Attack (Icewall) › Weapon › Projectile › CollideExtraPierceReduction (PierceZomg)**: bloon Tag Zomg · extra Amount 29 · destroy Projectile If Pierce Not Enough yes
- **Ability (Frostbite) › MutateProjectileOnAbility › Projectile (BaseProjectile) › SilasApplyRime › Projectile (Explosion) › Damage**: damage 1 → damage 5
- **Ability (Frozen Burial) › FrozenBurial › Projectile**: pierce 15 → pierce 30
- **Ability (Frozen Burial) › FrozenBurial › Projectile › Lifetime**: lasts 15s → lasts 20s
- new **Ability (Frozen Burial) › FrozenBurial › Projectile › CollideExtraPierceReduction (PierceDdt)**: bloon Tag Ddt · extra Amount 7 · destroy Projectile If Pierce Not Enough yes
- new **Ability (Frozen Burial) › FrozenBurial › Projectile › CollideExtraPierceReduction (PierceMoab)**: bloon Tag Moab · extra Amount 4 · destroy Projectile If Pierce Not Enough yes
- new **Ability (Frozen Burial) › FrozenBurial › Projectile › CollideExtraPierceReduction (PierceBfb)**: bloon Tag Bfb · extra Amount 14 · destroy Projectile If Pierce Not Enough yes
- new **Ability (Frozen Burial) › FrozenBurial › Projectile › CollideExtraPierceReduction (PierceZomg)**: bloon Tag Zomg · extra Amount 29 · destroy Projectile If Pierce Not Enough yes
- removed **Attack (Icewall) › Weapon › Projectile › CollideExtraPierceReduction**
- removed **Ability (Frozen Burial) › FrozenBurial › Projectile › CollideExtraPierceReduction**

### Level 13
*Ice Monkey Tier 5s are cheaper, and you can build a 4th Tier 5 of any path. White Bloons lose all resistance to Ice attacks.*

- **AddBehaviorToBloonInZone › IgnoreDmgImmunity**: chance 0.5 → chance 1
- new **Discount**: max Stack Size 1 · discount Multiplier 0.15 · stack Limit 1 · stack Name SilasDiscountZone · tier Cap 5 · tier Min 5 · tower Base Ids IceMonkey · tower Base Id List IceMonkey · is Global yes
- new **AddBehaviorToTowerSupport**: is Global yes
- new **AddBehaviorToTowerSupport › FilterInBaseTowerId**: base Ids IceMonkey

### Level 14
*Ice Monkeys create more orbiting Ice Fragments when they attack.*

- **AddBehaviorToTowerTypeSupport › SilasIceFragments**: ice Fragment Level 1 → ice Fragment Level 2
- **AddBehaviorToTowerTypeSupport › SilasIceFragments › Projectile (IceFragment) › TrackManuallyGivenTarget**: projectile Life Span 10 → projectile Life Span 17
- **SilasIceFragments**: ice Fragment Level 1 → ice Fragment Level 2
- **SilasIceFragments › Projectile (IceFragment) › TrackManuallyGivenTarget**: projectile Life Span 10 → projectile Life Span 17

### Level 15
*Frozen Bloons take more damage from all abilities. Frostbite lasts longer, and Frozen Cascade and Frozen Burial have shorter cooldowns.*

- **Ability (Frostbite) › MutateProjectileOnAbility**: mutator Priority 1 → mutator Priority 2
- **Ability (Frozen Cascade)**: cooldown 60s → cooldown 45s
- **Ability (Frozen Cascade) › FrozenCascade › Projectile (Explosion) › DamageModifierForBloonState**: damage Additive 8 → damage Additive 23
- **Ability (Frozen Burial)**: cooldown 90s → cooldown 75s
- **Ability (Frozen Burial) › CreateProjectileOnAbilityActivate › Projectile (FrozenBurialExplosion) › DamageModifierForBloonState**: damage Additive 40 → damage Additive 120

### Level 16
*Rime explosion does even more damage, and orbiting Ice Fragments do more damage to frozen Bloons.*

- **Attack › Weapon › Projectile (BaseProjectile) › SilasApplyRime › Projectile (Explosion) › Damage**: damage 5 → damage 10
- **Ability (Frostbite) › MutateProjectileOnAbility › Projectile (BaseProjectile) › SilasApplyRime › Projectile (Explosion) › Damage**: damage 5 → damage 10
- **AddBehaviorToTowerTypeSupport › SilasIceFragments › Projectile (IceFragment)**: pierce 12 → pierce 18
- **AddBehaviorToTowerTypeSupport › SilasIceFragments › Projectile (IceFragment) › DamageModifierForBloonState**: damage Additive 2 → damage Additive 4
- **SilasIceFragments › Projectile (IceFragment)**: pierce 12 → pierce 18
- **SilasIceFragments › Projectile (IceFragment) › DamageModifierForBloonState**: damage Additive 2 → damage Additive 4

### Level 17
*Tier 3 Ice Monkeys create even more orbiting Ice Fragments.*

- **AddBehaviorToTowerTypeSupport › SilasIceFragments**: ice Fragment Level 2 → ice Fragment Level 3
- **AddBehaviorToTowerTypeSupport › SilasIceFragments › Projectile (IceFragment) › TrackManuallyGivenTarget**: projectile Life Span 17 → projectile Life Span 24
- **SilasIceFragments**: ice Fragment Level 2 → ice Fragment Level 3
- **SilasIceFragments › Projectile (IceFragment) › TrackManuallyGivenTarget**: projectile Life Span 17 → projectile Life Span 24

### Level 18
*Slowing aura around Silas slows Bloons even more. Rimed Bloons take even more damage from Ice attacks, rime explosion damage increased even further.*

- **Attack › Weapon › Projectile (BaseProjectile) › SilasApplyRime**: mutation Prio 4 → mutation Prio 3
- **Attack › Weapon › Projectile (BaseProjectile) › SilasApplyRime › IncreaseDamageFromType**: amount 1 → amount 5
- **Attack › Weapon › Projectile (BaseProjectile) › SilasApplyRime › Projectile (Explosion) › Damage**: damage 10 → damage 15
- **Ability (Frostbite) › MutateProjectileOnAbility › Projectile (BaseProjectile) › SilasApplyRime**: mutation Prio 4 → mutation Prio 3
- **Ability (Frostbite) › MutateProjectileOnAbility › Projectile (BaseProjectile) › SilasApplyRime › IncreaseDamageFromType**: amount 1 → amount 5
- **Ability (Frostbite) › MutateProjectileOnAbility › Projectile (BaseProjectile) › SilasApplyRime › Projectile (Explosion) › Damage**: damage 10 → damage 15
- **SlowBloonsZone (silasSlowAuraNormal)**: speed Scale 0.8 → speed Scale 0.7
- **SlowBloonsZone (silasSlowAuraMoab)**: speed Scale 0.9 → speed Scale 0.85

### Level 19
*Ice Walls have more pierce & lifespan. Ice Fragments pierce more and deal even more damage to frozen Bloons.*

- **Attack (Icewall) › Weapon › Projectile**: pierce 30 → pierce 60
- **Attack (Icewall) › Weapon › Projectile › Lifetime**: lasts 20s → lasts 30s
- **AddBehaviorToTowerTypeSupport › SilasIceFragments › Projectile (IceFragment)**: pierce 18 → pierce 24
- **AddBehaviorToTowerTypeSupport › SilasIceFragments › Projectile (IceFragment) › DamageModifierForBloonState**: damage Additive 4 → damage Additive 6
- **SilasIceFragments › Projectile (IceFragment)**: pierce 18 → pierce 24
- **SilasIceFragments › Projectile (IceFragment) › DamageModifierForBloonState**: damage Additive 4 → damage Additive 6
- **Ability (Frozen Burial) › FrozenBurial › Projectile**: pierce 30 → pierce 60
- **Ability (Frozen Burial) › FrozenBurial › Projectile › Lifetime**: lasts 20s → lasts 30s

### Level 20
*Frozen Bloons take even more damage during Frostbite. Silas creates Ice Walls more often. Monkeys that freeze Bloons freeze them yet longer again.*

- **Attack (Icewall) › Weapon**: cooldown 10s → cooldown 7s
- **Ability (Frostbite) › MutateProjectileOnAbility**: mutator Priority 2 → mutator Priority 3
- **FreezeDurationSupport**: multiplier 0.5 → multiplier 1.5

> [!abstract]- Full stats at level 20
> - **Tower** range 55
> - **FreezeNearbyWater** display Priority 1
> - **ScaleHeroXpWithTowerCount** tower Ids IceMonkey,Skywarden · percent Per Tower 5 · max Percent 50
> - **Attack** camo ✓
>   - **Weapon** cooldown 1.4s
>     - **EmitFromSharedTowers** is Using Shared Range yes · shared Tower Types IceMonkey
>     - **Projectile (BaseProjectile)** pierce 10
>       - **Damage** can't damage White, Purple
>       - **SilasTrackTarget** rotation 9 · minimum Speed 20 · maximum Speed 600 · acceleration 10 · lasts 2.5s · is Using Shared Range yes · spawn Marker 0, 5.7 · projectile Wait Time 0.5
>       - **SilasApplyRime** speed Modifier 0.5 · moab Speed Modifier 0.7 · ddt Speed Modifier 0.8 · bfb Speed Modifier 0.8 · zomg Speed Modifier 0.95 · rime Mutation Id Silas:Rime · rime Overlay Type RimeOverlay · mutation Prio 3 · freeze Layers 3 · freeze Mutation Id Ice:Regular:Freeze · freeze Cascade Mutators yes · freeze Apply After Damage yes · freeze Lifespan 2.5 · freeze Overlay Type Ice
>         - **IncreaseDamageFromType** amount 5 · damage Types Cold, Frigid, Shatter, Glacier · use Original Type yes
>         - **Damage** can't damage White, Purple
>         - **Projectile (Explosion)** pierce 3
>           - **Damage** damage 15 · can't damage Lead, White
>           - **Lifetime** lasts 0.1s
>           - **DamageModifierForBloonState** bloon State Freeze · bloon States Freeze · damage Multiplier 1 · damage Additive 1 · apply Over Max Damage yes · must Be Modified yes
>       - **Bounces to new target** distance 55 · min Distance 1 · max Bounces ∞
> - **Attack (Icewall)** camo ✓ · range 45
>   - **Weapon** cooldown 7s
>     - **Projectile** pierce 60
>       - **FilterWithTags** inclusive yes
>         - **FilterWithTags** inclusive yes
>       - **Lifetime** rounds 1 · use Round Time yes · lasts 30s
>       - **ClearHitBloons** every 3
>       - **Freeze** layers 10 · can Freeze Moabs yes · lasts 3s
>       - **FreezeModifierForTags** freeze Id Silas:Regular:Freeze · freeze Time Multiplier 0.3333
>       - **CollideExtraPierceReduction (PierceDdt)** bloon Tag Ddt · extra Amount 7 · destroy Projectile If Pierce Not Enough yes
>       - **CollideExtraPierceReduction (PierceMoab)** bloon Tag Moab · extra Amount 4 · destroy Projectile If Pierce Not Enough yes
>       - **CollideExtraPierceReduction (PierceBfb)** bloon Tag Bfb · extra Amount 14 · destroy Projectile If Pierce Not Enough yes
>       - **CollideExtraPierceReduction (PierceZomg)** bloon Tag Zomg · extra Amount 29 · destroy Projectile If Pierce Not Enough yes
>       - **Knockback** moab Multiplier 5 · lasts 0.1s
>   - **TargetTrack** max Offset 0.5 · only Target Paths With Bloons yes
> - **Ability (Frostbite)** cooldown 30s
>   - **ChangeDamageType** cant Be Absorbed yes
>   - **MutateProjectileOnAbility** cant Be Absorbed yes · mutator Priority 3
>     - **Projectile (BaseProjectile)** pierce 10
>       - **Damage** can't damage White, Purple
>       - **SilasTrackTarget** rotation 9 · minimum Speed 20 · maximum Speed 600 · acceleration 10 · lasts 2.5s · is Using Shared Range yes · spawn Marker 0, 5.7 · projectile Wait Time 0.5
>       - **SilasApplyRime** speed Modifier 0.5 · moab Speed Modifier 0.7 · ddt Speed Modifier 0.8 · bfb Speed Modifier 0.8 · zomg Speed Modifier 0.95 · rime Mutation Id Silas:Rime · rime Overlay Type RimeOverlay · mutation Prio 3 · freeze Layers 3 · freeze Mutation Id Ice:Regular:Freeze · freeze Cascade Mutators yes · freeze Apply After Damage yes · freeze Lifespan 2.5 · freeze Overlay Type Ice
>         - **IncreaseDamageFromType** amount 5 · damage Types Cold, Frigid, Shatter, Glacier · use Original Type yes
>         - **Damage** can't damage White, Purple
>         - **Projectile (Explosion)** pierce 3
>           - **Damage** damage 15 · can't damage Lead, White
>           - **Lifetime** lasts 0.1s
>           - **DamageModifierForBloonState** bloon State Freeze · bloon States Freeze · damage Multiplier 1 · damage Additive 1 · apply Over Max Damage yes · must Be Modified yes
>       - **Bounces to new target** distance 55 · min Distance 1 · max Bounces ∞
> - **AddBehaviorToTowerTypeSupport** tower Type Ids IceMonkey
>   - **FilterInBaseTowerId** base Ids IceMonkey
>   - **SilasIceFragments** ice Fragment Level 3 · inner Orbit Rotation Time 1 · inner Orbit Distance 20 · max Inner Orbit Shards 3 · is Inner Orbit Counter Clockwise yes · middle Orbit Rotation Time 1 · middle Orbit Distance 30 · max Middle Orbit Shards 3 · middle Orbit Minimum Tower Tier 2 · outer Orbit Rotation Time 1 · outer Orbit Distance 40 · max Outer Orbit Shards 3 · is Outer Orbit Counter Clockwise yes · outer Orbit Minimum Tower Tier 3
>     - **Projectile (IceFragment)** pierce 24
>       - **FilterBloonIfDamageType** if Cant Hit Bloon Properties 4
>       - **Damage** damage 1 · can't damage White, Purple
>       - **TrackManuallyGivenTarget** turn Rate 6 · minumum Speed 120 · maximum Speed 360 · acceleration Speed 70 · projectile Life Span 24
>       - **DamageModifierForBloonState** bloon State Freeze · bloon States Freeze · damage Multiplier 1 · damage Additive 6 · apply Over Max Damage yes · must Be Modified yes
>       - **ClearHitBloons** every 1
> - **SilasIceFragments** ice Fragment Level 3 · inner Orbit Rotation Time 1 · inner Orbit Distance 20 · max Inner Orbit Shards 3 · is Inner Orbit Counter Clockwise yes · middle Orbit Rotation Time 1 · middle Orbit Distance 30 · max Middle Orbit Shards 3 · middle Orbit Minimum Tower Tier 2 · outer Orbit Rotation Time 1 · outer Orbit Distance 40 · max Outer Orbit Shards 3 · is Outer Orbit Counter Clockwise yes · outer Orbit Minimum Tower Tier 3
>   - **Projectile (IceFragment)** pierce 24
>     - **FilterBloonIfDamageType** if Cant Hit Bloon Properties 4
>     - **Damage** damage 1 · can't damage White, Purple
>     - **TrackManuallyGivenTarget** turn Rate 6 · minumum Speed 120 · maximum Speed 360 · acceleration Speed 70 · projectile Life Span 24
>     - **DamageModifierForBloonState** bloon State Freeze · bloon States Freeze · damage Multiplier 1 · damage Additive 6 · apply Over Max Damage yes · must Be Modified yes
>     - **ClearHitBloons** every 1
> - **Ability (Frozen Cascade)** cooldown 45s
>   - **FrozenCascade** tower Id IceMonkey,Skywarden · max Explosions 10 · time Scale 2
>     - **Projectile (Explosion)** pierce 45 · can Collision Be Blocked By Map Los yes
>       - **Damage** damage 12 · can't damage Lead
>       - **Lifetime** lasts 0.1s
>       - **DamageModifierForBloonState** bloon State Freeze · bloon States Freeze · damage Multiplier 1 · damage Additive 23
>       - **Freeze** layers 10 · cascade Mutators yes · apply After Damage yes · lasts 9s
>         - **Damage** damage 12 · can't damage Lead
>       - **AddHeatToBloon** heat Amount -500
> - **Ability (Frozen Burial)** cooldown 75s
>     - **Projectile (FrozenBurialExplosion)** pierce ∞
>       - **Damage** damage 1 · can't damage White
>       - **Lifetime** lasts 0.1s
>       - **DamageModifierForBloonState** bloon State Freeze · bloon States Freeze · damage Multiplier 1 · damage Additive 120
>       - **Freeze** layers 10 · can Freeze Moabs yes · cascade Mutators yes · apply After Damage yes · lasts 6s
>         - **Damage** damage 1 · can't damage White
>       - **FreezeModifierForTags** freeze Id Silas:Regular:Freeze · freeze Time Multiplier 0.5
>       - **AddHeatToBloon** heat Amount -8000
>   - **FrozenBurial** icewall Spacing 300 · icewall Delay 30 · time Per Icewall 3
>     - **Projectile** pierce 60
>       - **FilterWithTags** inclusive yes
>         - **FilterWithTags** inclusive yes
>       - **Lifetime** rounds 1 · use Round Time yes · lasts 30s
>       - **ClearHitBloons** every 3
>       - **Freeze** layers 10 · can Freeze Moabs yes · lasts 3s
>       - **FreezeModifierForTags** freeze Id Silas:Regular:Freeze · freeze Time Multiplier 0.3333
>       - **CollideExtraPierceReduction (PierceDdt)** bloon Tag Ddt · extra Amount 7 · destroy Projectile If Pierce Not Enough yes
>       - **CollideExtraPierceReduction (PierceMoab)** bloon Tag Moab · extra Amount 4 · destroy Projectile If Pierce Not Enough yes
>       - **CollideExtraPierceReduction (PierceBfb)** bloon Tag Bfb · extra Amount 14 · destroy Projectile If Pierce Not Enough yes
>       - **CollideExtraPierceReduction (PierceZomg)** bloon Tag Zomg · extra Amount 29 · destroy Projectile If Pierce Not Enough yes
>       - **Knockback** moab Multiplier 5 · lasts 0.1s
> - **AddBehaviorToBloonInZone** zone Radius ∞
>   - **IgnoreDmgImmunity** remove Bloon Properties 4 · chance 1
> - **Range buff (Support_IceMonkey)** is Global yes · additive 5
>   - **FilterInBaseTowerId** base Ids IceMonkey
> - **Discount** max Stack Size 1 · discount Multiplier 0.15 · stack Limit 1 · stack Name SilasDiscountZone · tier Cap 5 · tier Min 5 · tower Base Ids IceMonkey · tower Base Id List IceMonkey · is Global yes
> - **SlowBloonsZone (silasSlowAuraNormal)** zone Radius 30 · speed Scale 0.7 · bloon Tag Moabs · bloon Tags Moabs
>   - **FilterWithTags** inclusive yes
> - **SlowBloonsZone (silasSlowAuraMoab)** zone Radius 30 · speed Scale 0.85 · bloon Tag Moabs · bloon Tags Moabs · inclusive yes
> - **FreezeDurationSupport** is Global yes · multiplier 1.5
>   - **FilterTowerBehavior** tower Behaviors FreezeModel, ChilledModel · is Inclusive yes
> - **AddBehaviorToTowerSupport** is Global yes
>   - **FilterInBaseTowerId** base Ids IceMonkey
> - **Range buff (RangeSupportSkywarden_SilasColdchainRange)** is Global yes · multiplier 0.1
>   - **FilterInBaseTowerId** base Ids Skywarden
>   - **FilterInTowerTiers** path1 Max Tier ∞ · path2 Max Tier ∞ · path3 Min Tier 3 · path3 Max Tier ∞
