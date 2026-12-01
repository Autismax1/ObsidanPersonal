---
tags:
  - btd6/tower
  - btd6/tower/support
category: "Support"
cost: 250
cost_hard: 270
range: 20
damage: 1
pierce: 4
cooldown: 1.4
camo: false
cant_damage:
  - Lead
  - Purple
path_1:
  - Piranha
  - Barracuda
  - Great White
  - Orca
  - Megalodon
path_2:
  - Microraptor
  - Adasaurus
  - Velociraptor
  - Tyrannosaurus Rex
  - Giganotosaurus
path_3:
  - Gyrfalcon
  - Horned Owl
  - Golden Eagle
  - Giant Condor
  - Pouākai
paragon: ""
---

# Beast Handler

[[Bloons TD 6]] › [[Towers]] · **Support** · game data v57.4

> [!summary] At a glance
> *Trains land, water or air beasts. Multiple Beast Handlers can have their own beasts, or combine efforts to train a single beast with greater beast power.*
> **Cost** **$250** · E $215 · H $270 · I $300 ([[Costs and XP|difficulty prices]])
> **Placed on** land · **Range** 20 · **Damage** 1 · **Pierce** 4 · **Cooldown** 1.4s · **Camo** ✗ · **Can't damage** Lead, Purple ([[Damage and Immunities|types]])

%% col-start %%
%% col-break:50,b:blue-soft,sb:1,bc:blue %%
**Base stats** (0-0-0)
- **Tower** range 20
- **SyncTargetPriorityWithSubTowers** target Type Must Exist yes
- **Attack** camo ✗ · attack Through Walls yes
  - **Weapon** cooldown 1.4s
    - **Projectile** max pierce 1 · pierce 1
        - **Projectile (Splash)** pierce 4
          - **Lifetime** lasts 0.4s
          - **Damage** damage 1 · can't damage Lead, Purple
- **Attack (PetSpawnerAttackPiranha)** camo ✓ · range 60 · attack Through Walls yes
  - **RandomPosition** min Distance 4 · max Distance 60 · target Radius 4 · point Distance 4 · dont Use Tower Position yes · area Type Water · use Inverted yes · ideal Distance Within Track 24
- **Attack (PetSpawnerAttackMicroraptor)** camo ✓ · range 60 · attack Through Walls yes
  - **RandomPosition** min Distance 4 · max Distance 60 · target Radius 4 · point Distance 4 · dont Use Tower Position yes · area Type Land · use Inverted yes · ideal Distance Within Track 14
- **Attack (PetSpawnerAttackGyrfalcon)** camo ✓ · range 60 · attack Through Walls yes
%% col-break:50,b:green-soft,sb:1,bc:green %%
**Upgrades** (Medium price, cumulative incl. tower)
- **Path 1** Piranha $160 → Barracuda $810 → Great White $2,010 → Orca $12,500 → Megalodon $45,000
  total for 500: $60,730
- **Path 2** Microraptor $175 → Adasaurus $830 → Velociraptor $2,065 → Tyrannosaurus Rex $9,500 → Giganotosaurus $60,000
  total for 050: $72,820
- **Path 3** Gyrfalcon $190 → Horned Owl $860 → Golden Eagle $2,120 → Giant Condor $9,000 → Pouākai $30,000
  total for 005: $42,420
%% col-end %%

Stats below are each tier on its own path (crosspaths change them further; the game shows those). Values: range in game units, cooldown in seconds between attacks, speed in units/s. Read [[Reading Stat Blocks]] for the terms.

