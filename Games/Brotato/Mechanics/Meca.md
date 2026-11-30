---
tags:
  - brotato/mechanic
  - brotato/dlc/primal-dread
---
# Meca

[[Brotato]] › [[Evolution]] › Meca · flowchart: [[Evolution Flow.canvas|Evolution Flow]]

> [!summary] At a glance
> - Mechanize a weapon for `meca rank + 1` (rank starts at 0) [[Evolution Drops#Meca parts|meca parts]]. Pick **1 of 2 stats** from two different groups.
> - Each rank adds meca power: `+3%` damage and stat scaling per power (1, 3, 6, 10…).
> - Same 4 stat groups for every weapon. Build damage always offers **your highest** damage stat.

^glance

The picked stat bonuses count toward your stats while you hold the weapon.

## One mechanize
1. **Pay** 1, then 2, then 3… parts. Any weapon that isn't cursed or mutant.
2. **Roll** from 2 **different** [[#The four stat groups|groups]]. The same stat again stacks.
3. **Meca power** + cost.
4. **First time only:** +1 evolution, weapon becomes meca.

## Meca power
Meca power = all parts spent on the weapon, so it grows `1, 3, 6, 10…` and has **no cap**. Recalculated from the original weapon, not stacked:
- damage and stat scaling: **+3% per power** (`+108%` after 8 mechanizes, then still growing)
- crit damage: **+2% per power**
- lifesteal: **+3% per power** (weapons that have some)
- structure weapons: damage and spawn rate

## The four stat groups
| Group | Stats | How the stat is picked |
|---|---|---|
| Defense | Max HP, Armor, Dodge, HP regen, Lifesteal | random |
| Support | Speed, Range, Luck, Harvesting | random |
| Damage | % Damage, Attack speed, Crit chance | random |
| Build damage | Melee, Ranged, Engineering, Elemental | **your highest**; ties go to what the weapon scales with |

- 2 of the 4 groups are drawn at random, so each group shows up about half the time.
- Skipped: dodge at the dodge cap, crit at the crit cap, and stats your character bans. Check your character in [[Characters]].

## Stat value by rank
Here Rn is the n-th mechanize of the weapon: it costs n parts and takes meca rank from n−1 to n.

| Stat | R1 | R2 | R3 | R4 | R5 | R6 | R7 | R8+ |
|---|---|---|---|---|---|---|---|---|
| Max HP · Dodge · Speed | 3 | 4 | 6 | 7 | 8 | 9 | 11 | 12 |
| Armor · Lifesteal · Ranged · Elemental | 1 | 1 | 2 | 2 | 3 | 3 | 4 | 4 |
| HP regen · Engineering | 2 | 2 | 3 | 3 | 4 | 4 | 5 | 5 |
| Range | 15 | 21 | 28 | 34 | 41 | 47 | 54 | 60 |
| Luck · Attack speed | 5 | 7 | 9 | 11 | 14 | 16 | 18 | 20 |
| Harvesting | 5 | 6 | 8 | 9 | 9 | 10 | 11 | 12 |
| % Damage | 5 | 6 | 8 | 9 | 11 | 13 | 14 | 16 |
| Crit chance | 3 | 4 | 5 | 6 | 6 | 7 | 8 | 9 |
| Melee | 2 | 3 | 4 | 5 | 5 | 6 | 7 | 8 |

R1 matches a common level-up, R8 a legendary one. From the 9th mechanize on, the stat value stays at R8, but meca power (damage) keeps growing. Source: game code, and the 12 Nov 2026 *Balancing Patch* notes ("stat options … stop growing after rank 8"; damage bonus cut from +5% to +3% per meca power, extra piercing and bounce removed). Part costs: [[Meca rank costs]]. Could be off by 1 where rounding lands on exactly .5.

## Combining and selling
- **Combining** two meca weapons adds their power and parts, keeps the higher rank and merges stat bonuses. No new choice.
- **Selling or recycling** refunds every part spent. See [[Prices and Rerolls#Recycling]].

## Meca weapons in the shop
```
chance = 81% × (1 − 1/(1 + evolution/70))     (evolution > 0)
```
- About 10% at +10, 24% at +30, 40% at +70.
- Arrives at rank 1. You pick its stat before buying.
- With both DLCs, the higher of evolution and curse rolls first. An item can't be both. See [[Curse#Curse chance]].

## Max damage per weapon
Top tier, base damage before your stats. Cursed best = +110% roll. Meca R8 = 36 parts, R12 = 78 parts; meca power has no cap. Per-tier detail in each weapon note's Cursed and Meca rows, with max damage per tier in its stats row.

| Weapon | Top tier | Base | Cursed best | Meca R8 | Meca R12 |
|---|---|---|---|---|---|
| [[Obliterator]] | 4 | 400 | 840 | **832** | 1336 |
| [[Excalibur]] | 4 | 200 | 420 | **416** | 668 |
| [[War Hammer]] | 4 | 200 | 420 | **416** | 668 |
| [[Scythe]] | 4 | 150 | 315 | **312** | 501 |
| [[Brick]] | 4 | 120 | 252 | **250** | 401 |
| [[Hammer]] | 4 | 120 | 252 | **250** | 401 |
| [[Nuclear Launcher]] | 4 | 120 | 252 | **250** | 401 |
| [[Particle Accelerator]] | 4 | 120 | 252 | **250** | 401 |
| [[Plasma Sledgehammer]] | 4 | 120 | 252 | **250** | 401 |
| [[Tranq Rifle]] | 4 | 120 | 252 | **250** | 401 |
| [[Anchor]] | 4 | 110 | 231 | **229** | 368 |
| [[Cestus]] | 4 | 100 | 210 | **208** | 334 |
| [[Dextroyer]] | 4 | 100 | 210 | **208** | 334 |
| [[Laser Gun]] | 4 | 100 | 210 | **208** | 334 |
| [[Mace]] | 4 | 100 | 210 | **208** | 334 |
| [[Captains Sword]] | 4 | 80 | 168 | **167** | 268 |
| [[Flaming Brass Knuckles]] | 4 | 80 | 168 | **167** | 268 |
| [[Power Fist]] | 4 | 80 | 168 | **167** | 268 |
| [[Rocket Launcher]] | 4 | 80 | 168 | **167** | 268 |
| [[Sniper Gun]] | 4 | 80 | 168 | **167** | 268 |
| [[Trident]] | 4 | 80 | 168 | **167** | 268 |
| [[Meat Tenderizer]] | 4 | 75 | 158 | **156** | 251 |
| [[Thunder Sword]] | 4 | 75 | 158 | **156** | 251 |
| [[Blunderbuss]] | 4 | 70 | 147 | **146** | 234 |
| [[Rock]] | 4 | 70 | 147 | **146** | 234 |
| [[Shovel]] | 4 | 68 | 143 | **142** | 228 |
| [[Sword]] | 4 | 65 | 137 | **136** | 218 |
| [[Fist]] | 4 | 64 | 135 | **134** | 214 |
| [[Cacti Club]] | 4 | 60 | 126 | **125** | 201 |
| [[Spear]] | 4 | 60 | 126 | **125** | 201 |
| [[Bloody Vorpal]] | 4 | 55 | 116 | **115** | 184 |
| [[Jousting Lance]] | 4 | 50 | 105 | **104** | 167 |
| [[Pistol]] | 4 | 50 | 105 | **104** | 167 |
| [[Hatchet]] | 4 | 45 | 95 | **94** | 151 |
| [[Ghost Axe]] | 4 | 40 | 84 | **84** | 134 |
| [[Icicle]] | 4 | 40 | 84 | **84** | 134 |
| [[Revolver]] | 4 | 40 | 84 | **84** | 134 |
| [[Light Saber]] | 4 | 38 | 80 | **80** | 127 |
| [[Rail Gun]] | 4 | 35 | 74 | **73** | 117 |
| [[Sticky Grenade]] | 4 | 35 | 74 | **73** | 117 |
| [[Boomerang]] | 4 | 34 | 72 | **71** | 114 |
| [[Flail]] | 4 | 32 | 68 | **67** | 107 |
| [[Chopper]] | 4 | 30 | 63 | **63** | 101 |
| [[Fighting Stick]] | 4 | 30 | 63 | **63** | 101 |
| [[Ghost Scepter]] | 4 | 30 | 63 | **63** | 101 |
| [[Grenade Launcher]] | 4 | 30 | 63 | **63** | 101 |
| [[Hiking Stick]] | 4 | 30 | 63 | **63** | 101 |
| [[Medical Gun]] | 4 | 30 | 63 | **63** | 101 |
| [[Plank]] | 4 | 30 | 63 | **63** | 101 |
| [[Spiky Shield]] | 4 | 30 | 63 | **63** | 101 |
| [[Thief Dagger]] | 4 | 30 | 63 | **63** | 101 |
| [[Crowbar]] | 4 | 28 | 59 | **59** | 94 |
| [[Awl]] | 4 | 25 | 53 | **52** | 84 |
| [[Circular Saw]] | 4 | 25 | 53 | **52** | 84 |
| [[Claw]] | 4 | 25 | 53 | **52** | 84 |
| [[Knife]] | 4 | 25 | 53 | **52** | 84 |
| [[Pruner]] | 4 | 25 | 53 | **52** | 84 |
| [[Shredder]] | 4 | 25 | 53 | **52** | 84 |
| [[Spoon]] | 4 | 25 | 53 | **52** | 84 |
| [[Wrench]] | 4 | 24 | 51 | **50** | 81 |
| [[Whip]] | 4 | 21 | 45 | **44** | 71 |
| [[Chainsaw]] | 4 | 20 | 42 | **42** | 67 |
| [[Fireball]] | 4 | 20 | 42 | **42** | 67 |
| [[Ghost Flint]] | 4 | 20 | 42 | **42** | 67 |
| [[Harpoon Gun]] | 4 | 20 | 42 | **42** | 67 |
| [[Javelin]] | 4 | 20 | 42 | **42** | 67 |
| [[Scissors]] | 4 | 20 | 42 | **42** | 67 |
| [[Screwdriver]] | 4 | 20 | 42 | **42** | 67 |
| [[Slingshot]] | 4 | 20 | 42 | **42** | 67 |
| [[Carbon Bow]] | 4 | 18 | 38 | **38** | 61 |
| [[Crossbow]] | 4 | 18 | 38 | **38** | 61 |
| [[Lute]] | 4 | 16 | 34 | **34** | 54 |
| [[Flute]] | 4 | 15 | 32 | **32** | 51 |
| [[Lightning Shiv]] | 4 | 15 | 32 | **32** | 51 |
| [[Sharp Tooth]] | 4 | 15 | 32 | **32** | 51 |
| [[Shuriken]] | 4 | 15 | 32 | **32** | 51 |
| [[Sickle]] | 4 | 15 | 32 | **32** | 51 |
| [[Taser]] | 4 | 14 | 30 | **30** | 47 |
| [[Molotov]] | 4 | 12 | 26 | **25** | 41 |
| [[Stick]] | 4 | 12 | 26 | **25** | 41 |
| [[Blowgun]] | 4 | 11 | 24 | **23** | 37 |
| [[Combat Shotgun]] | 4 | 10 | 21 | **21** | 34 |
| [[Drill]] | 4 | 10 | 21 | **21** | 34 |
| [[Gatling Laser]] | 4 | 10 | 21 | **21** | 34 |
| [[Potato Thrower]] | 4 | 10 | 21 | **21** | 34 |
| [[Double Barrel Shotgun]] | 4 | 9 | 19 | **19** | 31 |
| [[Smg]] | 4 | 8 | 17 | **17** | 27 |
| [[Machinegun]] | 4 | 6 | 13 | **13** | 21 |
| [[Pan Flute]] | 4 | 6 | 13 | **13** | 21 |
| [[Minigun]] | 4 | 5 | 11 | **11** | 17 |
| [[Chain Gun]] | 4 | 2 | 5 | **5** | 7 |
| [[Flamethrower]] | 4 | 1 | 3 | **3** | 4 |
| [[Hand]] | 4 | 1 | 3 | **3** | 4 |
| [[Torch]] | 4 | 1 | 3 | **3** | 4 |
| [[Wand]] | 4 | 1 | 3 | **3** | 4 |
