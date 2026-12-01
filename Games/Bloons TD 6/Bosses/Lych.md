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

> [!summary] In-game description
> Gravelord Lych drains buffs from your Monkeys and has regenerative properties.
> Lych regularly summons Bloon Tombs which summon MOAB-class Bloons. Destroy them asap!
> When each skull on its health bar is reached, Lych goes ethereal and Lych souls are summoned.
> When ethereal, Lych cannot be damaged until all Lych souls have been popped.
> Zombie MOAB-class Bloons do not spawn children.
> While Lych is on the map, sellback value of all Monkeys is reduced significantly.

| Tier | Health | Speed | Elite health | Elite speed |
|---|---|---|---|---|
| 1 | 14,000 | 2 | 30,000 | 2.4 |
| 2 | 52,500 | 2.05 | 180,000 | 2.5 |
| 3 | 220,000 | 2.1 | 1,100,000 | 2.7 |
| 4 | 525,000 | 2.15 | 4,800,000 | 2.8 |
| 5 | 2,100,000 | 2.2 | 24,000,000 | 2.9 |

## Tier 1 behaviour

- **Boss** max Health 14000 · layer Number 1 · speed 2
- **LychBossSuperScript** prevent Fallthrough yes · drain Interval 12 · drain Initial Interval 2 · drain Ethereal Exit Interval 0.5 · drain Action Ids AbsorbBuffs, AbsorbBuffsAnimTrigger · regrow Interval 9 · regrow Initial Interval 2 · regrow Drain Interval 3 · regrow Ethereal Exit Interval 3 · regrow Action Ids RegrowHeal, RegrowHealAnim · tombstone Interval 18 · tombstone Initial Interval 10 · tombstone Ethereal Exit Interval 2 · tombstone Action Ids SpawnTombstone · tombstone Health Override 1120 · tombstone Moab Health Override 100 · tombstone Bfb Health Override 350 · tombstone Zomg Health Override 2000 · tombstone Spawn Speed Modifier 1 · ethereal Health Percentage Values 0.8333, 0.6666, 0.5, 0.3333, 0.1666 · ethereal Enter Action Ids EtherealAnim, SpeedDown, RemoveMutators, SpawnLychSoul1, SpawnLychSoul2, SpawnLychSoul3 · ethereal Exit Action Ids NonEtherealAnim, SpeedUp
- **AbsorbTowerBuffsAction** tower Freeze Duration 5 · ignored Buffs SwitchDisplay, LychFreeze, TurboHero, HeatItUp:Pierce, HeatItUp:Pierce PierceUp, HeatItUp:Damage, HeatItUp:DamageLead, HeatItUp:Damage DamageUp, NavalTacticsRate, NavalTacticsPierce, NavalTacticsDamage, NavalTacticsVisibility, PatFusty:RallyingRoar, Biohack-Delay-Shutdown, Biohack-Delay, Biohack-Damage, Shutoff, ChangeDamageTypeHero, ArmorPiercingShellsMoab, ArmorPiercingShellsCeramic, ArmorPiercingShellsDamage, BuffIconStrikerjones-ArtilleryCommandDamage, BloodSacrificeBuff, LongArmOfLight, DamageMutatorZZZ, CPOEPMutatorZZZ, ChurchillArmorPiercingShellDisplay, MonkeyBoost, Thrive, TimeStopTowers, JarOfPickles, JarOfPicklesV2, JarOfPicklesV3, SeeInvisibilityPotion, SeeInvisibilityPotionV2, SeeInvisibilityPotionV3, SeeInvisibilityEffect, SharpeningStone, SharpeningStoneGreater, GeraldoUpgradeBlocker, BottleHotSauce, Fertilizer, BrickellFreezeOtherMinesMutator, TowerFreeze, FlightBoost · buffs Always Removed AcidicMixtureBuff, AcidicMixturePermaBuff, BerserkerBrew, BerserkerBrewBetter, BerserkerBrewPerma, BerserkerBrewBlockerMutation, Ultraboost, AbsoluteZeroRateBuff · buffs That Dont Heal BerserkerBrewBlockerMutation, BionicAugmentation, SeeInvisibilityPotionEffect · trigger Name AbsorbBuffs
- **SetSpeedPercentAction** percent 0.5
- **RemoveAllMutatorsAction** mutators To Ignore List PauseMovement, SetSpeedPercent, Invulnerable, CarpetSpikes, SpiritOfTheForestClose, SpiritOfTheForestMedium, SpiritOfTheForestFar, GrowBlock, Heartstopper, RushBehaviorMutator
- **SpawnBloonsAction** bloon Type MiniLych1 · spawn Count 1 · spawn Track Min 0.1 · spawn Track Max 0.15
- **SpawnBloonsAction #2** bloon Type MiniLych1 · spawn Count 1 · spawn Track Min 0.45 · spawn Track Max 0.5
- **SetSpeedPercentAction #2** percent 1 · revert yes
- **HealSelfAction** heal Percent 0.015 · boss Skull Increase Percent 0.2
- **LychTombstoneSpawnAction** bloon Type Tombstone1 · spawn Count 1 · spawn Dist Ahead -50
- **WorthReduction** worth Multiplier 0.35