## Path 1

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 1 · Piranha**
**$160** · E $135 · H $170 · I $190
Total $410 · XP to unlock 250
*Command a small but feisty little fish to leap from the water at the Bloons.*
%% col-break:68 %%
**Changes** (100)
- **Tower**: range 20 → range 60
- **Attack (PetSpawnerAttackPiranha)**: ~~range 60~~
- **Attack (PetSpawnerAttackMicroraptor)**: ~~range 60~~
- **Attack (PetSpawnerAttackGyrfalcon)**: ~~range 60~~
- removed **Attack › Weapon**
- removed **Attack › Weapon › Projectile**
- removed **Attack › Weapon › Projectile › On hit › Projectile (Splash)**
- removed **Attack › Weapon › Projectile › On hit › Projectile (Splash) › Lifetime**
- removed **Attack › Weapon › Projectile › On hit › Projectile (Splash) › Damage**
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 2 · Barracuda**
**$810** · E $690 · H $875 · I $970
Total $1,220 · XP to unlock 500
*The Barracuda slaps Bloons backwards and pops multiple layers with their razor sharp teeth.*
%% col-break:68 %%
**Changes** (200)
- **Attack (PetSpawnerAttackPiranha) › RandomPosition**: ideal Distance Within Track 24 → ideal Distance Within Track 28
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 3 · Great White**
**$2,010** · E $1,710 · H $2,170 · I $2,410
Total $3,230 · XP to unlock 1,000
*The Great White will crush Bloons, including Lead Bloons in its jaws, dragging them back to the water if needed. At max Beast Power the Great White can drag down MOABs.*
%% col-break:68 %%
**Changes** (300)
- **Attack (PetSpawnerAttackPiranha) › RandomPosition**: ideal Distance Within Track 28 → ideal Distance Within Track 32

> [!abstract]- Full stats at 300
> - **Tower** range 60
> - **SyncTargetPriorityWithSubTowers** target Type Must Exist yes
> - **Attack** camo ✗ · attack Through Walls yes
> - **Attack (PetSpawnerAttackPiranha)** camo ✓ · attack Through Walls yes
>   - **RandomPosition** min Distance 4 · max Distance 60 · target Radius 4 · point Distance 4 · dont Use Tower Position yes · area Type Water · use Inverted yes · ideal Distance Within Track 32
> - **Attack (PetSpawnerAttackMicroraptor)** camo ✓ · attack Through Walls yes
>   - **RandomPosition** min Distance 4 · max Distance 60 · target Radius 4 · point Distance 4 · dont Use Tower Position yes · area Type Land · use Inverted yes · ideal Distance Within Track 14
> - **Attack (PetSpawnerAttackGyrfalcon)** camo ✓ · attack Through Walls yes
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 4 · Orca**
**$12,500** · E $10,625 · H $13,500 · I $15,000
Total $15,730 · XP to unlock 4,250
*The mighty Orca's huge mouth can grab and drag all but the very largest Bloons into the depths. At max Beast Power the Orca can drag down ZOMGs.*
%% col-break:68 %%
**Changes** (400)
- **Attack (PetSpawnerAttackPiranha) › RandomPosition**: ideal Distance Within Track 32 → ideal Distance Within Track 40

> [!abstract]- Full stats at 400
> - **Tower** range 60
> - **SyncTargetPriorityWithSubTowers** target Type Must Exist yes
> - **Attack** camo ✗ · attack Through Walls yes
> - **Attack (PetSpawnerAttackPiranha)** camo ✓ · attack Through Walls yes
>   - **RandomPosition** min Distance 4 · max Distance 60 · target Radius 4 · point Distance 4 · dont Use Tower Position yes · area Type Water · use Inverted yes · ideal Distance Within Track 40
> - **Attack (PetSpawnerAttackMicroraptor)** camo ✓ · attack Through Walls yes
>   - **RandomPosition** min Distance 4 · max Distance 60 · target Radius 4 · point Distance 4 · dont Use Tower Position yes · area Type Land · use Inverted yes · ideal Distance Within Track 14
> - **Attack (PetSpawnerAttackGyrfalcon)** camo ✓ · attack Through Walls yes
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 5 · Megalodon**
**$45,000** · E $38,250 · H $48,600 · I $54,000
Total $60,730 · XP to unlock 100,000
*A truly colossal shark with a taste for Bloon. Requires 3 additional Orca Handlers to control.*
%% col-break:68 %%
**Changes** (500)
- **Attack (PetSpawnerAttackPiranha) › RandomPosition**: ideal Distance Within Track 40 → ideal Distance Within Track 48

