---
tags:
  - btd6/hero
cost: 1325
cost_hard: 1430
xp_scale: 1.425
range: 50
camo: false
role: "Spirit Walker"
---

# Corvus

[[Bloons TD 6]] › [[Heroes]] · **Spirit Walker** · game data v57.4

> [!summary] At a glance
> *Corvus works well on the frontline, weakening nearby Bloons to harvest Mana and channel powerful energies through his Spirit companion.*
> **Cost** **$1,325** · E $1,125 · H $1,430 · I $1,590 · **XP to level 20** 304,329 (×1.425 of Quincy, [[Costs and XP#Hero XP|hero XP]])
> **Placed on** land · **Range** 50 · **Damage** — · **Pierce** — · **Cooldown** —s · **Camo** ✗

%% col-start %%
%% col-break:50,b:blue-soft,sb:1,bc:blue %%
**Level 1 stats**
- **Tower** range 50
- **TowerCreateTower** is Air Based Tower yes
  - **Tower (SpiritTower)** tower SpiritTower
- **Spear** locs Id Spear · initial Mana Cost 100 · spell Type 2 · unlocks At Level 1 · corvus Animation State 1 · spirit Animation State 4 · ongoing Mana Cost 10 · mana Drain Interval 1
  - **Attack (SpearAttack_Spear)** camo ✗ · range 60 · attack Through Walls yes
    - **Weapon** cooldown 2.5s
      - **Projectile** max pierce 5 · pierce 5
        - **Travel** speed 250 · lasts 1.6s
        - **On pierce used up** pierce Interval 1 · count ∞ · minimum Time Difference In Frames 18 · destroy Projectile yes
          - **Projectile (Lightning)** max pierce 4 · pierce 4
            - **Damage** damage 1 · can't damage Purple
            - **Lightning** splits 2 · split Range 86 · delay 0.05
        - **Seeking** distance ∞ · track New Targets yes · max Seek Angle 360 · ignore Seek Angle yes · turn Rate 720
- **Nourishment** locs Id Nourishment · spell Type 14 · unlocks At Level 1 · corvus Animation State 1 · spirit Animation State 22 · cooldown 60s · cash Per Mana 0.5
- **Repel** locs Id Repel · initial Mana Cost 150 · spell Type 10 · unlocks At Level 1 · corvus Animation State 1 · spirit Animation State 5 · duration 15 · cooldown 45s
  - **Projectile (Knockback)** pierce 10
    - **CorvusSpellProjectile** spell Type 10
    - **PushBack** push Amount 8
    - **ClearHitBloons** every 0.1
    - **Lifetime** rounds ∞ · lasts ∞s
    - **RefreshPierce** every 0.1
- **SpiritualWill** mana Per Second 2
- **Attack** camo ✗ · attack Through Walls yes
- **Attack (Haunt)** camo ✗ · attack Through Walls yes
  - **Weapon** cooldown 3s
    - **Projectile** max pierce 1 · pierce 1
      - **Applies to bloon** layers ∞ · lasts ∞s
        - **Haunt** bonus Energy Damage 1 · mana Per Rbe 2
          - **Projectile (Explosion)** pierce 4 · can Collision Be Blocked By Map Los yes
            - **Damage** damage 2 · can't damage Lead, Purple
            - **Lifetime** rounds 1 · lasts 0.1s
      - **Lifetime** lasts 0.05s
      - **RemoveBloonModifiers** cleanse Regen yes
    - **FilterOutTag (Haunt)** tag Moabs
    - **FilterOutTag (Haunt) #2** tag Golden
%% col-break:50,b:green-soft,sb:1,bc:green %%
**Levels**

| Lvl | XP | What it adds |
|---|---|---|
| 1 | 0 | Haunted Bloons are weakened and explode when popped, adding Mana to the Mana Pool. The Spirit attacks Bloons anywhere on the map at Corvus' command. Learns: Spear, Nourishment, Repel. |
| 2 | 257 | The Spirit grows in size and can hit more Bloons. |
| 3 | 913 | Soul Harvest ability: Harvests nearby Bloons in an instant. Learns: Echo, Haste. |
| 4 | 2,338 | The Spirit does more damage. Learns: Soul Barrier, Trample |
| 5 | 4,989 | Learns: Frostbound, Aggression, Vision |
| 6 | 9,663 | Increased damage when Haunted Bloons explode. The Spirit does more damage. Learns: Ember |
| 7 | 17,045 | Spirit Walk ability: Corvus can shift to a valid location. Learns: Ancestral Might, Malevolence |
| 8 | 28,901 | Spiritual Balance means the Mana Pool fills faster when it is nearly empty. Haste gives increased speed and agility. Learns: Storm |
| 9 | 42,268 | The Spirit's base damage increased and does extra damage to MOABs. Frostbound can hit MOABs. Soul Barrier can block more Bloons from leaking. |
| 10 | 61,677 | Dark Ritual ability: Harvests a huge number of Bloons near Corvus. Trample does more damage to more Bloons. Learns: Recovery |
| 11 | 85,019 | Spiritual Attunement means the Spirit grows in power as the Mana Pool fills. Soul Harvest does more damage, and extra damage to Ceramic Bloons. Frostbound gains permafrost. |
| 12 | 105,539 | Increased damage when Haunted Bloons explode. Spear does more damage. Repel can push MOABs. |
| 13 | 129,265 | Ancestral Might does more damage. Learns: Overload |
| 14 | 150,555 | The Spirit does more damage to Bloons. Malevolence does more damage and extra damage to Ceramic Bloons. |
| 15 | 173,897 | Ember's fire drops more often and does more damage. Nourishment gives more Cash per Mana. |
| 16 | 199,291 | Corvus has increased range. The Spirit does more damage to Bloons. |
| 17 | 226,737 | Haunted Bloons are weaker, and explosions do more damage. Soul Barrier can block more Bloons from leaking. |
| 18 | 256,235 | Storm's energy blades hit more Bloons and do more damage. Spear does more damage. |
| 19 | 279,705 | Corvus can Haunt MOAB-Class Bloons. Trample does more damage to Bloons. |
| 20 | 304,329 | The Spirit base damage increases and does extra damage to MOABs. Ancestral Might does more damage. Overload does more damage. Nourishment gives more Cash. |
%% col-end %%

## Level by level

Each level compared to the one before. XP in the table is the total from level 1, before Monkey Knowledge.

### Level 2
*The Spirit grows in size and can hit more Bloons.*

- no stat change in the model

### Level 3
*Soul Harvest ability: Harvests nearby Bloons in an instant. Learns: Echo, Haste.*

- new **Echo**: locs Id Echo · initial Mana Cost 300 · spell Type 12 · unlocks At Level 3 · corvus Animation State 1 · spirit Animation State 6 · duration 25 · cooldown 55s
- new **Echo › Tower (SpiritTower)**: tower SpiritTower
- new **Haste**: locs Id Haste · initial Mana Cost 50 · spell Type 11 · unlocks At Level 3 · corvus Animation State 1 · spirit Animation State 7 · duration 20 · cooldown 5s · orbit Speed Multiplier 1.5 · turn Speed Multiplier 1.33
- new **Ability (Soul Harvest)**: cooldown 40s
- new **Ability (Soul Harvest) › Activates attack › Attack (SoulHarvestAttack)**: camo ✗ · range 50 · attack Through Walls yes
- new **Ability (Soul Harvest) › Activates attack › Attack (SoulHarvestAttack) › Weapon**: cooldown 99999s
- new **Ability (Soul Harvest) › Activates attack › Attack (SoulHarvestAttack) › Weapon › Projectile (BaseProjectile)**: pierce 20
- new **Ability (Soul Harvest) › Activates attack › Attack (SoulHarvestAttack) › Weapon › Projectile (BaseProjectile) › Damage**: damage 20
- new **Ability (Soul Harvest) › Activates attack › Attack (SoulHarvestAttack) › Weapon › Projectile (BaseProjectile) › Lifetime**: lasts 0.05s
- new **Ability (Soul Harvest) › Activates attack › Attack (SoulHarvestAttack) › Weapon › Projectile (BaseProjectile) › AddCorvusMana**: amount On Emit 100

### Level 4
*The Spirit does more damage. Learns: Soul Barrier, Trample*

- new **SoulBarrier**: locs Id SoulBarrier · initial Mana Cost 40 · spell Type 6 · unlocks At Level 4 · corvus Animation State 1 · spirit Animation State 23 · duration 10 · cooldown 60s · mana Per Life Absorbed 1 · max Lives Absorbed 400
- new **Trample**: locs Id Trample · initial Mana Cost 180 · spell Type 13 · unlocks At Level 4 · corvus Animation State 1 · spirit Animation State 8 · cooldown 45s · speed Bonus -25 · speed Bonus Frames -0.4167
- new **Trample › Projectile (Trample)**: pierce 150
- new **Trample › Projectile (Trample) › CorvusSpellProjectile**: spell Type 13
- new **Trample › Projectile (Trample) › Damage**: damage 15 · ignore Immunity Destroy yes
- new **Trample › Projectile (Trample) › Lifetime**: rounds ∞ · lasts ∞s
- **Ability (Soul Harvest)**: cooldown 40s → cooldown 39.5s

### Level 5
*Learns: Frostbound, Aggression, Vision*

- new **Frostbound**: locs Id Frostbound · initial Mana Cost 220 · spell Type 7 · unlocks At Level 5 · corvus Animation State 1 · spirit Animation State 9 · duration 10 · cooldown 60s
- new **Frostbound › Projectile (Freeze)**: pierce 10
- new **Frostbound › Projectile (Freeze) › Freeze**: layers 2 · cascade Mutators yes · lasts 0.5s
- new **Frostbound › Projectile (Freeze) › CorvusSpellProjectile**: spell Type 7
- new **Frostbound › Projectile (Freeze) › ClearHitBloons**: every 0.1
- new **Frostbound › Projectile (Freeze) › Lifetime**: rounds ∞ · lasts ∞s
- new **Frostbound › Projectile (Freeze) › RefreshPierce**: every 0.1
- new **Aggression**: locs Id Aggression · initial Mana Cost 50 · unlocks At Level 5 · corvus Animation State 1 · spirit Animation State 10 · ongoing Mana Cost 5 · mana Drain Interval 1 · reapply On Upgrade yes · size Multiplier 1.4 · rehit Cooldown Multiplier 0.7
- new **Vision**: locs Id Vision · initial Mana Cost 170 · spell Type 15 · unlocks At Level 5 · corvus Animation State 1 · spirit Animation State 11 · duration 15 · cooldown 30s
- **Ability (Soul Harvest)**: cooldown 39.5s → cooldown 39s

### Level 6
*Increased damage when Haunted Bloons explode. The Spirit does more damage. Learns: Ember*

- new **Ember**: locs Id Ember · initial Mana Cost 150 · spell Type 8 · unlocks At Level 6 · corvus Animation State 1 · spirit Animation State 12 · duration 15 · cooldown 45s
- new **Ember › Attack (EmberAttack_Ember)**: camo ✓ · attack Through Walls yes
- new **Ember › Attack (EmberAttack_Ember) › Weapon**: cooldown 1.5s
- new **Ember › Attack (EmberAttack_Ember) › Weapon › Projectile**: pierce 10
- new **Ember › Attack (EmberAttack_Ember) › Weapon › Projectile › Damage**: damage 1 · can't damage Purple
- new **Ember › Attack (EmberAttack_Ember) › Weapon › Projectile › Lifetime**: use Round Time yes · lasts 4.5s
- new **Ember › Attack (EmberAttack_Ember) › Weapon › Projectile › ClearHitBloons**: every 0.2
- new **Ember › Attack (EmberAttack_Ember) › Weapon › Projectile › RefreshPierce**: every 0.2
- **Ability (Soul Harvest)**: cooldown 39s → cooldown 38.5s
- **Attack (Haunt) › Weapon › Projectile › Applies to bloon › Haunt › Projectile (Explosion)**: pierce 4 → pierce 8
- **Attack (Haunt) › Weapon › Projectile › Applies to bloon › Haunt › Projectile (Explosion) › Damage**: damage 2 → damage 4

### Level 7
*Spirit Walk ability: Corvus can shift to a valid location. Learns: Ancestral Might, Malevolence*

- new **Malevolence**: locs Id Malevolence · initial Mana Cost 60 · spell Type 1 · unlocks At Level 7 · corvus Animation State 3 · spirit Animation State 13 · ongoing Mana Cost 6 · mana Drain Interval 1 · absorption Duration 0.3
- new **Malevolence › Attack (MalevolenceAttack_Malevolence)**: camo ✗ · range 50 · attack Through Walls yes
- new **Malevolence › Attack (MalevolenceAttack_Malevolence) › Weapon**: cooldown 0.3s
- new **Malevolence › Attack (MalevolenceAttack_Malevolence) › Weapon › Projectile (Pulse)**: pierce 80
- new **Malevolence › Attack (MalevolenceAttack_Malevolence) › Weapon › Projectile (Pulse) › Lifetime**: lasts 0.05s
- new **Malevolence › Attack (MalevolenceAttack_Malevolence) › Weapon › Projectile (Pulse) › Damage**: damage 2 · can't damage Lead, Purple
- new **Malevolence › Attack (MalevolenceAttack_Malevolence) › Weapon › Projectile (Pulse) › Bonus damage (Ceramic)**: +1 damage vs Ceramic
- new **AncestralMight**: locs Id AncestralMight · initial Mana Cost 550 · spell Type 4 · unlocks At Level 7 · corvus Animation State 1 · spirit Animation State 14 · duration 15 · cooldown 90s · absorption Duration 0.3
- new **AncestralMight › Attack (AncestralMight_AncestralMight)**: camo ✗ · range 50 · attack Through Walls yes
- new **AncestralMight › Attack (AncestralMight_AncestralMight) › Weapon**: cooldown 1s
- new **AncestralMight › Attack (AncestralMight_AncestralMight) › Weapon › Projectile**: max pierce 1 · pierce 1
- new **AncestralMight › Attack (AncestralMight_AncestralMight) › Weapon › Projectile › On hit › Projectile (AoE)**: pierce 14
- new **AncestralMight › Attack (AncestralMight_AncestralMight) › Weapon › Projectile › On hit › Projectile (AoE) › Damage**: damage 50 · can't damage Purple
- new **AncestralMight › Attack (AncestralMight_AncestralMight) › Weapon › Projectile › On hit › Projectile (AoE) › Lifetime**: lasts 0.05s
- new **AncestralMight › Attack (AncestralMight_AncestralMight) › Weapon › Projectile › Lifetime**: lasts 0.05s
- new **LinkProjectileRadiusToTowerRange**: base Tower Range 50 · display Radius 55
- new **LinkProjectileRadiusToTowerRange › Projectile (Pulse)**: pierce 80
- new **LinkProjectileRadiusToTowerRange › Projectile (Pulse) › Lifetime**: lasts 0.05s
- new **LinkProjectileRadiusToTowerRange › Projectile (Pulse) › Damage**: damage 2 · can't damage Lead, Purple
- new **LinkProjectileRadiusToTowerRange › Projectile (Pulse) › Bonus damage (Ceramic)**: +1 damage vs Ceramic
- **Ability (Soul Harvest)**: cooldown 38.5s → cooldown 38s
- new **Attack (AncestralMight_AncestralMight)**: camo ✗ · attack Through Walls yes
- new **Attack (AncestralMight_AncestralMight) › Weapon**: cooldown 1s
- new **Attack (AncestralMight_AncestralMight) › Weapon › Projectile**: max pierce 1 · pierce 1
- new **Attack (AncestralMight_AncestralMight) › Weapon › Projectile › On hit › Projectile (AoE)**: pierce 14
- new **Attack (AncestralMight_AncestralMight) › Weapon › Projectile › On hit › Projectile (AoE) › Damage**: damage 50 · can't damage Purple
- new **Attack (AncestralMight_AncestralMight) › Weapon › Projectile › On hit › Projectile (AoE) › Lifetime**: lasts 0.05s
- new **Attack (AncestralMight_AncestralMight) › Weapon › Projectile › Lifetime**: lasts 0.05s
- new **Ability (Spirit Walk)**: cooldown 20s
- new **Ability (Spirit Walk) › Darkshift**: tower Spawn Delay 0.25
- new **Attack (MalevolenceAttack_Malevolence)**: camo ✗ · attack Through Walls yes
- new **Attack (MalevolenceAttack_Malevolence) › Weapon**: cooldown 0.3s
- new **Attack (MalevolenceAttack_Malevolence) › Weapon › Projectile (Pulse)**: pierce 80
- new **Attack (MalevolenceAttack_Malevolence) › Weapon › Projectile (Pulse) › Lifetime**: lasts 0.05s
- new **Attack (MalevolenceAttack_Malevolence) › Weapon › Projectile (Pulse) › Damage**: damage 2 · can't damage Lead, Purple
- new **Attack (MalevolenceAttack_Malevolence) › Weapon › Projectile (Pulse) › Bonus damage (Ceramic)**: +1 damage vs Ceramic

### Level 8
*Spiritual Balance means the Mana Pool fills faster when it is nearly empty. Haste gives increased speed and agility. Learns: Storm*

- **Haste**: orbit Speed Multiplier 1.5 → orbit Speed Multiplier 1.8 · turn Speed Multiplier 1.33 → turn Speed Multiplier 1.45
- new **Storm**: locs Id Storm · initial Mana Cost 120 · spell Type 3 · unlocks At Level 8 · corvus Animation State 1 · spirit Animation State 15 · ongoing Mana Cost 12 · mana Drain Interval 1
- new **Storm › Attack (StormAttack_Storm)**: camo ✗ · range 999 · attack Through Walls yes
- new **Storm › Attack (StormAttack_Storm) › Weapon**: cooldown 0.12s
- new **Storm › Attack (StormAttack_Storm) › Weapon › Emission**: spread 180° · count 2
- new **Storm › Attack (StormAttack_Storm) › Weapon › Projectile**: pierce 8
- new **Storm › Attack (StormAttack_Storm) › Weapon › Projectile › Damage**: damage 1 · max damage -1 · can't damage Lead, Purple
- new **Storm › Attack (StormAttack_Storm) › Weapon › Projectile › Travel**: speed 100 · lasts 0.6s
- new **Balance**: max Generation Mana Pool Threshold 0.1 · max Generation Rate 3 · min Generation Mana Pool Threshold 0.35 · min Generation Rate 1
- **Ability (Soul Harvest)**: cooldown 38s → cooldown 37.5s

### Level 9
*The Spirit's base damage increased and does extra damage to MOABs. Frostbound can hit MOABs. Soul Barrier can block more Bloons from leaking.*

- **SoulBarrier**: max Lives Absorbed 400 → max Lives Absorbed 800
- new **Frostbound › Projectile (Freeze) › FilterOutTag (Freeze)**: tag Bfb
- new **Frostbound › Projectile (Freeze) › FilterOutTag (Freeze) #2**: tag Zomg
- new **Frostbound › Projectile (Freeze) › FilterOutTag (Freeze) #3**: tag Ddt
- new **Frostbound › Projectile (Freeze) › FilterOutTag (Freeze) #4**: tag Bad
- new **Frostbound › Projectile (Freeze) › FilterOutTag (Freeze) #5**: tag Miniboss
- **Frostbound › Projectile (Freeze) › Freeze**: can Freeze Moabs yes
- new **Frostbound › Projectile (Freeze) › Filter › FilterOutTag (Freeze)**: tag Bfb
- new **Frostbound › Projectile (Freeze) › Filter › FilterOutTag (Freeze) #2**: tag Zomg
- new **Frostbound › Projectile (Freeze) › Filter › FilterOutTag (Freeze) #3**: tag Ddt
- new **Frostbound › Projectile (Freeze) › Filter › FilterOutTag (Freeze) #4**: tag Bad
- new **Frostbound › Projectile (Freeze) › Filter › FilterOutTag (Freeze) #5**: tag Miniboss
- new **Frostbound › Projectile (Freeze) › FreezeModifierForTags**: freeze Id Ice:Regular:Freeze · freeze Time Multiplier 0.25
- new **Frostbound › Projectile (Freeze) › CollideExtraPierceReduction**: bloon Tag Moabs · extra Amount 4
- **Ability (Soul Harvest)**: cooldown 37.5s → cooldown 37s

### Level 10
*Dark Ritual ability: Harvests a huge number of Bloons near Corvus. Trample does more damage to more Bloons. Learns: Recovery*

- **Trample › Projectile (Trample)**: pierce 150 → pierce 300
- **Trample › Projectile (Trample) › Damage**: damage 15 → damage 40
- new **Recovery**: locs Id Recovery · initial Mana Cost 140 · spell Type 5 · unlocks At Level 10 · corvus Animation State 4 · spirit Animation State 16 · duration 90 · cooldown 30s · spell Recovery Rate 2 · absorption Duration 0.3
- **Ability (Soul Harvest)**: cooldown 37s → cooldown 36.5s
- new **Ability (Dark Ritual)**: cooldown 90s
- new **Ability (Dark Ritual) › Activates attack › Attack (DarkRitualAttack)**: camo ✗ · range 50 · attack Through Walls yes
- new **Ability (Dark Ritual) › Activates attack › Attack (DarkRitualAttack) › Weapon**: cooldown 99999s
- new **Ability (Dark Ritual) › Activates attack › Attack (DarkRitualAttack) › Weapon › Projectile**: pierce 100
- new **Ability (Dark Ritual) › Activates attack › Attack (DarkRitualAttack) › Weapon › Projectile › FilterBloonIfDamageType**: if Cant Hit Bloon Properties 8
- new **Ability (Dark Ritual) › Activates attack › Attack (DarkRitualAttack) › Weapon › Projectile › Lifetime**: rounds ∞ · use Round Time yes · lasts 10s
- new **Ability (Dark Ritual) › Activates attack › Attack (DarkRitualAttack) › Weapon › Projectile › Damage**: damage 1 · can't damage Purple
- new **Ability (Dark Ritual) › Activates attack › Attack (DarkRitualAttack) › Weapon › Projectile › RefreshPierce**: every 0.2
- new **Ability (Dark Ritual) › Activates attack › Attack (DarkRitualAttack) › Weapon › Projectile › ClearHitBloons**: every 0.2
- new **Ability (Dark Ritual) › Activates attack › Attack (DarkRitualAttack) › Weapon › Projectile › Filter › FilterBloonIfDamageType**: if Cant Hit Bloon Properties 8

### Level 11
*Spiritual Attunement means the Spirit grows in power as the Mana Pool fills. Soul Harvest does more damage, and extra damage to Ceramic Bloons. Frostbound gains permafrost.*

- new **Frostbound › Projectile (Freeze) › Slow**: layers 2 · cascade Mutators yes · lasts ∞s · multiplier 0.75
- new **Attunement**: max Speed Multiplier 1.2 · max Damage Multiplier 2.5
- **Ability (Soul Harvest)**: cooldown 36.5s → cooldown 36s
- **Ability (Soul Harvest) › Activates attack › Attack (SoulHarvestAttack) › Weapon › Projectile (BaseProjectile) › Damage**: damage 20 → damage 30
- new **Ability (Soul Harvest) › Activates attack › Attack (SoulHarvestAttack) › Weapon › Projectile (BaseProjectile) › Bonus damage (Ceramic)**: +10 damage vs Ceramic

### Level 12
*Increased damage when Haunted Bloons explode. Spear does more damage. Repel can push MOABs.*

- **Spear › Attack (SpearAttack_Spear) › Weapon › Projectile**: max pierce 5 → max pierce 10 · pierce 5 → pierce 10
- **Spear › Attack (SpearAttack_Spear) › Weapon › Projectile › On pierce used up › Projectile (Lightning) › Damage**: damage 1 → damage 4
- **Repel › Projectile (Knockback) › PushBack**: multiplier MOAB 0.5
- **Ability (Soul Harvest)**: cooldown 36s → cooldown 35.5s
- **Attack (Haunt) › Weapon › Projectile › Applies to bloon › Haunt › Projectile (Explosion)**: pierce 8 → pierce 16
- **Attack (Haunt) › Weapon › Projectile › Applies to bloon › Haunt › Projectile (Explosion) › Damage**: damage 4 → damage 10
- new **Ability (Dark Ritual) › SyphonManaFromGraveyards**: percent 0.1

### Level 13
*Ancestral Might does more damage. Learns: Overload*

- **AncestralMight › Attack (AncestralMight_AncestralMight) › Weapon › Projectile › On hit › Projectile (AoE) › Damage**: damage 50 → damage 150
- new **Overload**: locs Id Overload · initial Mana Cost 620 · spell Type 9 · unlocks At Level 13 · corvus Animation State 1 · spirit Animation State 17 · duration 10 · cooldown 90s
- new **Overload › Projectile (Explosion)**: pierce 200
- new **Overload › Projectile (Explosion) › Damage**: damage 700 · override Distribute Blocker yes · can't damage Purple
- new **Overload › Projectile (Explosion) › Lifetime**: lasts 0.05s
- new **Overload › Projectile (Explosion) › CorvusSpellProjectile**: spell Type 9
- **Ability (Soul Harvest)**: cooldown 35.5s → cooldown 35s
- **Attack (AncestralMight_AncestralMight) › Weapon › Projectile › On hit › Projectile (AoE) › Damage**: damage 50 → damage 150

### Level 14
*The Spirit does more damage to Bloons. Malevolence does more damage and extra damage to Ceramic Bloons.*

- **Aggression**: rehit Cooldown Multiplier 0.7 → rehit Cooldown Multiplier 0.5
- **Malevolence › Attack (MalevolenceAttack_Malevolence) › Weapon › Projectile (Pulse) › Damage**: damage 2 → damage 5
- **Malevolence › Attack (MalevolenceAttack_Malevolence) › Weapon › Projectile (Pulse) › Bonus damage (Ceramic)**: +1 damage vs Ceramic → +5 damage vs Ceramic
- **LinkProjectileRadiusToTowerRange › Projectile (Pulse) › Damage**: damage 2 → damage 5
- **LinkProjectileRadiusToTowerRange › Projectile (Pulse) › Bonus damage (Ceramic)**: +1 damage vs Ceramic → +5 damage vs Ceramic
- **Ability (Soul Harvest)**: cooldown 35s → cooldown 34.5s
- **Attack (MalevolenceAttack_Malevolence) › Weapon › Projectile (Pulse) › Damage**: damage 2 → damage 5
- **Attack (MalevolenceAttack_Malevolence) › Weapon › Projectile (Pulse) › Bonus damage (Ceramic)**: +1 damage vs Ceramic → +5 damage vs Ceramic

### Level 15
*Ember's fire drops more often and does more damage. Nourishment gives more Cash per Mana.*

- **Nourishment**: cash Per Mana 0.5 → cash Per Mana 2
- **Ember › Attack (EmberAttack_Ember) › Weapon**: cooldown 1.5s → cooldown 1.2s
- **Ember › Attack (EmberAttack_Ember) › Weapon › Projectile › Damage**: damage 1 → damage 2
- **Ability (Soul Harvest)**: cooldown 34.5s → cooldown 34s

### Level 16
*Corvus has increased range. The Spirit does more damage to Bloons.*

- **Tower**: range 50 → range 58
- **Malevolence › Attack (MalevolenceAttack_Malevolence)**: range 50 → range 58
- **AncestralMight › Attack (AncestralMight_AncestralMight)**: range 50 → range 58
- **LinkProjectileRadiusToTowerRange**: base Tower Range 50 → base Tower Range 58
- **Ability (Soul Harvest)**: cooldown 34s → cooldown 33.5s
- **Ability (Soul Harvest) › Activates attack › Attack (SoulHarvestAttack)**: range 50 → range 58
- **Attack (Haunt) › Weapon › Projectile › Applies to bloon › Haunt › Projectile (Explosion) › Damage**: damage 10 → damage 30
- **Ability (Dark Ritual) › Activates attack › Attack (DarkRitualAttack)**: range 50 → range 58

### Level 17
*Haunted Bloons are weaker, and explosions do more damage. Soul Barrier can block more Bloons from leaking.*

- **SoulBarrier**: max Lives Absorbed 800 → max Lives Absorbed 2000
- **Ability (Soul Harvest)**: cooldown 33.5s → cooldown 33s
- **Attack (Haunt) › Weapon › Projectile › Applies to bloon › Haunt**: bonus Energy Damage 1 → bonus Energy Damage 2

### Level 18
*Storm's energy blades hit more Bloons and do more damage. Spear does more damage.*

- **Spear › Attack (SpearAttack_Spear) › Weapon › Projectile › On pierce used up › Projectile (Lightning) › Damage**: damage 4 → damage 10
- **Storm › Attack (StormAttack_Storm) › Weapon › Projectile**: pierce 8 → pierce 16
- **Storm › Attack (StormAttack_Storm) › Weapon › Projectile › Damage**: damage 1 → damage 2
- **Ability (Soul Harvest)**: cooldown 33s → cooldown 32.5s

### Level 19
*Corvus can Haunt MOAB-Class Bloons. Trample does more damage to Bloons.*

- **Trample › Projectile (Trample)**: pierce 300 → pierce 800
- **Trample › Projectile (Trample) › Damage**: damage 40 → damage 130
- **Ability (Soul Harvest)**: cooldown 32.5s → cooldown 32s
- **Attack (Haunt) › Filter › FilterOutTag (Haunt)**: tag Boss

### Level 20
*The Spirit base damage increases and does extra damage to MOABs. Ancestral Might does more damage. Overload does more damage. Nourishment gives more Cash.*

- **Nourishment**: cash Per Mana 2 → cash Per Mana 8
- **AncestralMight › Attack (AncestralMight_AncestralMight) › Weapon › Projectile › On hit › Projectile (AoE) › Damage**: damage 150 → damage 270
- **Overload › Projectile (Explosion)**: pierce 200 → pierce 500
- **Overload › Projectile (Explosion) › Damage**: damage 700 → damage 1400
- **Ability (Soul Harvest)**: cooldown 32s → cooldown 31.5s
- **Attack (AncestralMight_AncestralMight) › Weapon › Projectile › On hit › Projectile (AoE) › Damage**: damage 150 → damage 270

> [!abstract]- Full stats at level 20
> - **Tower** range 58
> - **Spear** locs Id Spear · initial Mana Cost 100 · spell Type 2 · unlocks At Level 1 · corvus Animation State 1 · spirit Animation State 4 · ongoing Mana Cost 10 · mana Drain Interval 1
>   - **Attack (SpearAttack_Spear)** camo ✗ · range 60 · attack Through Walls yes
>     - **Weapon** cooldown 2.5s
>       - **Projectile** max pierce 10 · pierce 10
>         - **Travel** speed 250 · lasts 1.6s
>         - **On pierce used up** pierce Interval 1 · count ∞ · minimum Time Difference In Frames 18 · destroy Projectile yes
>           - **Projectile (Lightning)** max pierce 4 · pierce 4
>             - **Damage** damage 10 · can't damage Purple
>             - **Lightning** splits 2 · split Range 86 · delay 0.05
>         - **Seeking** distance ∞ · track New Targets yes · max Seek Angle 360 · ignore Seek Angle yes · turn Rate 720
> - **Nourishment** locs Id Nourishment · spell Type 14 · unlocks At Level 1 · corvus Animation State 1 · spirit Animation State 22 · cooldown 60s · cash Per Mana 8
> - **Repel** locs Id Repel · initial Mana Cost 150 · spell Type 10 · unlocks At Level 1 · corvus Animation State 1 · spirit Animation State 5 · duration 15 · cooldown 45s
>   - **Projectile (Knockback)** pierce 10
>     - **CorvusSpellProjectile** spell Type 10
>     - **PushBack** push Amount 8 · multiplier MOAB 0.5
>     - **ClearHitBloons** every 0.1
>     - **Lifetime** rounds ∞ · lasts ∞s
>     - **RefreshPierce** every 0.1
> - **Echo** locs Id Echo · initial Mana Cost 300 · spell Type 12 · unlocks At Level 3 · corvus Animation State 1 · spirit Animation State 6 · duration 25 · cooldown 55s
>   - **Tower (SpiritTower)** tower SpiritTower
> - **Haste** locs Id Haste · initial Mana Cost 50 · spell Type 11 · unlocks At Level 3 · corvus Animation State 1 · spirit Animation State 7 · duration 20 · cooldown 5s · orbit Speed Multiplier 1.8 · turn Speed Multiplier 1.45
> - **SoulBarrier** locs Id SoulBarrier · initial Mana Cost 40 · spell Type 6 · unlocks At Level 4 · corvus Animation State 1 · spirit Animation State 23 · duration 10 · cooldown 60s · mana Per Life Absorbed 1 · max Lives Absorbed 2000
> - **Trample** locs Id Trample · initial Mana Cost 180 · spell Type 13 · unlocks At Level 4 · corvus Animation State 1 · spirit Animation State 8 · cooldown 45s · speed Bonus -25 · speed Bonus Frames -0.4167
>   - **Projectile (Trample)** pierce 800
>     - **CorvusSpellProjectile** spell Type 13
>     - **Damage** damage 130 · ignore Immunity Destroy yes
>     - **Lifetime** rounds ∞ · lasts ∞s
> - **Frostbound** locs Id Frostbound · initial Mana Cost 220 · spell Type 7 · unlocks At Level 5 · corvus Animation State 1 · spirit Animation State 9 · duration 10 · cooldown 60s
>   - **Projectile (Freeze)** pierce 10
>     - **FilterOutTag (Freeze)** tag Bfb
>     - **FilterOutTag (Freeze) #2** tag Zomg
>     - **FilterOutTag (Freeze) #3** tag Ddt
>     - **FilterOutTag (Freeze) #4** tag Bad
>     - **FilterOutTag (Freeze) #5** tag Miniboss
>     - **Freeze** layers 2 · can Freeze Moabs yes · cascade Mutators yes · lasts 0.5s
>     - **CorvusSpellProjectile** spell Type 7
>     - **ClearHitBloons** every 0.1
>       - **FilterOutTag (Freeze)** tag Bfb
>       - **FilterOutTag (Freeze) #2** tag Zomg
>       - **FilterOutTag (Freeze) #3** tag Ddt
>       - **FilterOutTag (Freeze) #4** tag Bad
>       - **FilterOutTag (Freeze) #5** tag Miniboss
>     - **Slow** layers 2 · cascade Mutators yes · lasts ∞s · multiplier 0.75
>     - **Lifetime** rounds ∞ · lasts ∞s
>     - **RefreshPierce** every 0.1
>     - **FreezeModifierForTags** freeze Id Ice:Regular:Freeze · freeze Time Multiplier 0.25
>     - **CollideExtraPierceReduction** bloon Tag Moabs · extra Amount 4
> - **Aggression** locs Id Aggression · initial Mana Cost 50 · unlocks At Level 5 · corvus Animation State 1 · spirit Animation State 10 · ongoing Mana Cost 5 · mana Drain Interval 1 · reapply On Upgrade yes · size Multiplier 1.4 · rehit Cooldown Multiplier 0.5
> - **Vision** locs Id Vision · initial Mana Cost 170 · spell Type 15 · unlocks At Level 5 · corvus Animation State 1 · spirit Animation State 11 · duration 15 · cooldown 30s
> - **Ember** locs Id Ember · initial Mana Cost 150 · spell Type 8 · unlocks At Level 6 · corvus Animation State 1 · spirit Animation State 12 · duration 15 · cooldown 45s
>   - **Attack (EmberAttack_Ember)** camo ✓ · attack Through Walls yes
>     - **Weapon** cooldown 1.2s
>       - **Projectile** pierce 10
>         - **Damage** damage 2 · can't damage Purple
>         - **Lifetime** use Round Time yes · lasts 4.5s
>         - **ClearHitBloons** every 0.2
>         - **RefreshPierce** every 0.2
> - **Malevolence** locs Id Malevolence · initial Mana Cost 60 · spell Type 1 · unlocks At Level 7 · corvus Animation State 3 · spirit Animation State 13 · ongoing Mana Cost 6 · mana Drain Interval 1 · absorption Duration 0.3
>   - **Attack (MalevolenceAttack_Malevolence)** camo ✗ · range 58 · attack Through Walls yes
>     - **Weapon** cooldown 0.3s
>       - **Projectile (Pulse)** pierce 80
>         - **Lifetime** lasts 0.05s
>         - **Damage** damage 5 · can't damage Lead, Purple
>         - **Bonus damage (Ceramic)** +5 damage vs Ceramic
> - **AncestralMight** locs Id AncestralMight · initial Mana Cost 550 · spell Type 4 · unlocks At Level 7 · corvus Animation State 1 · spirit Animation State 14 · duration 15 · cooldown 90s · absorption Duration 0.3
>   - **Attack (AncestralMight_AncestralMight)** camo ✗ · range 58 · attack Through Walls yes
>     - **Weapon** cooldown 1s
>       - **Projectile** max pierce 1 · pierce 1
>           - **Projectile (AoE)** pierce 14
>             - **Damage** damage 270 · can't damage Purple
>             - **Lifetime** lasts 0.05s
>         - **Lifetime** lasts 0.05s
> - **Storm** locs Id Storm · initial Mana Cost 120 · spell Type 3 · unlocks At Level 8 · corvus Animation State 1 · spirit Animation State 15 · ongoing Mana Cost 12 · mana Drain Interval 1
>   - **Attack (StormAttack_Storm)** camo ✗ · range 999 · attack Through Walls yes
>     - **Weapon** cooldown 0.12s
>       - **Emission** spread 180° · count 2
>       - **Projectile** pierce 16
>         - **Damage** damage 2 · max damage -1 · can't damage Lead, Purple
>         - **Travel** speed 100 · lasts 0.6s
> - **Recovery** locs Id Recovery · initial Mana Cost 140 · spell Type 5 · unlocks At Level 10 · corvus Animation State 4 · spirit Animation State 16 · duration 90 · cooldown 30s · spell Recovery Rate 2 · absorption Duration 0.3
> - **Overload** locs Id Overload · initial Mana Cost 620 · spell Type 9 · unlocks At Level 13 · corvus Animation State 1 · spirit Animation State 17 · duration 10 · cooldown 90s
>   - **Projectile (Explosion)** pierce 500
>     - **Damage** damage 1400 · override Distribute Blocker yes · can't damage Purple
>     - **Lifetime** lasts 0.05s
>     - **CorvusSpellProjectile** spell Type 9
> - **Attunement** max Speed Multiplier 1.2 · max Damage Multiplier 2.5
> - **TowerCreateTower** is Air Based Tower yes
>   - **Tower (SpiritTower)** tower SpiritTower
> - **Balance** max Generation Mana Pool Threshold 0.1 · max Generation Rate 3 · min Generation Mana Pool Threshold 0.35 · min Generation Rate 1
> - **LinkProjectileRadiusToTowerRange** base Tower Range 58 · display Radius 55
>   - **Projectile (Pulse)** pierce 80
>     - **Lifetime** lasts 0.05s
>     - **Damage** damage 5 · can't damage Lead, Purple
>     - **Bonus damage (Ceramic)** +5 damage vs Ceramic
> - **SpiritualWill** mana Per Second 2
> - **Attack** camo ✗ · attack Through Walls yes
> - **Ability (Soul Harvest)** cooldown 31.5s
>     - **Attack (SoulHarvestAttack)** camo ✗ · range 58 · attack Through Walls yes
>       - **Weapon** cooldown 99999s
>         - **Projectile (BaseProjectile)** pierce 20
>           - **Damage** damage 30
>           - **Lifetime** lasts 0.05s
>           - **AddCorvusMana** amount On Emit 100
>           - **Bonus damage (Ceramic)** +10 damage vs Ceramic
> - **Attack (Haunt)** camo ✗ · attack Through Walls yes
>   - **Weapon** cooldown 3s
>     - **Projectile** max pierce 1 · pierce 1
>       - **Applies to bloon** layers ∞ · lasts ∞s
>         - **Haunt** bonus Energy Damage 2 · mana Per Rbe 2
>           - **Projectile (Explosion)** pierce 16 · can Collision Be Blocked By Map Los yes
>             - **Damage** damage 30 · can't damage Lead, Purple
>             - **Lifetime** rounds 1 · lasts 0.1s
>       - **Lifetime** lasts 0.05s
>       - **RemoveBloonModifiers** cleanse Regen yes
>     - **FilterOutTag (Haunt)** tag Boss
>     - **FilterOutTag (Haunt) #2** tag Golden
> - **Attack (AncestralMight_AncestralMight)** camo ✗ · attack Through Walls yes
>   - **Weapon** cooldown 1s
>     - **Projectile** max pierce 1 · pierce 1
>         - **Projectile (AoE)** pierce 14
>           - **Damage** damage 270 · can't damage Purple
>           - **Lifetime** lasts 0.05s
>       - **Lifetime** lasts 0.05s
> - **Ability (Spirit Walk)** cooldown 20s
>   - **Darkshift** tower Spawn Delay 0.25
> - **Ability (Dark Ritual)** cooldown 90s
>     - **Attack (DarkRitualAttack)** camo ✗ · range 58 · attack Through Walls yes
>       - **Weapon** cooldown 99999s
>         - **Projectile** pierce 100
>           - **FilterBloonIfDamageType** if Cant Hit Bloon Properties 8
>           - **Lifetime** rounds ∞ · use Round Time yes · lasts 10s
>           - **Damage** damage 1 · can't damage Purple
>           - **RefreshPierce** every 0.2
>           - **ClearHitBloons** every 0.2
>             - **FilterBloonIfDamageType** if Cant Hit Bloon Properties 8
>   - **SyphonManaFromGraveyards** percent 0.1
> - **Attack (MalevolenceAttack_Malevolence)** camo ✗ · attack Through Walls yes
>   - **Weapon** cooldown 0.3s
>     - **Projectile (Pulse)** pierce 80
>       - **Lifetime** lasts 0.05s
>       - **Damage** damage 5 · can't damage Lead, Purple
>       - **Bonus damage (Ceramic)** +5 damage vs Ceramic