### Tier 2 vs 1
- **Boss**: max Health 14000 → max Health 52500 · speed 2 → speed 2.05
- **LychBossSuperScript**: regrow Action Ids RegrowHeal, RegrowHealAnim → regrow Action Ids RegrowHeal · tombstone Health Override 1120 → tombstone Health Override 4200 · tombstone Moab Health Override 100 → tombstone Moab Health Override 200 · tombstone Bfb Health Override 350 → tombstone Bfb Health Override 700 · tombstone Zomg Health Override 2000 → tombstone Zomg Health Override 4000
- **SpawnBloonsAction**: bloon Type MiniLych1 → bloon Type MiniLych2
- **SpawnBloonsAction #2**: bloon Type MiniLych1 → bloon Type MiniLych2
- new **SpawnBloonsAction #3**: bloon Type MiniLych2 · spawn Count 1 · spawn Track Min 0.7 · spawn Track Max 0.75
- **LychTombstoneSpawnAction**: bloon Type Tombstone1 → bloon Type Tombstone2

### Tier 3 vs 2
- **Boss**: max Health 52500 → max Health 220000 · speed 2.05 → speed 2.1
- **LychBossSuperScript**: tombstone Health Override 4200 → tombstone Health Override 17600 · tombstone Moab Health Override 200 → tombstone Moab Health Override 400 · tombstone Bfb Health Override 700 → tombstone Bfb Health Override 1400 · tombstone Zomg Health Override 4000 → tombstone Zomg Health Override 8000
- **SpawnBloonsAction**: bloon Type MiniLych2 → bloon Type MiniLych3
- **SpawnBloonsAction #2**: bloon Type MiniLych2 → bloon Type MiniLych3
- **SpawnBloonsAction #3**: bloon Type MiniLych2 → bloon Type MiniLych3
- **LychTombstoneSpawnAction**: bloon Type Tombstone2 → bloon Type Tombstone3

### Tier 4 vs 3
- **Boss**: max Health 220000 → max Health 525000 · speed 2.1 → speed 2.15
- **LychBossSuperScript**: tombstone Health Override 17600 → tombstone Health Override 42000 · tombstone Moab Health Override 400 → tombstone Moab Health Override 600 · tombstone Bfb Health Override 1400 → tombstone Bfb Health Override 2100 · tombstone Zomg Health Override 8000 → tombstone Zomg Health Override 12000
- **SpawnBloonsAction**: bloon Type MiniLych3 → bloon Type MiniLych4
- **SpawnBloonsAction #2**: bloon Type MiniLych3 → bloon Type MiniLych4
- **SpawnBloonsAction #3**: bloon Type MiniLych3 → bloon Type MiniLych4
- **LychTombstoneSpawnAction**: bloon Type Tombstone3 → bloon Type Tombstone4

### Tier 5 vs 4
- **Boss**: max Health 525000 → max Health 2100000 · speed 2.15 → speed 2.2
- **LychBossSuperScript**: tombstone Health Override 42000 → tombstone Health Override 168000 · tombstone Moab Health Override 600 → tombstone Moab Health Override 900 · tombstone Bfb Health Override 2100 → tombstone Bfb Health Override 3150 · tombstone Zomg Health Override 12000 → tombstone Zomg Health Override 18000
- **SpawnBloonsAction**: bloon Type MiniLych4 → bloon Type MiniLych5
- **SpawnBloonsAction #2**: bloon Type MiniLych4 → bloon Type MiniLych5
- **SpawnBloonsAction #3**: bloon Type MiniLych4 → bloon Type MiniLych5
- **LychTombstoneSpawnAction**: bloon Type Tombstone4 → bloon Type Tombstone5

## Elite vs normal (tier 1)
- **Boss**: max Health 14000 → max Health 30000 · speed 2 → speed 2.4
- **LychBossSuperScript**: regrow Action Ids RegrowHeal, RegrowHealAnim → regrow Action Ids RegrowHeal · tombstone Health Override 1120 → tombstone Health Override 1600 · tombstone Moab Health Override 100 → tombstone Moab Health Override 300 · tombstone Bfb Health Override 350 → tombstone Bfb Health Override 700 · tombstone Zomg Health Override 2000 → tombstone Zomg Health Override 4000 · tombstone Spawn Speed Modifier 1 → tombstone Spawn Speed Modifier 1.1 · ethereal Enter Action Ids EtherealAnim, SpeedDown, RemoveMutators, SpawnLychSoul1, SpawnLychSoul2, SpawnLychSoul3 → ethereal Enter Action Ids EtherealAnim, SpeedDown, RemoveMutators, SpawnLychSoul1, SpawnLychSoul2, SpawnLychSoul3, SpawnLychSoul4, SpawnLychSoul5
- **SpawnBloonsAction**: bloon Type MiniLych1 → bloon Type MiniLychElite1
- **SpawnBloonsAction #2**: bloon Type MiniLych1 → bloon Type MiniLychElite1 · spawn Track Min 0.45 → spawn Track Min 0.3 · spawn Track Max 0.5 → spawn Track Max 0.35
- new **SpawnBloonsAction #3**: bloon Type MiniLychElite1 · spawn Count 1 · spawn Track Min 0.45 · spawn Track Max 0.5
- new **SpawnBloonsAction #4**: bloon Type MiniLychElite1 · spawn Count 1 · spawn Track Min 0.6 · spawn Track Max 0.65
- new **SpawnBloonsAction #5**: bloon Type MiniLychElite1 · spawn Count 1 · spawn Track Min 0.75 · spawn Track Max 0.8
- **LychTombstoneSpawnAction**: bloon Type Tombstone1 → bloon Type TombstoneElite1