> [!abstract]- Full stats at 500
> - **Tower** range 60
> - **SyncTargetPriorityWithSubTowers** target Type Must Exist yes
> - **Attack** camo ✗ · attack Through Walls yes
> - **Attack (PetSpawnerAttackPiranha)** camo ✓ · attack Through Walls yes
>   - **RandomPosition** min Distance 4 · max Distance 60 · target Radius 4 · point Distance 4 · dont Use Tower Position yes · area Type Water · use Inverted yes · ideal Distance Within Track 48
> - **Attack (PetSpawnerAttackMicroraptor)** camo ✓ · attack Through Walls yes
>   - **RandomPosition** min Distance 4 · max Distance 60 · target Radius 4 · point Distance 4 · dont Use Tower Position yes · area Type Land · use Inverted yes · ideal Distance Within Track 14
> - **Attack (PetSpawnerAttackGyrfalcon)** camo ✓ · attack Through Walls yes
%% col-end %%

## Path 2

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 1 · Microraptor**
**$175** · E $150 · H $190 · I $210
Total $425 · XP to unlock 250
*Command a sharp clawed little dinosaur.*
%% col-break:68 %%
**Changes** (010)
- **Tower**: range 20 → range 60
- **Attack (PetSpawnerAttackPiranha)**: ~~range 60~~
- **Attack (PetSpawnerAttackMicroraptor)**: ~~range 60~~
- **Attack (PetSpawnerAttackGyrfalcon)**: ~~range 60~~
- removed **Attack › Weapon**
- removed **Attack › Weapon › Projectile**
- removed **Attack › Weapon › Projectile › On hit › Projectile (Splash)**
- removed **Attack › Weapon › Projectile › On hit › Projectile (Splash) › Lifetime**
- removed **Attack › Weapon › Projectile › On hit › Projectile (Splash) › Damage**
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 2 · Adasaurus**
**$830** · E $705 · H $895 · I $995
Total $1,255 · XP to unlock 500
*The sharp teeth of the Adasaurus deal high short range damage that can tear through Lead.*
%% col-break:68 %%
**Changes** (020)
- no stat change in the model (effect is a crosspath or visual)
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 3 · Velociraptor**
**$2,065** · E $1,755 · H $2,230 · I $2,475
Total $3,320 · XP to unlock 1,000
*Velociraptor viciously slashes and chomps, dealing more damage to stunned Bloons.*
%% col-break:68 %%
**Changes** (030)
- **Attack (PetSpawnerAttackMicroraptor) › RandomPosition**: ideal Distance Within Track 14 → ideal Distance Within Track 16.8

> [!abstract]- Full stats at 030
> - **Tower** range 60
> - **SyncTargetPriorityWithSubTowers** target Type Must Exist yes
> - **Attack** camo ✗ · attack Through Walls yes
> - **Attack (PetSpawnerAttackPiranha)** camo ✓ · attack Through Walls yes
>   - **RandomPosition** min Distance 4 · max Distance 60 · target Radius 4 · point Distance 4 · dont Use Tower Position yes · area Type Water · use Inverted yes · ideal Distance Within Track 24
> - **Attack (PetSpawnerAttackMicroraptor)** camo ✓ · attack Through Walls yes
>   - **RandomPosition** min Distance 4 · max Distance 60 · target Radius 4 · point Distance 4 · dont Use Tower Position yes · area Type Land · use Inverted yes · ideal Distance Within Track 16.8
> - **Attack (PetSpawnerAttackGyrfalcon)** camo ✓ · attack Through Walls yes
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 4 · Tyrannosaurus Rex**
**$9,500** · E $8,075 · H $10,260 · I $11,400
Total $12,820 · XP to unlock 5,000
*The Tyrannosaurus Rex's huge jaw and sharp teeth deal a ton of damage with each bite. T Rex Stomp ability: Stuns up to ZOMG Bloons in a wide area.*
%% col-break:68 %%
**Changes** (040)
- **Attack (PetSpawnerAttackMicroraptor) › RandomPosition**: ideal Distance Within Track 16.8 → ideal Distance Within Track 21

