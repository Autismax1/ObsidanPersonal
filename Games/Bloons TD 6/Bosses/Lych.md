---
tags:
  - btd6/bloon
  - btd6/boss
health_t1: 14000
health_t5: 2100000
elite_health_t1: 30000
elite_health_t5: 24000000
speed: 2
---

# Lych

[[Bloons TD 6]] › [[Bloons#Bosses|Bosses]] · game data v57.4

%% col-start %%
%% col-break:78 %%
> [!summary] At a glance
> Gravelord Lych drains buffs from your Monkeys and has regenerative properties.
> Lych regularly summons Bloon Tombs which summon MOAB-class Bloons. Destroy them asap!
> When each skull on its health bar is reached, Lych goes ethereal and Lych souls are summoned.
> When ethereal, Lych cannot be damaged until all Lych souls have been popped.
> Zombie MOAB-class Bloons do not spawn children.
> While Lych is on the map, sellback value of all Monkeys is reduced significantly.
> **Tier 1** 14,000 HP · **Tier 5** 2,100,000 HP · **Speed** 2 (0.08× red)
%% col-break:22 %%
![[BTD6 Lych.png|180]]
%% col-end %%

## Stats by tier

| Tier | Health | Speed | Elite health | Elite speed |
|---|---|---|---|---|
| **1** | 14,000 | 2 | 30,000 | 2.4 |
| **2** | 52,500 | 2.05 | 180,000 | 2.5 |
| **3** | 220,000 | 2.1 | 1,100,000 | 2.7 |
| **4** | 525,000 | 2.15 | 4,800,000 | 2.8 |
| **5** | 2,100,000 | 2.2 | 24,000,000 | 2.9 |

## Tiers

Each card compares with the tier before; Elite 1 compares with normal tier 1.

%% col-start %%
%% col-break:50,b:red-soft,sb:1,bc:red %%
**Normal**

![[BTD6 Lych.png|100]]

> [!info]- Tier 1 · 14,000 HP
> > [!abstract]- Full behaviour tier 1
> > - **Boss** max Health 14,000 · layer Number 1 · speed 2
> > - **LychBossSuperScript** prevent Fallthrough yes · drain Interval 12 · drain Initial Interval 2 · drain Ethereal Exit Interval 0.5 · drain Action Ids AbsorbBuffs, AbsorbBuffsAnimTrigger · regrow Interval 9 · regrow Initial Interval 2 · regrow Drain Interval 3 · regrow Ethereal Exit Interval 3 · regrow Action Ids RegrowHeal, RegrowHealAnim · tombstone Interval 18 · tombstone Initial Interval 10 · tombstone Ethereal Exit Interval 2 · tombstone Action Ids SpawnTombstone · tombstone Health Override 1120 · tombstone Moab Health Override 100 · tombstone Bfb Health Override 350 · tombstone Zomg Health Override 2000 · tombstone Spawn Speed Modifier 1 · ethereal Health Percentage Values 0.8333, 0.6666, 0.5, 0.3333, 0.1666 · ethereal Enter Action Ids EtherealAnim, SpeedDown, RemoveMutators, SpawnLychSoul1, SpawnLychSoul2, SpawnLychSoul3 · ethereal Exit Action Ids NonEtherealAnim, SpeedUp
> > - **AbsorbTowerBuffsAction** tower Freeze Duration 5 · ignored Buffs SwitchDisplay, LychFreeze, TurboHero, HeatItUp:Pierce, HeatItUp:Pierce PierceUp, HeatItUp:Damage, HeatItUp:DamageLead, HeatItUp:Damage DamageUp, NavalTacticsRate, NavalTacticsPierce, NavalTacticsDamage, NavalTacticsVisibility, PatFusty:RallyingRoar, Biohack-Delay-Shutdown, Biohack-Delay, Biohack-Damage, Shutoff, ChangeDamageTypeHero, ArmorPiercingShellsMoab, ArmorPiercingShellsCeramic, ArmorPiercingShellsDamage, BuffIconStrikerjones-ArtilleryCommandDamage, BloodSacrificeBuff, LongArmOfLight, DamageMutatorZZZ, CPOEPMutatorZZZ, ChurchillArmorPiercingShellDisplay, MonkeyBoost, Thrive, TimeStopTowers, JarOfPickles, JarOfPicklesV2, JarOfPicklesV3, SeeInvisibilityPotion, SeeInvisibilityPotionV2, SeeInvisibilityPotionV3, SeeInvisibilityEffect, SharpeningStone, SharpeningStoneGreater, GeraldoUpgradeBlocker, BottleHotSauce, Fertilizer, BrickellFreezeOtherMinesMutator, TowerFreeze, FlightBoost · buffs Always Removed AcidicMixtureBuff, AcidicMixturePermaBuff, BerserkerBrew, BerserkerBrewBetter, BerserkerBrewPerma, BerserkerBrewBlockerMutation, Ultraboost, AbsoluteZeroRateBuff · buffs That Dont Heal BerserkerBrewBlockerMutation, BionicAugmentation, SeeInvisibilityPotionEffect · trigger Name AbsorbBuffs
> > - **SetSpeedPercentAction** percent 0.5
> > - **RemoveAllMutatorsAction** mutators To Ignore List PauseMovement, SetSpeedPercent, Invulnerable, CarpetSpikes, SpiritOfTheForestClose, SpiritOfTheForestMedium, SpiritOfTheForestFar, GrowBlock, Heartstopper, RushBehaviorMutator
> > - **SpawnBloonsAction** bloon Type MiniLych1 · spawn Count 1 · spawn Track Min 0.1 · spawn Track Max 0.15
> > - **SpawnBloonsAction #2** bloon Type MiniLych1 · spawn Count 1 · spawn Track Min 0.45 · spawn Track Max 0.5
> > - **SetSpeedPercentAction #2** percent 1 · revert yes
> > - **HealSelfAction** heal Percent 0.015 · boss Skull Increase Percent 0.2
> > - **LychTombstoneSpawnAction** bloon Type Tombstone1 · spawn Count 1 · spawn Dist Ahead -50
> > - **WorthReduction** worth Multiplier 0.35

> [!info]- Tier 2 · 52,500 HP
> **Changes**
> - Boss: max Health +38,500 (14,000→52,500)
> - Boss: speed +0.05 (2→2.05)
> - LychBossSuperScript: regrow Action Ids RegrowHeal
> - LychBossSuperScript: tombstone Health Override +3080 (1120→4200)
> - LychBossSuperScript: tombstone Moab Health Override +100 (100→200)
> - LychBossSuperScript: tombstone Bfb Health Override +350 (350→700)
> - LychBossSuperScript: tombstone Zomg Health Override +2000 (2000→4000)
> - SpawnBloonsAction: bloon Type MiniLych1 → MiniLych2
> - SpawnBloonsAction #2: bloon Type MiniLych1 → MiniLych2
> - new SpawnBloonsAction #3: bloon Type MiniLych2 · spawn Count 1 · spawn Track Min 0.7 · spawn Track Max 0.75
> - LychTombstoneSpawnAction: bloon Type Tombstone1 → Tombstone2
>
> > [!abstract]- Full behaviour tier 2
> > - **Boss** max Health 52,500 · layer Number 1 · speed 2.05
> > - **LychBossSuperScript** prevent Fallthrough yes · drain Interval 12 · drain Initial Interval 2 · drain Ethereal Exit Interval 0.5 · drain Action Ids AbsorbBuffs, AbsorbBuffsAnimTrigger · regrow Interval 9 · regrow Initial Interval 2 · regrow Drain Interval 3 · regrow Ethereal Exit Interval 3 · regrow Action Ids RegrowHeal · tombstone Interval 18 · tombstone Initial Interval 10 · tombstone Ethereal Exit Interval 2 · tombstone Action Ids SpawnTombstone · tombstone Health Override 4200 · tombstone Moab Health Override 200 · tombstone Bfb Health Override 700 · tombstone Zomg Health Override 4000 · tombstone Spawn Speed Modifier 1 · ethereal Health Percentage Values 0.8333, 0.6666, 0.5, 0.3333, 0.1666 · ethereal Enter Action Ids EtherealAnim, SpeedDown, RemoveMutators, SpawnLychSoul1, SpawnLychSoul2, SpawnLychSoul3 · ethereal Exit Action Ids NonEtherealAnim, SpeedUp
> > - **AbsorbTowerBuffsAction** tower Freeze Duration 5 · ignored Buffs SwitchDisplay, LychFreeze, TurboHero, HeatItUp:Pierce, HeatItUp:Pierce PierceUp, HeatItUp:Damage, HeatItUp:DamageLead, HeatItUp:Damage DamageUp, NavalTacticsRate, NavalTacticsPierce, NavalTacticsDamage, NavalTacticsVisibility, PatFusty:RallyingRoar, Biohack-Delay-Shutdown, Biohack-Delay, Biohack-Damage, Shutoff, ChangeDamageTypeHero, ArmorPiercingShellsMoab, ArmorPiercingShellsCeramic, ArmorPiercingShellsDamage, BuffIconStrikerjones-ArtilleryCommandDamage, BloodSacrificeBuff, LongArmOfLight, DamageMutatorZZZ, CPOEPMutatorZZZ, ChurchillArmorPiercingShellDisplay, MonkeyBoost, Thrive, TimeStopTowers, JarOfPickles, JarOfPicklesV2, JarOfPicklesV3, SeeInvisibilityPotion, SeeInvisibilityPotionV2, SeeInvisibilityPotionV3, SeeInvisibilityEffect, SharpeningStone, SharpeningStoneGreater, GeraldoUpgradeBlocker, BottleHotSauce, Fertilizer, BrickellFreezeOtherMinesMutator, TowerFreeze, FlightBoost · buffs Always Removed AcidicMixtureBuff, AcidicMixturePermaBuff, BerserkerBrew, BerserkerBrewBetter, BerserkerBrewPerma, BerserkerBrewBlockerMutation, Ultraboost, AbsoluteZeroRateBuff · buffs That Dont Heal BerserkerBrewBlockerMutation, BionicAugmentation, SeeInvisibilityPotionEffect · trigger Name AbsorbBuffs
> > - **SetSpeedPercentAction** percent 0.5
> > - **RemoveAllMutatorsAction** mutators To Ignore List PauseMovement, SetSpeedPercent, Invulnerable, CarpetSpikes, SpiritOfTheForestClose, SpiritOfTheForestMedium, SpiritOfTheForestFar, GrowBlock, Heartstopper, RushBehaviorMutator
> > - **SpawnBloonsAction** bloon Type MiniLych2 · spawn Count 1 · spawn Track Min 0.1 · spawn Track Max 0.15
> > - **SpawnBloonsAction #2** bloon Type MiniLych2 · spawn Count 1 · spawn Track Min 0.45 · spawn Track Max 0.5
> > - **SpawnBloonsAction #3** bloon Type MiniLych2 · spawn Count 1 · spawn Track Min 0.7 · spawn Track Max 0.75
> > - **SetSpeedPercentAction #2** percent 1 · revert yes
> > - **HealSelfAction** heal Percent 0.015 · boss Skull Increase Percent 0.2
> > - **LychTombstoneSpawnAction** bloon Type Tombstone2 · spawn Count 1 · spawn Dist Ahead -50
> > - **WorthReduction** worth Multiplier 0.35

> [!info]- Tier 3 · 220,000 HP
> **Changes**
> - Boss: max Health +167,500 (52,500→220,000)
> - Boss: speed +0.05 (2.05→2.1)
> - LychBossSuperScript: tombstone Health Override +13,400 (4200→17,600)
> - LychBossSuperScript: tombstone Moab Health Override +200 (200→400)
> - LychBossSuperScript: tombstone Bfb Health Override +700 (700→1400)
> - LychBossSuperScript: tombstone Zomg Health Override +4000 (4000→8000)
> - SpawnBloonsAction: bloon Type MiniLych2 → MiniLych3
> - SpawnBloonsAction #2: bloon Type MiniLych2 → MiniLych3
> - SpawnBloonsAction #3: bloon Type MiniLych2 → MiniLych3
> - LychTombstoneSpawnAction: bloon Type Tombstone2 → Tombstone3
>
> > [!abstract]- Full behaviour tier 3
> > - **Boss** max Health 220,000 · layer Number 1 · speed 2.1
> > - **LychBossSuperScript** prevent Fallthrough yes · drain Interval 12 · drain Initial Interval 2 · drain Ethereal Exit Interval 0.5 · drain Action Ids AbsorbBuffs, AbsorbBuffsAnimTrigger · regrow Interval 9 · regrow Initial Interval 2 · regrow Drain Interval 3 · regrow Ethereal Exit Interval 3 · regrow Action Ids RegrowHeal · tombstone Interval 18 · tombstone Initial Interval 10 · tombstone Ethereal Exit Interval 2 · tombstone Action Ids SpawnTombstone · tombstone Health Override 17,600 · tombstone Moab Health Override 400 · tombstone Bfb Health Override 1400 · tombstone Zomg Health Override 8000 · tombstone Spawn Speed Modifier 1 · ethereal Health Percentage Values 0.8333, 0.6666, 0.5, 0.3333, 0.1666 · ethereal Enter Action Ids EtherealAnim, SpeedDown, RemoveMutators, SpawnLychSoul1, SpawnLychSoul2, SpawnLychSoul3 · ethereal Exit Action Ids NonEtherealAnim, SpeedUp
> > - **AbsorbTowerBuffsAction** tower Freeze Duration 5 · ignored Buffs SwitchDisplay, LychFreeze, TurboHero, HeatItUp:Pierce, HeatItUp:Pierce PierceUp, HeatItUp:Damage, HeatItUp:DamageLead, HeatItUp:Damage DamageUp, NavalTacticsRate, NavalTacticsPierce, NavalTacticsDamage, NavalTacticsVisibility, PatFusty:RallyingRoar, Biohack-Delay-Shutdown, Biohack-Delay, Biohack-Damage, Shutoff, ChangeDamageTypeHero, ArmorPiercingShellsMoab, ArmorPiercingShellsCeramic, ArmorPiercingShellsDamage, BuffIconStrikerjones-ArtilleryCommandDamage, BloodSacrificeBuff, LongArmOfLight, DamageMutatorZZZ, CPOEPMutatorZZZ, ChurchillArmorPiercingShellDisplay, MonkeyBoost, Thrive, TimeStopTowers, JarOfPickles, JarOfPicklesV2, JarOfPicklesV3, SeeInvisibilityPotion, SeeInvisibilityPotionV2, SeeInvisibilityPotionV3, SeeInvisibilityEffect, SharpeningStone, SharpeningStoneGreater, GeraldoUpgradeBlocker, BottleHotSauce, Fertilizer, BrickellFreezeOtherMinesMutator, TowerFreeze, FlightBoost · buffs Always Removed AcidicMixtureBuff, AcidicMixturePermaBuff, BerserkerBrew, BerserkerBrewBetter, BerserkerBrewPerma, BerserkerBrewBlockerMutation, Ultraboost, AbsoluteZeroRateBuff · buffs That Dont Heal BerserkerBrewBlockerMutation, BionicAugmentation, SeeInvisibilityPotionEffect · trigger Name AbsorbBuffs
> > - **SetSpeedPercentAction** percent 0.5
> > - **RemoveAllMutatorsAction** mutators To Ignore List PauseMovement, SetSpeedPercent, Invulnerable, CarpetSpikes, SpiritOfTheForestClose, SpiritOfTheForestMedium, SpiritOfTheForestFar, GrowBlock, Heartstopper, RushBehaviorMutator
> > - **SpawnBloonsAction** bloon Type MiniLych3 · spawn Count 1 · spawn Track Min 0.1 · spawn Track Max 0.15
> > - **SpawnBloonsAction #2** bloon Type MiniLych3 · spawn Count 1 · spawn Track Min 0.45 · spawn Track Max 0.5
> > - **SpawnBloonsAction #3** bloon Type MiniLych3 · spawn Count 1 · spawn Track Min 0.7 · spawn Track Max 0.75
> > - **SetSpeedPercentAction #2** percent 1 · revert yes
> > - **HealSelfAction** heal Percent 0.015 · boss Skull Increase Percent 0.2
> > - **LychTombstoneSpawnAction** bloon Type Tombstone3 · spawn Count 1 · spawn Dist Ahead -50
> > - **WorthReduction** worth Multiplier 0.35

> [!info]- Tier 4 · 525,000 HP
> **Changes**
> - Boss: max Health +305,000 (220,000→525,000)
> - Boss: speed +0.05 (2.1→2.15)
> - LychBossSuperScript: tombstone Health Override +24,400 (17,600→42,000)
> - LychBossSuperScript: tombstone Moab Health Override +200 (400→600)
> - LychBossSuperScript: tombstone Bfb Health Override +700 (1400→2100)
> - LychBossSuperScript: tombstone Zomg Health Override +4000 (8000→12,000)
> - SpawnBloonsAction: bloon Type MiniLych3 → MiniLych4
> - SpawnBloonsAction #2: bloon Type MiniLych3 → MiniLych4
> - SpawnBloonsAction #3: bloon Type MiniLych3 → MiniLych4
> - LychTombstoneSpawnAction: bloon Type Tombstone3 → Tombstone4
>
> > [!abstract]- Full behaviour tier 4
> > - **Boss** max Health 525,000 · layer Number 1 · speed 2.15
> > - **LychBossSuperScript** prevent Fallthrough yes · drain Interval 12 · drain Initial Interval 2 · drain Ethereal Exit Interval 0.5 · drain Action Ids AbsorbBuffs, AbsorbBuffsAnimTrigger · regrow Interval 9 · regrow Initial Interval 2 · regrow Drain Interval 3 · regrow Ethereal Exit Interval 3 · regrow Action Ids RegrowHeal · tombstone Interval 18 · tombstone Initial Interval 10 · tombstone Ethereal Exit Interval 2 · tombstone Action Ids SpawnTombstone · tombstone Health Override 42,000 · tombstone Moab Health Override 600 · tombstone Bfb Health Override 2100 · tombstone Zomg Health Override 12,000 · tombstone Spawn Speed Modifier 1 · ethereal Health Percentage Values 0.8333, 0.6666, 0.5, 0.3333, 0.1666 · ethereal Enter Action Ids EtherealAnim, SpeedDown, RemoveMutators, SpawnLychSoul1, SpawnLychSoul2, SpawnLychSoul3 · ethereal Exit Action Ids NonEtherealAnim, SpeedUp
> > - **AbsorbTowerBuffsAction** tower Freeze Duration 5 · ignored Buffs SwitchDisplay, LychFreeze, TurboHero, HeatItUp:Pierce, HeatItUp:Pierce PierceUp, HeatItUp:Damage, HeatItUp:DamageLead, HeatItUp:Damage DamageUp, NavalTacticsRate, NavalTacticsPierce, NavalTacticsDamage, NavalTacticsVisibility, PatFusty:RallyingRoar, Biohack-Delay-Shutdown, Biohack-Delay, Biohack-Damage, Shutoff, ChangeDamageTypeHero, ArmorPiercingShellsMoab, ArmorPiercingShellsCeramic, ArmorPiercingShellsDamage, BuffIconStrikerjones-ArtilleryCommandDamage, BloodSacrificeBuff, LongArmOfLight, DamageMutatorZZZ, CPOEPMutatorZZZ, ChurchillArmorPiercingShellDisplay, MonkeyBoost, Thrive, TimeStopTowers, JarOfPickles, JarOfPicklesV2, JarOfPicklesV3, SeeInvisibilityPotion, SeeInvisibilityPotionV2, SeeInvisibilityPotionV3, SeeInvisibilityEffect, SharpeningStone, SharpeningStoneGreater, GeraldoUpgradeBlocker, BottleHotSauce, Fertilizer, BrickellFreezeOtherMinesMutator, TowerFreeze, FlightBoost · buffs Always Removed AcidicMixtureBuff, AcidicMixturePermaBuff, BerserkerBrew, BerserkerBrewBetter, BerserkerBrewPerma, BerserkerBrewBlockerMutation, Ultraboost, AbsoluteZeroRateBuff · buffs That Dont Heal BerserkerBrewBlockerMutation, BionicAugmentation, SeeInvisibilityPotionEffect · trigger Name AbsorbBuffs
> > - **SetSpeedPercentAction** percent 0.5
> > - **RemoveAllMutatorsAction** mutators To Ignore List PauseMovement, SetSpeedPercent, Invulnerable, CarpetSpikes, SpiritOfTheForestClose, SpiritOfTheForestMedium, SpiritOfTheForestFar, GrowBlock, Heartstopper, RushBehaviorMutator
> > - **SpawnBloonsAction** bloon Type MiniLych4 · spawn Count 1 · spawn Track Min 0.1 · spawn Track Max 0.15
> > - **SpawnBloonsAction #2** bloon Type MiniLych4 · spawn Count 1 · spawn Track Min 0.45 · spawn Track Max 0.5
> > - **SpawnBloonsAction #3** bloon Type MiniLych4 · spawn Count 1 · spawn Track Min 0.7 · spawn Track Max 0.75
> > - **SetSpeedPercentAction #2** percent 1 · revert yes
> > - **HealSelfAction** heal Percent 0.015 · boss Skull Increase Percent 0.2
> > - **LychTombstoneSpawnAction** bloon Type Tombstone4 · spawn Count 1 · spawn Dist Ahead -50
> > - **WorthReduction** worth Multiplier 0.35

> [!info]- Tier 5 · 2,100,000 HP
> **Changes**
> - Boss: max Health +1,575,000 (525,000→2,100,000)
> - Boss: speed +0.05 (2.15→2.2)
> - LychBossSuperScript: tombstone Health Override +126,000 (42,000→168,000)
> - LychBossSuperScript: tombstone Moab Health Override +300 (600→900)
> - LychBossSuperScript: tombstone Bfb Health Override +1050 (2100→3150)
> - LychBossSuperScript: tombstone Zomg Health Override +6000 (12,000→18,000)
> - SpawnBloonsAction: bloon Type MiniLych4 → MiniLych5
> - SpawnBloonsAction #2: bloon Type MiniLych4 → MiniLych5
> - SpawnBloonsAction #3: bloon Type MiniLych4 → MiniLych5
> - LychTombstoneSpawnAction: bloon Type Tombstone4 → Tombstone5
>
> > [!abstract]- Full behaviour tier 5
> > - **Boss** max Health 2,100,000 · layer Number 1 · speed 2.2
> > - **LychBossSuperScript** prevent Fallthrough yes · drain Interval 12 · drain Initial Interval 2 · drain Ethereal Exit Interval 0.5 · drain Action Ids AbsorbBuffs, AbsorbBuffsAnimTrigger · regrow Interval 9 · regrow Initial Interval 2 · regrow Drain Interval 3 · regrow Ethereal Exit Interval 3 · regrow Action Ids RegrowHeal · tombstone Interval 18 · tombstone Initial Interval 10 · tombstone Ethereal Exit Interval 2 · tombstone Action Ids SpawnTombstone · tombstone Health Override 168,000 · tombstone Moab Health Override 900 · tombstone Bfb Health Override 3150 · tombstone Zomg Health Override 18,000 · tombstone Spawn Speed Modifier 1 · ethereal Health Percentage Values 0.8333, 0.6666, 0.5, 0.3333, 0.1666 · ethereal Enter Action Ids EtherealAnim, SpeedDown, RemoveMutators, SpawnLychSoul1, SpawnLychSoul2, SpawnLychSoul3 · ethereal Exit Action Ids NonEtherealAnim, SpeedUp
> > - **AbsorbTowerBuffsAction** tower Freeze Duration 5 · ignored Buffs SwitchDisplay, LychFreeze, TurboHero, HeatItUp:Pierce, HeatItUp:Pierce PierceUp, HeatItUp:Damage, HeatItUp:DamageLead, HeatItUp:Damage DamageUp, NavalTacticsRate, NavalTacticsPierce, NavalTacticsDamage, NavalTacticsVisibility, PatFusty:RallyingRoar, Biohack-Delay-Shutdown, Biohack-Delay, Biohack-Damage, Shutoff, ChangeDamageTypeHero, ArmorPiercingShellsMoab, ArmorPiercingShellsCeramic, ArmorPiercingShellsDamage, BuffIconStrikerjones-ArtilleryCommandDamage, BloodSacrificeBuff, LongArmOfLight, DamageMutatorZZZ, CPOEPMutatorZZZ, ChurchillArmorPiercingShellDisplay, MonkeyBoost, Thrive, TimeStopTowers, JarOfPickles, JarOfPicklesV2, JarOfPicklesV3, SeeInvisibilityPotion, SeeInvisibilityPotionV2, SeeInvisibilityPotionV3, SeeInvisibilityEffect, SharpeningStone, SharpeningStoneGreater, GeraldoUpgradeBlocker, BottleHotSauce, Fertilizer, BrickellFreezeOtherMinesMutator, TowerFreeze, FlightBoost · buffs Always Removed AcidicMixtureBuff, AcidicMixturePermaBuff, BerserkerBrew, BerserkerBrewBetter, BerserkerBrewPerma, BerserkerBrewBlockerMutation, Ultraboost, AbsoluteZeroRateBuff · buffs That Dont Heal BerserkerBrewBlockerMutation, BionicAugmentation, SeeInvisibilityPotionEffect · trigger Name AbsorbBuffs
> > - **SetSpeedPercentAction** percent 0.5
> > - **RemoveAllMutatorsAction** mutators To Ignore List PauseMovement, SetSpeedPercent, Invulnerable, CarpetSpikes, SpiritOfTheForestClose, SpiritOfTheForestMedium, SpiritOfTheForestFar, GrowBlock, Heartstopper, RushBehaviorMutator
> > - **SpawnBloonsAction** bloon Type MiniLych5 · spawn Count 1 · spawn Track Min 0.1 · spawn Track Max 0.15
> > - **SpawnBloonsAction #2** bloon Type MiniLych5 · spawn Count 1 · spawn Track Min 0.45 · spawn Track Max 0.5
> > - **SpawnBloonsAction #3** bloon Type MiniLych5 · spawn Count 1 · spawn Track Min 0.7 · spawn Track Max 0.75
> > - **SetSpeedPercentAction #2** percent 1 · revert yes
> > - **HealSelfAction** heal Percent 0.015 · boss Skull Increase Percent 0.2
> > - **LychTombstoneSpawnAction** bloon Type Tombstone5 · spawn Count 1 · spawn Dist Ahead -50
> > - **WorthReduction** worth Multiplier 0.35

%% col-break:50,b:purple-soft,sb:1,bc:purple %%
**Elite**

![[BTD6 Lych Elite.png|100]]

> [!info]- Elite 1 · 30,000 HP
> **Changes**
> - Boss: max Health +16,000 (14,000→30,000)
> - Boss: speed +0.4 (2→2.4)
> - LychBossSuperScript: regrow Action Ids RegrowHeal
> - LychBossSuperScript: tombstone Health Override +480 (1120→1600)
> - LychBossSuperScript: tombstone Moab Health Override +200 (100→300)
> - LychBossSuperScript: tombstone Bfb Health Override +350 (350→700)
> - LychBossSuperScript: tombstone Zomg Health Override +2000 (2000→4000)
> - LychBossSuperScript: tombstone Spawn Speed Modifier +0.1 (1→1.1)
> - LychBossSuperScript: ethereal Enter Action Ids EtherealAnim, SpeedDown, RemoveMutators, SpawnLychSoul1, SpawnLychSoul2, SpawnLychSoul3, SpawnLychSoul4, SpawnLychSoul5
> - SpawnBloonsAction: bloon Type MiniLych1 → MiniLychElite1
> - SpawnBloonsAction #2: bloon Type MiniLych1 → MiniLychElite1
> - SpawnBloonsAction #2: spawn Track Min −0.15 (0.45→0.3)
> - SpawnBloonsAction #2: spawn Track Max −0.15 (0.5→0.35)
> - new SpawnBloonsAction #3: bloon Type MiniLychElite1 · spawn Count 1 · spawn Track Min 0.45 · spawn Track Max 0.5
> - new SpawnBloonsAction #4: bloon Type MiniLychElite1 · spawn Count 1 · spawn Track Min 0.6 · spawn Track Max 0.65
> - new SpawnBloonsAction #5: bloon Type MiniLychElite1 · spawn Count 1 · spawn Track Min 0.75 · spawn Track Max 0.8
> - LychTombstoneSpawnAction: bloon Type Tombstone1 → TombstoneElite1
>
> > [!abstract]- Full behaviour elite 1
> > - **Boss** max Health 30,000 · layer Number 1 · speed 2.4
> > - **LychBossSuperScript** prevent Fallthrough yes · drain Interval 12 · drain Initial Interval 2 · drain Ethereal Exit Interval 0.5 · drain Action Ids AbsorbBuffs, AbsorbBuffsAnimTrigger · regrow Interval 9 · regrow Initial Interval 2 · regrow Drain Interval 3 · regrow Ethereal Exit Interval 3 · regrow Action Ids RegrowHeal · tombstone Interval 18 · tombstone Initial Interval 10 · tombstone Ethereal Exit Interval 2 · tombstone Action Ids SpawnTombstone · tombstone Health Override 1600 · tombstone Moab Health Override 300 · tombstone Bfb Health Override 700 · tombstone Zomg Health Override 4000 · tombstone Spawn Speed Modifier 1.1 · ethereal Health Percentage Values 0.8333, 0.6666, 0.5, 0.3333, 0.1666 · ethereal Enter Action Ids EtherealAnim, SpeedDown, RemoveMutators, SpawnLychSoul1, SpawnLychSoul2, SpawnLychSoul3, SpawnLychSoul4, SpawnLychSoul5 · ethereal Exit Action Ids NonEtherealAnim, SpeedUp
> > - **AbsorbTowerBuffsAction** tower Freeze Duration 5 · ignored Buffs SwitchDisplay, LychFreeze, TurboHero, HeatItUp:Pierce, HeatItUp:Pierce PierceUp, HeatItUp:Damage, HeatItUp:DamageLead, HeatItUp:Damage DamageUp, NavalTacticsRate, NavalTacticsPierce, NavalTacticsDamage, NavalTacticsVisibility, PatFusty:RallyingRoar, Biohack-Delay-Shutdown, Biohack-Delay, Biohack-Damage, Shutoff, ChangeDamageTypeHero, ArmorPiercingShellsMoab, ArmorPiercingShellsCeramic, ArmorPiercingShellsDamage, BuffIconStrikerjones-ArtilleryCommandDamage, BloodSacrificeBuff, LongArmOfLight, DamageMutatorZZZ, CPOEPMutatorZZZ, ChurchillArmorPiercingShellDisplay, MonkeyBoost, Thrive, TimeStopTowers, JarOfPickles, JarOfPicklesV2, JarOfPicklesV3, SeeInvisibilityPotion, SeeInvisibilityPotionV2, SeeInvisibilityPotionV3, SeeInvisibilityEffect, SharpeningStone, SharpeningStoneGreater, GeraldoUpgradeBlocker, BottleHotSauce, Fertilizer, BrickellFreezeOtherMinesMutator, TowerFreeze, FlightBoost · buffs Always Removed AcidicMixtureBuff, AcidicMixturePermaBuff, BerserkerBrew, BerserkerBrewBetter, BerserkerBrewPerma, BerserkerBrewBlockerMutation, Ultraboost, AbsoluteZeroRateBuff · buffs That Dont Heal BerserkerBrewBlockerMutation, BionicAugmentation, SeeInvisibilityPotionEffect · trigger Name AbsorbBuffs
> > - **SetSpeedPercentAction** percent 0.5
> > - **RemoveAllMutatorsAction** mutators To Ignore List PauseMovement, SetSpeedPercent, Invulnerable, CarpetSpikes, SpiritOfTheForestClose, SpiritOfTheForestMedium, SpiritOfTheForestFar, GrowBlock, Heartstopper, RushBehaviorMutator
> > - **SpawnBloonsAction** bloon Type MiniLychElite1 · spawn Count 1 · spawn Track Min 0.1 · spawn Track Max 0.15
> > - **SpawnBloonsAction #2** bloon Type MiniLychElite1 · spawn Count 1 · spawn Track Min 0.3 · spawn Track Max 0.35
> > - **SpawnBloonsAction #3** bloon Type MiniLychElite1 · spawn Count 1 · spawn Track Min 0.45 · spawn Track Max 0.5
> > - **SpawnBloonsAction #4** bloon Type MiniLychElite1 · spawn Count 1 · spawn Track Min 0.6 · spawn Track Max 0.65
> > - **SpawnBloonsAction #5** bloon Type MiniLychElite1 · spawn Count 1 · spawn Track Min 0.75 · spawn Track Max 0.8
> > - **SetSpeedPercentAction #2** percent 1 · revert yes
> > - **HealSelfAction** heal Percent 0.015 · boss Skull Increase Percent 0.2
> > - **LychTombstoneSpawnAction** bloon Type TombstoneElite1 · spawn Count 1 · spawn Dist Ahead -50
> > - **WorthReduction** worth Multiplier 0.35

> [!info]- Elite 2 · 180,000 HP
> **Changes**
> - Boss: max Health +150,000 (30,000→180,000)
> - Boss: speed +0.1 (2.4→2.5)
> - LychBossSuperScript: tombstone Health Override +2900 (1600→4500)
> - LychBossSuperScript: tombstone Moab Health Override +300 (300→600)
> - LychBossSuperScript: tombstone Bfb Health Override +800 (700→1500)
> - LychBossSuperScript: tombstone Zomg Health Override +1000 (4000→5000)
> - LychBossSuperScript: tombstone Spawn Speed Modifier +0.1 (1.1→1.2)
> - SpawnBloonsAction: bloon Type MiniLychElite1 → MiniLychElite2
> - SpawnBloonsAction #2: bloon Type MiniLychElite1 → MiniLychElite2
> - SpawnBloonsAction #3: bloon Type MiniLychElite1 → MiniLychElite2
> - SpawnBloonsAction #4: bloon Type MiniLychElite1 → MiniLychElite2
> - SpawnBloonsAction #5: bloon Type MiniLychElite1 → MiniLychElite2
> - LychTombstoneSpawnAction: bloon Type TombstoneElite1 → TombstoneElite2
>
> > [!abstract]- Full behaviour elite 2
> > - **Boss** max Health 180,000 · layer Number 1 · speed 2.5
> > - **LychBossSuperScript** prevent Fallthrough yes · drain Interval 12 · drain Initial Interval 2 · drain Ethereal Exit Interval 0.5 · drain Action Ids AbsorbBuffs, AbsorbBuffsAnimTrigger · regrow Interval 9 · regrow Initial Interval 2 · regrow Drain Interval 3 · regrow Ethereal Exit Interval 3 · regrow Action Ids RegrowHeal · tombstone Interval 18 · tombstone Initial Interval 10 · tombstone Ethereal Exit Interval 2 · tombstone Action Ids SpawnTombstone · tombstone Health Override 4500 · tombstone Moab Health Override 600 · tombstone Bfb Health Override 1500 · tombstone Zomg Health Override 5000 · tombstone Spawn Speed Modifier 1.2 · ethereal Health Percentage Values 0.8333, 0.6666, 0.5, 0.3333, 0.1666 · ethereal Enter Action Ids EtherealAnim, SpeedDown, RemoveMutators, SpawnLychSoul1, SpawnLychSoul2, SpawnLychSoul3, SpawnLychSoul4, SpawnLychSoul5 · ethereal Exit Action Ids NonEtherealAnim, SpeedUp
> > - **AbsorbTowerBuffsAction** tower Freeze Duration 5 · ignored Buffs SwitchDisplay, LychFreeze, TurboHero, HeatItUp:Pierce, HeatItUp:Pierce PierceUp, HeatItUp:Damage, HeatItUp:DamageLead, HeatItUp:Damage DamageUp, NavalTacticsRate, NavalTacticsPierce, NavalTacticsDamage, NavalTacticsVisibility, PatFusty:RallyingRoar, Biohack-Delay-Shutdown, Biohack-Delay, Biohack-Damage, Shutoff, ChangeDamageTypeHero, ArmorPiercingShellsMoab, ArmorPiercingShellsCeramic, ArmorPiercingShellsDamage, BuffIconStrikerjones-ArtilleryCommandDamage, BloodSacrificeBuff, LongArmOfLight, DamageMutatorZZZ, CPOEPMutatorZZZ, ChurchillArmorPiercingShellDisplay, MonkeyBoost, Thrive, TimeStopTowers, JarOfPickles, JarOfPicklesV2, JarOfPicklesV3, SeeInvisibilityPotion, SeeInvisibilityPotionV2, SeeInvisibilityPotionV3, SeeInvisibilityEffect, SharpeningStone, SharpeningStoneGreater, GeraldoUpgradeBlocker, BottleHotSauce, Fertilizer, BrickellFreezeOtherMinesMutator, TowerFreeze, FlightBoost · buffs Always Removed AcidicMixtureBuff, AcidicMixturePermaBuff, BerserkerBrew, BerserkerBrewBetter, BerserkerBrewPerma, BerserkerBrewBlockerMutation, Ultraboost, AbsoluteZeroRateBuff · buffs That Dont Heal BerserkerBrewBlockerMutation, BionicAugmentation, SeeInvisibilityPotionEffect · trigger Name AbsorbBuffs
> > - **SetSpeedPercentAction** percent 0.5
> > - **RemoveAllMutatorsAction** mutators To Ignore List PauseMovement, SetSpeedPercent, Invulnerable, CarpetSpikes, SpiritOfTheForestClose, SpiritOfTheForestMedium, SpiritOfTheForestFar, GrowBlock, Heartstopper, RushBehaviorMutator
> > - **SpawnBloonsAction** bloon Type MiniLychElite2 · spawn Count 1 · spawn Track Min 0.1 · spawn Track Max 0.15
> > - **SpawnBloonsAction #2** bloon Type MiniLychElite2 · spawn Count 1 · spawn Track Min 0.3 · spawn Track Max 0.35
> > - **SpawnBloonsAction #3** bloon Type MiniLychElite2 · spawn Count 1 · spawn Track Min 0.45 · spawn Track Max 0.5
> > - **SpawnBloonsAction #4** bloon Type MiniLychElite2 · spawn Count 1 · spawn Track Min 0.6 · spawn Track Max 0.65
> > - **SpawnBloonsAction #5** bloon Type MiniLychElite2 · spawn Count 1 · spawn Track Min 0.75 · spawn Track Max 0.8
> > - **SetSpeedPercentAction #2** percent 1 · revert yes
> > - **HealSelfAction** heal Percent 0.015 · boss Skull Increase Percent 0.2
> > - **LychTombstoneSpawnAction** bloon Type TombstoneElite2 · spawn Count 1 · spawn Dist Ahead -50
> > - **WorthReduction** worth Multiplier 0.35

> [!info]- Elite 3 · 1,100,000 HP
> **Changes**
> - Boss: max Health +920,000 (180,000→1,100,000)
> - Boss: speed +0.2 (2.5→2.7)
> - LychBossSuperScript: tombstone Health Override +5500 (4500→10,000)
> - LychBossSuperScript: tombstone Moab Health Override +200 (600→800)
> - LychBossSuperScript: tombstone Bfb Health Override +1500 (1500→3000)
> - LychBossSuperScript: tombstone Zomg Health Override +7000 (5000→12,000)
> - LychBossSuperScript: tombstone Spawn Speed Modifier +0.1 (1.2→1.3)
> - SpawnBloonsAction: bloon Type MiniLychElite2 → MiniLychElite3
> - SpawnBloonsAction #2: bloon Type MiniLychElite2 → MiniLychElite3
> - SpawnBloonsAction #3: bloon Type MiniLychElite2 → MiniLychElite3
> - SpawnBloonsAction #4: bloon Type MiniLychElite2 → MiniLychElite3
> - SpawnBloonsAction #5: bloon Type MiniLychElite2 → MiniLychElite3
> - LychTombstoneSpawnAction: bloon Type TombstoneElite2 → TombstoneElite3
>
> > [!abstract]- Full behaviour elite 3
> > - **Boss** max Health 1,100,000 · layer Number 1 · speed 2.7
> > - **LychBossSuperScript** prevent Fallthrough yes · drain Interval 12 · drain Initial Interval 2 · drain Ethereal Exit Interval 0.5 · drain Action Ids AbsorbBuffs, AbsorbBuffsAnimTrigger · regrow Interval 9 · regrow Initial Interval 2 · regrow Drain Interval 3 · regrow Ethereal Exit Interval 3 · regrow Action Ids RegrowHeal · tombstone Interval 18 · tombstone Initial Interval 10 · tombstone Ethereal Exit Interval 2 · tombstone Action Ids SpawnTombstone · tombstone Health Override 10,000 · tombstone Moab Health Override 800 · tombstone Bfb Health Override 3000 · tombstone Zomg Health Override 12,000 · tombstone Spawn Speed Modifier 1.3 · ethereal Health Percentage Values 0.8333, 0.6666, 0.5, 0.3333, 0.1666 · ethereal Enter Action Ids EtherealAnim, SpeedDown, RemoveMutators, SpawnLychSoul1, SpawnLychSoul2, SpawnLychSoul3, SpawnLychSoul4, SpawnLychSoul5 · ethereal Exit Action Ids NonEtherealAnim, SpeedUp
> > - **AbsorbTowerBuffsAction** tower Freeze Duration 5 · ignored Buffs SwitchDisplay, LychFreeze, TurboHero, HeatItUp:Pierce, HeatItUp:Pierce PierceUp, HeatItUp:Damage, HeatItUp:DamageLead, HeatItUp:Damage DamageUp, NavalTacticsRate, NavalTacticsPierce, NavalTacticsDamage, NavalTacticsVisibility, PatFusty:RallyingRoar, Biohack-Delay-Shutdown, Biohack-Delay, Biohack-Damage, Shutoff, ChangeDamageTypeHero, ArmorPiercingShellsMoab, ArmorPiercingShellsCeramic, ArmorPiercingShellsDamage, BuffIconStrikerjones-ArtilleryCommandDamage, BloodSacrificeBuff, LongArmOfLight, DamageMutatorZZZ, CPOEPMutatorZZZ, ChurchillArmorPiercingShellDisplay, MonkeyBoost, Thrive, TimeStopTowers, JarOfPickles, JarOfPicklesV2, JarOfPicklesV3, SeeInvisibilityPotion, SeeInvisibilityPotionV2, SeeInvisibilityPotionV3, SeeInvisibilityEffect, SharpeningStone, SharpeningStoneGreater, GeraldoUpgradeBlocker, BottleHotSauce, Fertilizer, BrickellFreezeOtherMinesMutator, TowerFreeze, FlightBoost · buffs Always Removed AcidicMixtureBuff, AcidicMixturePermaBuff, BerserkerBrew, BerserkerBrewBetter, BerserkerBrewPerma, BerserkerBrewBlockerMutation, Ultraboost, AbsoluteZeroRateBuff · buffs That Dont Heal BerserkerBrewBlockerMutation, BionicAugmentation, SeeInvisibilityPotionEffect · trigger Name AbsorbBuffs
> > - **SetSpeedPercentAction** percent 0.5
> > - **RemoveAllMutatorsAction** mutators To Ignore List PauseMovement, SetSpeedPercent, Invulnerable, CarpetSpikes, SpiritOfTheForestClose, SpiritOfTheForestMedium, SpiritOfTheForestFar, GrowBlock, Heartstopper, RushBehaviorMutator
> > - **SpawnBloonsAction** bloon Type MiniLychElite3 · spawn Count 1 · spawn Track Min 0.1 · spawn Track Max 0.15
> > - **SpawnBloonsAction #2** bloon Type MiniLychElite3 · spawn Count 1 · spawn Track Min 0.3 · spawn Track Max 0.35
> > - **SpawnBloonsAction #3** bloon Type MiniLychElite3 · spawn Count 1 · spawn Track Min 0.45 · spawn Track Max 0.5
> > - **SpawnBloonsAction #4** bloon Type MiniLychElite3 · spawn Count 1 · spawn Track Min 0.6 · spawn Track Max 0.65
> > - **SpawnBloonsAction #5** bloon Type MiniLychElite3 · spawn Count 1 · spawn Track Min 0.75 · spawn Track Max 0.8
> > - **SetSpeedPercentAction #2** percent 1 · revert yes
> > - **HealSelfAction** heal Percent 0.015 · boss Skull Increase Percent 0.2
> > - **LychTombstoneSpawnAction** bloon Type TombstoneElite3 · spawn Count 1 · spawn Dist Ahead -50
> > - **WorthReduction** worth Multiplier 0.35

> [!info]- Elite 4 · 4,800,000 HP
> **Changes**
> - Boss: max Health +3,700,000 (1,100,000→4,800,000)
> - Boss: speed +0.1 (2.7→2.8)
> - LychBossSuperScript: tombstone Health Override +110,000 (10,000→120,000)
> - LychBossSuperScript: tombstone Moab Health Override +700 (800→1500)
> - LychBossSuperScript: tombstone Bfb Health Override +4500 (3000→7500)
> - LychBossSuperScript: tombstone Zomg Health Override +13,000 (12,000→25,000)
> - LychBossSuperScript: tombstone Spawn Speed Modifier +0.5 (1.3→1.8)
> - SpawnBloonsAction: bloon Type MiniLychElite3 → MiniLychElite4
> - SpawnBloonsAction #2: bloon Type MiniLychElite3 → MiniLychElite4
> - SpawnBloonsAction #3: bloon Type MiniLychElite3 → MiniLychElite4
> - SpawnBloonsAction #4: bloon Type MiniLychElite3 → MiniLychElite4
> - SpawnBloonsAction #5: bloon Type MiniLychElite3 → MiniLychElite4
> - LychTombstoneSpawnAction: bloon Type TombstoneElite3 → TombstoneElite4
>
> > [!abstract]- Full behaviour elite 4
> > - **Boss** max Health 4,800,000 · layer Number 1 · speed 2.8
> > - **LychBossSuperScript** prevent Fallthrough yes · drain Interval 12 · drain Initial Interval 2 · drain Ethereal Exit Interval 0.5 · drain Action Ids AbsorbBuffs, AbsorbBuffsAnimTrigger · regrow Interval 9 · regrow Initial Interval 2 · regrow Drain Interval 3 · regrow Ethereal Exit Interval 3 · regrow Action Ids RegrowHeal · tombstone Interval 18 · tombstone Initial Interval 10 · tombstone Ethereal Exit Interval 2 · tombstone Action Ids SpawnTombstone · tombstone Health Override 120,000 · tombstone Moab Health Override 1500 · tombstone Bfb Health Override 7500 · tombstone Zomg Health Override 25,000 · tombstone Spawn Speed Modifier 1.8 · ethereal Health Percentage Values 0.8333, 0.6666, 0.5, 0.3333, 0.1666 · ethereal Enter Action Ids EtherealAnim, SpeedDown, RemoveMutators, SpawnLychSoul1, SpawnLychSoul2, SpawnLychSoul3, SpawnLychSoul4, SpawnLychSoul5 · ethereal Exit Action Ids NonEtherealAnim, SpeedUp
> > - **AbsorbTowerBuffsAction** tower Freeze Duration 5 · ignored Buffs SwitchDisplay, LychFreeze, TurboHero, HeatItUp:Pierce, HeatItUp:Pierce PierceUp, HeatItUp:Damage, HeatItUp:DamageLead, HeatItUp:Damage DamageUp, NavalTacticsRate, NavalTacticsPierce, NavalTacticsDamage, NavalTacticsVisibility, PatFusty:RallyingRoar, Biohack-Delay-Shutdown, Biohack-Delay, Biohack-Damage, Shutoff, ChangeDamageTypeHero, ArmorPiercingShellsMoab, ArmorPiercingShellsCeramic, ArmorPiercingShellsDamage, BuffIconStrikerjones-ArtilleryCommandDamage, BloodSacrificeBuff, LongArmOfLight, DamageMutatorZZZ, CPOEPMutatorZZZ, ChurchillArmorPiercingShellDisplay, MonkeyBoost, Thrive, TimeStopTowers, JarOfPickles, JarOfPicklesV2, JarOfPicklesV3, SeeInvisibilityPotion, SeeInvisibilityPotionV2, SeeInvisibilityPotionV3, SeeInvisibilityEffect, SharpeningStone, SharpeningStoneGreater, GeraldoUpgradeBlocker, BottleHotSauce, Fertilizer, BrickellFreezeOtherMinesMutator, TowerFreeze, FlightBoost · buffs Always Removed AcidicMixtureBuff, AcidicMixturePermaBuff, BerserkerBrew, BerserkerBrewBetter, BerserkerBrewPerma, BerserkerBrewBlockerMutation, Ultraboost, AbsoluteZeroRateBuff · buffs That Dont Heal BerserkerBrewBlockerMutation, BionicAugmentation, SeeInvisibilityPotionEffect · trigger Name AbsorbBuffs
> > - **SetSpeedPercentAction** percent 0.5
> > - **RemoveAllMutatorsAction** mutators To Ignore List PauseMovement, SetSpeedPercent, Invulnerable, CarpetSpikes, SpiritOfTheForestClose, SpiritOfTheForestMedium, SpiritOfTheForestFar, GrowBlock, Heartstopper, RushBehaviorMutator
> > - **SpawnBloonsAction** bloon Type MiniLychElite4 · spawn Count 1 · spawn Track Min 0.1 · spawn Track Max 0.15
> > - **SpawnBloonsAction #2** bloon Type MiniLychElite4 · spawn Count 1 · spawn Track Min 0.3 · spawn Track Max 0.35
> > - **SpawnBloonsAction #3** bloon Type MiniLychElite4 · spawn Count 1 · spawn Track Min 0.45 · spawn Track Max 0.5
> > - **SpawnBloonsAction #4** bloon Type MiniLychElite4 · spawn Count 1 · spawn Track Min 0.6 · spawn Track Max 0.65
> > - **SpawnBloonsAction #5** bloon Type MiniLychElite4 · spawn Count 1 · spawn Track Min 0.75 · spawn Track Max 0.8
> > - **SetSpeedPercentAction #2** percent 1 · revert yes
> > - **HealSelfAction** heal Percent 0.015 · boss Skull Increase Percent 0.2
> > - **LychTombstoneSpawnAction** bloon Type TombstoneElite4 · spawn Count 1 · spawn Dist Ahead -50
> > - **WorthReduction** worth Multiplier 0.35

> [!info]- Elite 5 · 24,000,000 HP
> **Changes**
> - Boss: max Health ∞
> - Boss: speed +0.1 (2.8→2.9)
> - LychBossSuperScript: tombstone Health Override +380,000 (120,000→500,000)
> - LychBossSuperScript: tombstone Moab Health Override +2500 (1500→4000)
> - LychBossSuperScript: tombstone Bfb Health Override +500 (7500→8000)
> - LychBossSuperScript: tombstone Zomg Health Override +55,000 (25,000→80,000)
> - LychBossSuperScript: tombstone Spawn Speed Modifier +1.2 (1.8→3)
> - SpawnBloonsAction: bloon Type MiniLychElite4 → MiniLychElite5
> - SpawnBloonsAction #2: bloon Type MiniLychElite4 → MiniLychElite5
> - SpawnBloonsAction #3: bloon Type MiniLychElite4 → MiniLychElite5
> - SpawnBloonsAction #4: bloon Type MiniLychElite4 → MiniLychElite5
> - SpawnBloonsAction #5: bloon Type MiniLychElite4 → MiniLychElite5
> - LychTombstoneSpawnAction: bloon Type TombstoneElite4 → TombstoneElite5
>
> > [!abstract]- Full behaviour elite 5
> > - **Boss** max Health ∞ · layer Number 1 · speed 2.9
> > - **LychBossSuperScript** prevent Fallthrough yes · drain Interval 12 · drain Initial Interval 2 · drain Ethereal Exit Interval 0.5 · drain Action Ids AbsorbBuffs, AbsorbBuffsAnimTrigger · regrow Interval 9 · regrow Initial Interval 2 · regrow Drain Interval 3 · regrow Ethereal Exit Interval 3 · regrow Action Ids RegrowHeal · tombstone Interval 18 · tombstone Initial Interval 10 · tombstone Ethereal Exit Interval 2 · tombstone Action Ids SpawnTombstone · tombstone Health Override 500,000 · tombstone Moab Health Override 4000 · tombstone Bfb Health Override 8000 · tombstone Zomg Health Override 80,000 · tombstone Spawn Speed Modifier 3 · ethereal Health Percentage Values 0.8333, 0.6666, 0.5, 0.3333, 0.1666 · ethereal Enter Action Ids EtherealAnim, SpeedDown, RemoveMutators, SpawnLychSoul1, SpawnLychSoul2, SpawnLychSoul3, SpawnLychSoul4, SpawnLychSoul5 · ethereal Exit Action Ids NonEtherealAnim, SpeedUp
> > - **AbsorbTowerBuffsAction** tower Freeze Duration 5 · ignored Buffs SwitchDisplay, LychFreeze, TurboHero, HeatItUp:Pierce, HeatItUp:Pierce PierceUp, HeatItUp:Damage, HeatItUp:DamageLead, HeatItUp:Damage DamageUp, NavalTacticsRate, NavalTacticsPierce, NavalTacticsDamage, NavalTacticsVisibility, PatFusty:RallyingRoar, Biohack-Delay-Shutdown, Biohack-Delay, Biohack-Damage, Shutoff, ChangeDamageTypeHero, ArmorPiercingShellsMoab, ArmorPiercingShellsCeramic, ArmorPiercingShellsDamage, BuffIconStrikerjones-ArtilleryCommandDamage, BloodSacrificeBuff, LongArmOfLight, DamageMutatorZZZ, CPOEPMutatorZZZ, ChurchillArmorPiercingShellDisplay, MonkeyBoost, Thrive, TimeStopTowers, JarOfPickles, JarOfPicklesV2, JarOfPicklesV3, SeeInvisibilityPotion, SeeInvisibilityPotionV2, SeeInvisibilityPotionV3, SeeInvisibilityEffect, SharpeningStone, SharpeningStoneGreater, GeraldoUpgradeBlocker, BottleHotSauce, Fertilizer, BrickellFreezeOtherMinesMutator, TowerFreeze, FlightBoost · buffs Always Removed AcidicMixtureBuff, AcidicMixturePermaBuff, BerserkerBrew, BerserkerBrewBetter, BerserkerBrewPerma, BerserkerBrewBlockerMutation, Ultraboost, AbsoluteZeroRateBuff · buffs That Dont Heal BerserkerBrewBlockerMutation, BionicAugmentation, SeeInvisibilityPotionEffect · trigger Name AbsorbBuffs
> > - **SetSpeedPercentAction** percent 0.5
> > - **RemoveAllMutatorsAction** mutators To Ignore List PauseMovement, SetSpeedPercent, Invulnerable, CarpetSpikes, SpiritOfTheForestClose, SpiritOfTheForestMedium, SpiritOfTheForestFar, GrowBlock, Heartstopper, RushBehaviorMutator
> > - **SpawnBloonsAction** bloon Type MiniLychElite5 · spawn Count 1 · spawn Track Min 0.1 · spawn Track Max 0.15
> > - **SpawnBloonsAction #2** bloon Type MiniLychElite5 · spawn Count 1 · spawn Track Min 0.3 · spawn Track Max 0.35
> > - **SpawnBloonsAction #3** bloon Type MiniLychElite5 · spawn Count 1 · spawn Track Min 0.45 · spawn Track Max 0.5
> > - **SpawnBloonsAction #4** bloon Type MiniLychElite5 · spawn Count 1 · spawn Track Min 0.6 · spawn Track Max 0.65
> > - **SpawnBloonsAction #5** bloon Type MiniLychElite5 · spawn Count 1 · spawn Track Min 0.75 · spawn Track Max 0.8
> > - **SetSpeedPercentAction #2** percent 1 · revert yes
> > - **HealSelfAction** heal Percent 0.015 · boss Skull Increase Percent 0.2
> > - **LychTombstoneSpawnAction** bloon Type TombstoneElite5 · spawn Count 1 · spawn Dist Ahead -50
> > - **WorthReduction** worth Multiplier 0.35

%% col-end %%