> [!abstract]- Full stats at 040
> - **Tower** range 60
> - **SyncTargetPriorityWithSubTowers** target Type Must Exist yes
> - **Attack** camo ✗ · attack Through Walls yes
> - **Attack (PetSpawnerAttackPiranha)** camo ✓ · attack Through Walls yes
>   - **RandomPosition** min Distance 4 · max Distance 60 · target Radius 4 · point Distance 4 · dont Use Tower Position yes · area Type Water · use Inverted yes · ideal Distance Within Track 24
> - **Attack (PetSpawnerAttackMicroraptor)** camo ✓ · attack Through Walls yes
>   - **RandomPosition** min Distance 4 · max Distance 60 · target Radius 4 · point Distance 4 · dont Use Tower Position yes · area Type Land · use Inverted yes · ideal Distance Within Track 21
> - **Attack (PetSpawnerAttackGyrfalcon)** camo ✓ · attack Through Walls yes
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 5 · Giganotosaurus**
**$60,000** · E $51,000 · H $64,800 · I $72,000
Total $72,820 · XP to unlock 90,000
*The biggest and most fierce dinosaur of them all, Giganotosaurus can shred almost any Bloon instantly and with ease. Stomp ability hits the whole map and lasts longer. Requires 3 additional Tyrannosaurus Handlers to control.*
%% col-break:68 %%
**Changes** (050)
- **Attack (PetSpawnerAttackMicroraptor) › RandomPosition**: ideal Distance Within Track 21 → ideal Distance Within Track 35

> [!abstract]- Full stats at 050
> - **Tower** range 60
> - **SyncTargetPriorityWithSubTowers** target Type Must Exist yes
> - **Attack** camo ✗ · attack Through Walls yes
> - **Attack (PetSpawnerAttackPiranha)** camo ✓ · attack Through Walls yes
>   - **RandomPosition** min Distance 4 · max Distance 60 · target Radius 4 · point Distance 4 · dont Use Tower Position yes · area Type Water · use Inverted yes · ideal Distance Within Track 24
> - **Attack (PetSpawnerAttackMicroraptor)** camo ✓ · attack Through Walls yes
>   - **RandomPosition** min Distance 4 · max Distance 60 · target Radius 4 · point Distance 4 · dont Use Tower Position yes · area Type Land · use Inverted yes · ideal Distance Within Track 35
> - **Attack (PetSpawnerAttackGyrfalcon)** camo ✓ · attack Through Walls yes
%% col-end %%

## Path 3

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 1 · Gyrfalcon**
**$190** · E $160 · H $205 · I $225
Total $440 · XP to unlock 250
*Command a noble little bird of prey that can grab and move Bloons to the drop-off target. Bloons up-track of the target get scratched.*
%% col-break:68 %%
**Changes** (001)
- **Tower**: range 20 → range 60
- **Attack (PetSpawnerAttackPiranha)**: ~~range 60~~
- **Attack (PetSpawnerAttackMicroraptor)**: ~~range 60~~
- **Attack (PetSpawnerAttackGyrfalcon)**: ~~range 60~~
- removed **Attack › Weapon**
- removed **Attack › Weapon › Projectile**
- removed **Attack › Weapon › Projectile › On hit › Projectile (Splash)**
- removed **Attack › Weapon › Projectile › On hit › Projectile (Splash) › Lifetime**
- removed **Attack › Weapon › Projectile › On hit › Projectile (Splash) › Damage**
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 2 · Horned Owl**
**$860** · E $730 · H $930 · I $1,030
Total $1,300 · XP to unlock 550
*The Horned Owl is strong enough to grab Ceramic Bloons, and has keen eyes that can detect Camo Bloons.*
%% col-break:68 %%
**Changes** (002)
- **Attack**: camo ✗ → camo ✓
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 3 · Golden Eagle**
**$2,120** · E $1,805 · H $2,290 · I $2,545
Total $3,420 · XP to unlock 1,000
*The Golden Eagle's huge talons make it an expert at grabbing large numbers of Bloons at once. At max Beast Power the Golden Eagle can grab lowest tiers of MOAB.*
%% col-break:68 %%
**Changes** (003)
- no stat change in the model (effect is a crosspath or visual)

> [!abstract]- Full stats at 003
> - **Tower** range 60
> - **SyncTargetPriorityWithSubTowers** target Type Must Exist yes
> - **Attack** camo ✓ · attack Through Walls yes
> - **Attack (PetSpawnerAttackPiranha)** camo ✓ · attack Through Walls yes
>   - **RandomPosition** min Distance 4 · max Distance 60 · target Radius 4 · point Distance 4 · dont Use Tower Position yes · area Type Water · use Inverted yes · ideal Distance Within Track 24
> - **Attack (PetSpawnerAttackMicroraptor)** camo ✓ · attack Through Walls yes
>   - **RandomPosition** min Distance 4 · max Distance 60 · target Radius 4 · point Distance 4 · dont Use Tower Position yes · area Type Land · use Inverted yes · ideal Distance Within Track 14
> - **Attack (PetSpawnerAttackGyrfalcon)** camo ✓ · attack Through Walls yes
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 4 · Giant Condor**
**$9,000** · E $7,650 · H $9,720 · I $10,800
Total $12,420 · XP to unlock 5,500
*The huge talons of the fearsome Giant Condor can pick up smaller MOAB-Class Bloons.*
%% col-break:68 %%
**Changes** (004)
- no stat change in the model (effect is a crosspath or visual)

> [!abstract]- Full stats at 004
> - **Tower** range 60
> - **SyncTargetPriorityWithSubTowers** target Type Must Exist yes
> - **Attack** camo ✓ · attack Through Walls yes
> - **Attack (PetSpawnerAttackPiranha)** camo ✓ · attack Through Walls yes
>   - **RandomPosition** min Distance 4 · max Distance 60 · target Radius 4 · point Distance 4 · dont Use Tower Position yes · area Type Water · use Inverted yes · ideal Distance Within Track 24
> - **Attack (PetSpawnerAttackMicroraptor)** camo ✓ · attack Through Walls yes
>   - **RandomPosition** min Distance 4 · max Distance 60 · target Radius 4 · point Distance 4 · dont Use Tower Position yes · area Type Land · use Inverted yes · ideal Distance Within Track 14
> - **Attack (PetSpawnerAttackGyrfalcon)** camo ✓ · attack Through Walls yes
%% col-end %%

%% col-start %%
%% col-break:32,b:blue-soft,sb:1,bc:blue %%
**Tier 5 · Pouākai**
**$30,000** · E $25,500 · H $32,400 · I $36,000
Total $42,420 · XP to unlock 110,000
*The legendary Pouākai: a bird so large that it can pick up, carry off and destroy almost any number of Bloons of almost any size. Requires 3 additional Condor Handlers to control.*
%% col-break:68 %%
**Changes** (005)
- no stat change in the model (effect is a crosspath or visual)

> [!abstract]- Full stats at 005
> - **Tower** range 60
> - **SyncTargetPriorityWithSubTowers** target Type Must Exist yes
> - **Attack** camo ✓ · attack Through Walls yes
> - **Attack (PetSpawnerAttackPiranha)** camo ✓ · attack Through Walls yes
>   - **RandomPosition** min Distance 4 · max Distance 60 · target Radius 4 · point Distance 4 · dont Use Tower Position yes · area Type Water · use Inverted yes · ideal Distance Within Track 24
> - **Attack (PetSpawnerAttackMicroraptor)** camo ✓ · attack Through Walls yes
>   - **RandomPosition** min Distance 4 · max Distance 60 · target Radius 4 · point Distance 4 · dont Use Tower Position yes · area Type Land · use Inverted yes · ideal Distance Within Track 14
> - **Attack (PetSpawnerAttackGyrfalcon)** camo ✓ · attack Through Walls yes
%% col-end %%
