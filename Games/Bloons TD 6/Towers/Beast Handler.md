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

%% col-start %%
%% col-break:78 %%
> [!summary] At a glance
> *Trains land, water or air beasts. Multiple Beast Handlers can have their own beasts, or combine efforts to train a single beast with greater beast power.*
> **Cost** **$250** · E $215 · H $270 · I $300 ([[Costs and XP|difficulty prices]])
> **Placed on** land · **Range** 20 · **Damage** 1 · **Pierce** 4 · **Cooldown** 1.4s · **Camo** ✗ · **Can't damage** Lead, Purple ([[Damage and Immunities|types]])
%% col-break:22 %%
![[BTD6 Beast Handler.png|180]]
%% col-end %%

## What it can pop

Own damage only, cheapest upgrade states that do it (crosspaths included). Help from other towers is listed in [[Damage and Immunities]]; it works on any tower in range unless the line says otherwise.

| | Default | Own upgrades | Help from others |
|---|---|---|---|
| **Lead** | ✗ | 0-0-1 Gyrfalcon · 0-1-0 Microraptor | [[Damage and Immunities#Help with Lead\|8 effects]] |
| **Black** | ✓ | — | [[Damage and Immunities#Help with Black\|5 effects]] |
| **White** | ✓ | — | [[Damage and Immunities#Help with White\|5 effects]] |
| **Purple** | ✗ | 0-0-1 Gyrfalcon · 0-1-0 Microraptor · 1-0-0 Piranha | [[Damage and Immunities#Help with Purple\|5 effects]] |
| **Camo** | ✗ | 0-0-1 Gyrfalcon | [[Damage and Immunities#Help with Camo\|16 effects]] |

## Stats by tier

Main attack only; open a tier card below for everything. Cost is Medium, total includes the tower. Terms: [[Reading Stat Blocks]].

| Tier | Upgrade | Cost | Total | Damage | Pierce | Cooldown (s) | Range | Camo | Can't damage |
|---|---|---|---|---|---|---|---|---|---|
| 0-0-0 | base | $250 | $250 | 1 | 4 | 1.4 | 20 | ✗ | Lead, Purple |
| **1-0-0** | Piranha | $160 | $410 | — | — | — | 60 | ✗ | — |
| **2-0-0** | Barracuda | $810 | $1,220 | — | — | — | 60 | ✗ | — |
| **3-0-0** | Great White | $2,010 | $3,230 | — | — | — | 60 | ✗ | — |
| **4-0-0** | Orca | $12,500 | $15,730 | — | — | — | 60 | ✗ | — |
| **5-0-0** | Megalodon | $45,000 | $60,730 | — | — | — | 60 | ✗ | — |
| **0-1-0** | Microraptor | $175 | $425 | — | — | — | 60 | ✗ | — |
| **0-2-0** | Adasaurus | $830 | $1,255 | — | — | — | 60 | ✗ | — |
| **0-3-0** | Velociraptor | $2,065 | $3,320 | — | — | — | 60 | ✗ | — |
| **0-4-0** | Tyrannosaurus Rex | $9,500 | $12,820 | — | — | — | 60 | ✗ | — |
| **0-5-0** | Giganotosaurus | $60,000 | $72,820 | — | — | — | 60 | ✗ | — |
| **0-0-1** | Gyrfalcon | $190 | $440 | — | — | — | 60 | ✗ | — |
| **0-0-2** | Horned Owl | $860 | $1,300 | — | — | — | 60 | ✓ | — |
| **0-0-3** | Golden Eagle | $2,120 | $3,420 | — | — | — | 60 | ✓ | — |
| **0-0-4** | Giant Condor | $9,000 | $12,420 | — | — | — | 60 | ✓ | — |
| **0-0-5** | Pouākai | $30,000 | $42,420 | — | — | — | 60 | ✓ | — |

## Upgrades

%% col-start %%
%% col-break:33,b:blue-soft,sb:1,bc:blue %%
**Path 1**

> [!info]- 1 · Piranha · $160
> ![[BTD6 Beast Handler 1-0-0.png|100]]
> *Command a small but feisty little fish to leap from the water at the Bloons.*
> E $135 · H $170 · I $190 · XP 250 · total $410
>
> **Changes**
> - range +40 (20→60)
> - new Tower (Piranha): tower Piranha
> - new Attack (PetSpawnerAttackPiranha): camo ✓ · range 60 · attack Through Walls yes
> - new RandomPosition: min Distance 4 · max Distance 60 · target Radius 4 · point Distance 4 · dont Use Tower Position yes · area Type Water · use Inverted yes · ideal Distance Within Track 24
> - BeastHandlerPet: enable Contribution yes
> - ~~range 60~~
> - loses Weapon
> - loses Projectile
> - loses Projectile (Splash)
> - loses Lifetime
> - loses Damage
>
> > [!abstract]- Full stats 1-0-0
> > - **Tower** range 60
> > - **SyncTargetPriorityWithSubTowers** target Type Must Exist yes
> > - **BeastHandlerLeash** move Animation State 1 · rotate To Leashed Tower yes · contribution Dot Offset 10 · contribution Dot Spacing 6 · contribution Dot Speed 15
> >   - **Tower (Piranha)** tower Piranha
> >   - **Attack (PetSpawnerAttackPiranha)** camo ✓ · range 60 · attack Through Walls yes
> >     - **RandomPosition** min Distance 4 · max Distance 60 · target Radius 4 · point Distance 4 · dont Use Tower Position yes · area Type Water · use Inverted yes · ideal Distance Within Track 24
> >   - **BeastHandlerPet** can Move yes · base Power 1 · max Power 1 · enable Contribution yes · cooldown Scale Range 0.4 · pierce Range 6 · damage Range 1 · generic Icon IngameUi[BhTargetIconBird] · path 2 · rotate When Moved yes · speed Range Gyrfalcon 40
> > - **Attack** camo ✗ · attack Through Walls yes
> > - **Attack (PetSpawnerAttackPiranha)** camo ✓ · attack Through Walls yes
> >   - **RandomPosition** min Distance 4 · max Distance 60 · target Radius 4 · point Distance 4 · dont Use Tower Position yes · area Type Water · use Inverted yes · ideal Distance Within Track 24
> > - **Attack (PetSpawnerAttackMicroraptor)** camo ✓ · attack Through Walls yes
> >   - **RandomPosition** min Distance 4 · max Distance 60 · target Radius 4 · point Distance 4 · dont Use Tower Position yes · area Type Land · use Inverted yes · ideal Distance Within Track 14
> > - **Attack (PetSpawnerAttackGyrfalcon)** camo ✓ · attack Through Walls yes

> [!info]- 2 · Barracuda · $810
> ![[BTD6 Beast Handler 2-0-0.png|100]]
> *The Barracuda slaps Bloons backwards and pops multiple layers with their razor sharp teeth.*
> E $690 · H $875 · I $970 · XP 500 · total $1,220
>
> **Changes**
> - RandomPosition: ideal Distance Within Track +4 (24→28)
>
> > [!abstract]- Full stats 2-0-0
> > - **Tower** range 60
> > - **BeastHandlerLeash** move Animation State 1 · rotate To Leashed Tower yes · contribution Dot Offset 10 · contribution Dot Spacing 6 · contribution Dot Speed 15
> >   - **Tower (Piranha)** tower Piranha
> >   - **Attack (PetSpawnerAttackPiranha)** camo ✓ · range 60 · attack Through Walls yes
> >     - **RandomPosition** min Distance 4 · max Distance 60 · target Radius 4 · point Distance 4 · dont Use Tower Position yes · area Type Water · use Inverted yes · ideal Distance Within Track 28
> >   - **BeastHandlerPet** can Move yes · base Power 1 · max Power 1 · enable Contribution yes · cooldown Scale Range 0.4 · pierce Range 6 · damage Range 1 · generic Icon IngameUi[BhTargetIconBird] · path 2 · rotate When Moved yes · speed Range Gyrfalcon 40
> > - **SyncTargetPriorityWithSubTowers** target Type Must Exist yes
> > - **Attack** camo ✗ · attack Through Walls yes
> > - **Attack (PetSpawnerAttackPiranha)** camo ✓ · attack Through Walls yes
> >   - **RandomPosition** min Distance 4 · max Distance 60 · target Radius 4 · point Distance 4 · dont Use Tower Position yes · area Type Water · use Inverted yes · ideal Distance Within Track 28
> > - **Attack (PetSpawnerAttackMicroraptor)** camo ✓ · attack Through Walls yes
> >   - **RandomPosition** min Distance 4 · max Distance 60 · target Radius 4 · point Distance 4 · dont Use Tower Position yes · area Type Land · use Inverted yes · ideal Distance Within Track 14
> > - **Attack (PetSpawnerAttackGyrfalcon)** camo ✓ · attack Through Walls yes

> [!info]- 3 · Great White · $2,010
> ![[BTD6 Beast Handler 3-0-0.png|100]]
> *The Great White will crush Bloons, including Lead Bloons in its jaws, dragging them back to the water if needed. At max Beast Power the Great White can drag down MOABs.*
> E $1,710 · H $2,170 · I $2,410 · XP 1,000 · total $3,230
>
> **Changes**
> - RandomPosition: ideal Distance Within Track +4 (28→32)
> - BeastHandlerPet: thrash Knockback Lifetime Range 0.2
>
> > [!abstract]- Full stats 3-0-0
> > - **Tower** range 60
> > - **BeastHandlerLeash** move Animation State 1 · rotate To Leashed Tower yes · contribution Dot Offset 10 · contribution Dot Spacing 6 · contribution Dot Speed 15
> >   - **Tower (Piranha)** tower Piranha
> >   - **Attack (PetSpawnerAttackPiranha)** camo ✓ · range 60 · attack Through Walls yes
> >     - **RandomPosition** min Distance 4 · max Distance 60 · target Radius 4 · point Distance 4 · dont Use Tower Position yes · area Type Water · use Inverted yes · ideal Distance Within Track 32
> >   - **BeastHandlerPet** can Move yes · base Power 1 · max Power 1 · enable Contribution yes · cooldown Scale Range 0.4 · pierce Range 6 · damage Range 1 · thrash Knockback Lifetime Range 0.2 · generic Icon IngameUi[BhTargetIconBird] · path 2 · rotate When Moved yes · speed Range Gyrfalcon 40
> > - **SyncTargetPriorityWithSubTowers** target Type Must Exist yes
> > - **Attack** camo ✗ · attack Through Walls yes
> > - **Attack (PetSpawnerAttackPiranha)** camo ✓ · attack Through Walls yes
> >   - **RandomPosition** min Distance 4 · max Distance 60 · target Radius 4 · point Distance 4 · dont Use Tower Position yes · area Type Water · use Inverted yes · ideal Distance Within Track 32
> > - **Attack (PetSpawnerAttackMicroraptor)** camo ✓ · attack Through Walls yes
> >   - **RandomPosition** min Distance 4 · max Distance 60 · target Radius 4 · point Distance 4 · dont Use Tower Position yes · area Type Land · use Inverted yes · ideal Distance Within Track 14
> > - **Attack (PetSpawnerAttackGyrfalcon)** camo ✓ · attack Through Walls yes

> [!info]- 4 · Orca · $12,500
> ![[BTD6 Beast Handler 4-0-0.png|100]]
> *The mighty Orca's huge mouth can grab and drag all but the very largest Bloons into the depths. At max Beast Power the Orca can drag down ZOMGs.*
> E $10,625 · H $13,500 · I $15,000 · XP 4,250 · total $15,730
>
> **Changes**
> - RandomPosition: ideal Distance Within Track +8 (32→40)
> - BeastHandlerPet: required Count 3
> - BeastHandlerPet: thrash Knockback Lifetime Range +0.1 (0.2→0.3)
>
> > [!abstract]- Full stats 4-0-0
> > - **Tower** range 60
> > - **BeastHandlerLeash** move Animation State 1 · rotate To Leashed Tower yes · contribution Dot Offset 10 · contribution Dot Spacing 6 · contribution Dot Speed 15
> >   - **Tower (Piranha)** tower Piranha
> >   - **Attack (PetSpawnerAttackPiranha)** camo ✓ · range 60 · attack Through Walls yes
> >     - **RandomPosition** min Distance 4 · max Distance 60 · target Radius 4 · point Distance 4 · dont Use Tower Position yes · area Type Water · use Inverted yes · ideal Distance Within Track 40
> >   - **BeastHandlerPet** required Count 3 · can Move yes · base Power 1 · max Power 1 · enable Contribution yes · cooldown Scale Range 0.4 · pierce Range 6 · damage Range 1 · thrash Knockback Lifetime Range 0.3 · generic Icon IngameUi[BhTargetIconBird] · path 2 · rotate When Moved yes · speed Range Gyrfalcon 40
> > - **SyncTargetPriorityWithSubTowers** target Type Must Exist yes
> > - **Attack** camo ✗ · attack Through Walls yes
> > - **Attack (PetSpawnerAttackPiranha)** camo ✓ · attack Through Walls yes
> >   - **RandomPosition** min Distance 4 · max Distance 60 · target Radius 4 · point Distance 4 · dont Use Tower Position yes · area Type Water · use Inverted yes · ideal Distance Within Track 40
> > - **Attack (PetSpawnerAttackMicroraptor)** camo ✓ · attack Through Walls yes
> >   - **RandomPosition** min Distance 4 · max Distance 60 · target Radius 4 · point Distance 4 · dont Use Tower Position yes · area Type Land · use Inverted yes · ideal Distance Within Track 14
> > - **Attack (PetSpawnerAttackGyrfalcon)** camo ✓ · attack Through Walls yes

> [!info]- 5 · Megalodon · $45,000
> ![[BTD6 Beast Handler 5-0-0.png|100]]
> *A truly colossal shark with a taste for Bloon. Requires 3 additional Orca Handlers to control.*
> E $38,250 · H $48,600 · I $54,000 · XP 100,000 · total $60,730
>
> **Changes**
> - RandomPosition: ideal Distance Within Track +8 (40→48)
>
> > [!abstract]- Full stats 5-0-0
> > - **Tower** range 60
> > - **BeastHandlerLeash** move Animation State 1 · rotate To Leashed Tower yes · contribution Dot Offset 10 · contribution Dot Spacing 6 · contribution Dot Speed 15
> >   - **Tower (Piranha)** tower Piranha
> >   - **Attack (PetSpawnerAttackPiranha)** camo ✓ · range 60 · attack Through Walls yes
> >     - **RandomPosition** min Distance 4 · max Distance 60 · target Radius 4 · point Distance 4 · dont Use Tower Position yes · area Type Water · use Inverted yes · ideal Distance Within Track 48
> >   - **BeastHandlerPet** required Count 3 · can Move yes · base Power 1 · max Power 1 · enable Contribution yes · cooldown Scale Range 0.4 · pierce Range 6 · damage Range 1 · thrash Knockback Lifetime Range 0.3 · generic Icon IngameUi[BhTargetIconBird] · path 2 · rotate When Moved yes · speed Range Gyrfalcon 40
> > - **SyncTargetPriorityWithSubTowers** target Type Must Exist yes
> > - **Attack** camo ✗ · attack Through Walls yes
> > - **Attack (PetSpawnerAttackPiranha)** camo ✓ · attack Through Walls yes
> >   - **RandomPosition** min Distance 4 · max Distance 60 · target Radius 4 · point Distance 4 · dont Use Tower Position yes · area Type Water · use Inverted yes · ideal Distance Within Track 48
> > - **Attack (PetSpawnerAttackMicroraptor)** camo ✓ · attack Through Walls yes
> >   - **RandomPosition** min Distance 4 · max Distance 60 · target Radius 4 · point Distance 4 · dont Use Tower Position yes · area Type Land · use Inverted yes · ideal Distance Within Track 14
> > - **Attack (PetSpawnerAttackGyrfalcon)** camo ✓ · attack Through Walls yes

%% col-break:33,b:blue-soft,sb:1,bc:blue %%
**Path 2**

> [!info]- 1 · Microraptor · $175
> ![[BTD6 Beast Handler 0-1-0.png|100]]
> *Command a sharp clawed little dinosaur.*
> E $150 · H $190 · I $210 · XP 250 · total $425
>
> **Changes**
> - range +40 (20→60)
> - new Tower (Microraptor): tower Microraptor
> - new Attack (PetSpawnerAttackMicroraptor): camo ✓ · range 60 · attack Through Walls yes
> - new RandomPosition: min Distance 4 · max Distance 60 · target Radius 4 · point Distance 4 · dont Use Tower Position yes · area Type Land · use Inverted yes · ideal Distance Within Track 14
> - BeastHandlerPet: enable Contribution yes
> - ~~range 60~~
> - loses Weapon
> - loses Projectile
> - loses Projectile (Splash)
> - loses Lifetime
> - loses Damage
>
> > [!abstract]- Full stats 0-1-0
> > - **Tower** range 60
> > - **SyncTargetPriorityWithSubTowers** target Type Must Exist yes
> > - **BeastHandlerLeash** move Animation State 1 · rotate To Leashed Tower yes · contribution Dot Offset 10 · contribution Dot Spacing 6 · contribution Dot Speed 15
> >   - **Tower (Microraptor)** tower Microraptor
> >   - **Attack (PetSpawnerAttackMicroraptor)** camo ✓ · range 60 · attack Through Walls yes
> >     - **RandomPosition** min Distance 4 · max Distance 60 · target Radius 4 · point Distance 4 · dont Use Tower Position yes · area Type Land · use Inverted yes · ideal Distance Within Track 14
> >   - **BeastHandlerPet** can Move yes · base Power 1 · max Power 1 · cooldown Scale Range 0.4 · pierce Range 6 · damage Range 1 · generic Icon IngameUi[BhTargetIconBird] · path 2 · rotate When Moved yes · enable Contribution yes · speed Range Gyrfalcon 40
> > - **Attack** camo ✗ · attack Through Walls yes
> > - **Attack (PetSpawnerAttackPiranha)** camo ✓ · attack Through Walls yes
> >   - **RandomPosition** min Distance 4 · max Distance 60 · target Radius 4 · point Distance 4 · dont Use Tower Position yes · area Type Water · use Inverted yes · ideal Distance Within Track 24
> > - **Attack (PetSpawnerAttackMicroraptor)** camo ✓ · attack Through Walls yes
> >   - **RandomPosition** min Distance 4 · max Distance 60 · target Radius 4 · point Distance 4 · dont Use Tower Position yes · area Type Land · use Inverted yes · ideal Distance Within Track 14
> > - **Attack (PetSpawnerAttackGyrfalcon)** camo ✓ · attack Through Walls yes

> [!info]- 2 · Adasaurus · $830
> ![[BTD6 Beast Handler 0-2-0.png|100]]
> *The sharp teeth of the Adasaurus deal high short range damage that can tear through Lead.*
> E $705 · H $895 · I $995 · XP 500 · total $1,255
>
> **Changes**
> - none in the model (visual, or only with a crosspath)
>
> > [!abstract]- Full stats 0-2-0
> > - **Tower** range 60
> > - **SyncTargetPriorityWithSubTowers** target Type Must Exist yes
> > - **BeastHandlerLeash** move Animation State 1 · rotate To Leashed Tower yes · contribution Dot Offset 10 · contribution Dot Spacing 6 · contribution Dot Speed 15
> >   - **Tower (Microraptor)** tower Microraptor
> >   - **Attack (PetSpawnerAttackMicroraptor)** camo ✓ · range 60 · attack Through Walls yes
> >     - **RandomPosition** min Distance 4 · max Distance 60 · target Radius 4 · point Distance 4 · dont Use Tower Position yes · area Type Land · use Inverted yes · ideal Distance Within Track 14
> >   - **BeastHandlerPet** can Move yes · base Power 1 · max Power 1 · cooldown Scale Range 0.4 · pierce Range 6 · damage Range 1 · generic Icon IngameUi[BhTargetIconBird] · path 2 · rotate When Moved yes · enable Contribution yes · speed Range Gyrfalcon 40
> > - **Attack** camo ✗ · attack Through Walls yes
> > - **Attack (PetSpawnerAttackPiranha)** camo ✓ · attack Through Walls yes
> >   - **RandomPosition** min Distance 4 · max Distance 60 · target Radius 4 · point Distance 4 · dont Use Tower Position yes · area Type Water · use Inverted yes · ideal Distance Within Track 24
> > - **Attack (PetSpawnerAttackMicroraptor)** camo ✓ · attack Through Walls yes
> >   - **RandomPosition** min Distance 4 · max Distance 60 · target Radius 4 · point Distance 4 · dont Use Tower Position yes · area Type Land · use Inverted yes · ideal Distance Within Track 14
> > - **Attack (PetSpawnerAttackGyrfalcon)** camo ✓ · attack Through Walls yes

> [!info]- 3 · Velociraptor · $2,065
> ![[BTD6 Beast Handler 0-3-0.png|100]]
> *Velociraptor viciously slashes and chomps, dealing more damage to stunned Bloons.*
> E $1,755 · H $2,230 · I $2,475 · XP 1,000 · total $3,320
>
> **Changes**
> - RandomPosition: ideal Distance Within Track +2.8 (14→16.8)
> - BeastHandlerPet: stun Bonus Divide Microraptor 3
>
> > [!abstract]- Full stats 0-3-0
> > - **Tower** range 60
> > - **BeastHandlerLeash** move Animation State 1 · rotate To Leashed Tower yes · contribution Dot Offset 10 · contribution Dot Spacing 6 · contribution Dot Speed 15
> >   - **Tower (Microraptor)** tower Microraptor
> >   - **Attack (PetSpawnerAttackMicroraptor)** camo ✓ · range 60 · attack Through Walls yes
> >     - **RandomPosition** min Distance 4 · max Distance 60 · target Radius 4 · point Distance 4 · dont Use Tower Position yes · area Type Land · use Inverted yes · ideal Distance Within Track 16.8
> >   - **BeastHandlerPet** can Move yes · base Power 1 · max Power 1 · cooldown Scale Range 0.4 · pierce Range 6 · damage Range 1 · generic Icon IngameUi[BhTargetIconBird] · path 2 · rotate When Moved yes · enable Contribution yes · stun Bonus Divide Microraptor 3 · speed Range Gyrfalcon 40
> > - **SyncTargetPriorityWithSubTowers** target Type Must Exist yes
> > - **Attack** camo ✗ · attack Through Walls yes
> > - **Attack (PetSpawnerAttackPiranha)** camo ✓ · attack Through Walls yes
> >   - **RandomPosition** min Distance 4 · max Distance 60 · target Radius 4 · point Distance 4 · dont Use Tower Position yes · area Type Water · use Inverted yes · ideal Distance Within Track 24
> > - **Attack (PetSpawnerAttackMicroraptor)** camo ✓ · attack Through Walls yes
> >   - **RandomPosition** min Distance 4 · max Distance 60 · target Radius 4 · point Distance 4 · dont Use Tower Position yes · area Type Land · use Inverted yes · ideal Distance Within Track 16.8
> > - **Attack (PetSpawnerAttackGyrfalcon)** camo ✓ · attack Through Walls yes

> [!info]- 4 · Tyrannosaurus Rex · $9,500
> ![[BTD6 Beast Handler 0-4-0.png|100]]
> *The Tyrannosaurus Rex's huge jaw and sharp teeth deal a ton of damage with each bite. T Rex Stomp ability: Stuns up to ZOMG Bloons in a wide area.*
> E $8,075 · H $10,260 · I $11,400 · XP 5,000 · total $12,820
>
> **Changes**
> - RandomPosition: ideal Distance Within Track +4.2 (16.8→21)
> - BeastHandlerPet: required Count 3
>
> > [!abstract]- Full stats 0-4-0
> > - **Tower** range 60
> > - **BeastHandlerLeash** move Animation State 1 · rotate To Leashed Tower yes · contribution Dot Offset 10 · contribution Dot Spacing 6 · contribution Dot Speed 15
> >   - **Tower (Microraptor)** tower Microraptor
> >   - **Attack (PetSpawnerAttackMicroraptor)** camo ✓ · range 60 · attack Through Walls yes
> >     - **RandomPosition** min Distance 4 · max Distance 60 · target Radius 4 · point Distance 4 · dont Use Tower Position yes · area Type Land · use Inverted yes · ideal Distance Within Track 21
> >   - **BeastHandlerPet** can Move yes · base Power 1 · max Power 1 · cooldown Scale Range 0.4 · pierce Range 6 · damage Range 1 · generic Icon IngameUi[BhTargetIconBird] · path 2 · required Count 3 · rotate When Moved yes · enable Contribution yes · stun Bonus Divide Microraptor 3 · speed Range Gyrfalcon 40
> > - **SyncTargetPriorityWithSubTowers** target Type Must Exist yes
> > - **Attack** camo ✗ · attack Through Walls yes
> > - **Attack (PetSpawnerAttackPiranha)** camo ✓ · attack Through Walls yes
> >   - **RandomPosition** min Distance 4 · max Distance 60 · target Radius 4 · point Distance 4 · dont Use Tower Position yes · area Type Water · use Inverted yes · ideal Distance Within Track 24
> > - **Attack (PetSpawnerAttackMicroraptor)** camo ✓ · attack Through Walls yes
> >   - **RandomPosition** min Distance 4 · max Distance 60 · target Radius 4 · point Distance 4 · dont Use Tower Position yes · area Type Land · use Inverted yes · ideal Distance Within Track 21
> > - **Attack (PetSpawnerAttackGyrfalcon)** camo ✓ · attack Through Walls yes

> [!info]- 5 · Giganotosaurus · $60,000
> ![[BTD6 Beast Handler 0-5-0.png|100]]
> *The biggest and most fierce dinosaur of them all, Giganotosaurus can shred almost any Bloon instantly and with ease. Stomp ability hits the whole map and lasts longer. Requires 3 additional Tyrannosaurus Handlers to control.*
> E $51,000 · H $64,800 · I $72,000 · XP 90,000 · total $72,820
>
> **Changes**
> - RandomPosition: ideal Distance Within Track +14 (21→35)
>
> > [!abstract]- Full stats 0-5-0
> > - **Tower** range 60
> > - **BeastHandlerLeash** move Animation State 1 · rotate To Leashed Tower yes · contribution Dot Offset 10 · contribution Dot Spacing 6 · contribution Dot Speed 15
> >   - **Tower (Microraptor)** tower Microraptor
> >   - **Attack (PetSpawnerAttackMicroraptor)** camo ✓ · range 60 · attack Through Walls yes
> >     - **RandomPosition** min Distance 4 · max Distance 60 · target Radius 4 · point Distance 4 · dont Use Tower Position yes · area Type Land · use Inverted yes · ideal Distance Within Track 35
> >   - **BeastHandlerPet** can Move yes · base Power 1 · max Power 1 · cooldown Scale Range 0.4 · pierce Range 6 · damage Range 1 · generic Icon IngameUi[BhTargetIconBird] · path 2 · required Count 3 · rotate When Moved yes · enable Contribution yes · stun Bonus Divide Microraptor 3 · speed Range Gyrfalcon 40
> > - **SyncTargetPriorityWithSubTowers** target Type Must Exist yes
> > - **Attack** camo ✗ · attack Through Walls yes
> > - **Attack (PetSpawnerAttackPiranha)** camo ✓ · attack Through Walls yes
> >   - **RandomPosition** min Distance 4 · max Distance 60 · target Radius 4 · point Distance 4 · dont Use Tower Position yes · area Type Water · use Inverted yes · ideal Distance Within Track 24
> > - **Attack (PetSpawnerAttackMicroraptor)** camo ✓ · attack Through Walls yes
> >   - **RandomPosition** min Distance 4 · max Distance 60 · target Radius 4 · point Distance 4 · dont Use Tower Position yes · area Type Land · use Inverted yes · ideal Distance Within Track 35
> > - **Attack (PetSpawnerAttackGyrfalcon)** camo ✓ · attack Through Walls yes

%% col-break:33,b:blue-soft,sb:1,bc:blue %%
**Path 3**

> [!info]- 1 · Gyrfalcon · $190
> ![[BTD6 Beast Handler 0-0-1.png|100]]
> *Command a noble little bird of prey that can grab and move Bloons to the drop-off target. Bloons up-track of the target get scratched.*
> E $160 · H $205 · I $225 · XP 250 · total $440
>
> **Changes**
> - range +40 (20→60)
> - new Tower (Gyrfalcon): tower Gyrfalcon
> - new Attack (PetSpawnerAttackGyrfalcon): camo ✓ · range 60 · attack Through Walls yes
> - BeastHandlerPet: enable Contribution yes
> - ~~range 60~~
> - loses Weapon
> - loses Projectile
> - loses Projectile (Splash)
> - loses Lifetime
> - loses Damage
>
> > [!abstract]- Full stats 0-0-1
> > - **Tower** range 60
> > - **SyncTargetPriorityWithSubTowers** target Type Must Exist yes
> > - **BeastHandlerLeash** move Animation State 1 · rotate To Leashed Tower yes · contribution Dot Offset 10 · contribution Dot Spacing 6 · contribution Dot Speed 15
> >   - **Tower (Gyrfalcon)** tower Gyrfalcon
> >   - **Attack (PetSpawnerAttackGyrfalcon)** camo ✓ · range 60 · attack Through Walls yes
> >   - **BeastHandlerPet** can Move yes · base Power 1 · max Power 1 · cooldown Scale Range 0.4 · pierce Range 6 · damage Range 1 · generic Icon IngameUi[BhTargetIconBird] · path 2 · rotate When Moved yes · enable Contribution yes · speed Range Gyrfalcon 40
> > - **Attack** camo ✗ · attack Through Walls yes
> > - **Attack (PetSpawnerAttackPiranha)** camo ✓ · attack Through Walls yes
> >   - **RandomPosition** min Distance 4 · max Distance 60 · target Radius 4 · point Distance 4 · dont Use Tower Position yes · area Type Water · use Inverted yes · ideal Distance Within Track 24
> > - **Attack (PetSpawnerAttackMicroraptor)** camo ✓ · attack Through Walls yes
> >   - **RandomPosition** min Distance 4 · max Distance 60 · target Radius 4 · point Distance 4 · dont Use Tower Position yes · area Type Land · use Inverted yes · ideal Distance Within Track 14
> > - **Attack (PetSpawnerAttackGyrfalcon)** camo ✓ · attack Through Walls yes

> [!info]- 2 · Horned Owl · $860
> ![[BTD6 Beast Handler 0-0-2.png|100]]
> *The Horned Owl is strong enough to grab Ceramic Bloons, and has keen eyes that can detect Camo Bloons.*
> E $730 · H $930 · I $1,030 · XP 550 · total $1,300
>
> **Changes**
> - BeastHandlerPet: base Power +2 (1→3)
> - BeastHandlerPet: max Power +5 (1→6)
> - BeastHandlerPet: pierce Range +6 (6→12)
> - camo ✓
>
> > [!abstract]- Full stats 0-0-2
> > - **Tower** range 60
> > - **BeastHandlerLeash** move Animation State 1 · rotate To Leashed Tower yes · contribution Dot Offset 10 · contribution Dot Spacing 6 · contribution Dot Speed 15
> >   - **Tower (Gyrfalcon)** tower Gyrfalcon
> >   - **Attack (PetSpawnerAttackGyrfalcon)** camo ✓ · range 60 · attack Through Walls yes
> >   - **BeastHandlerPet** can Move yes · base Power 3 · max Power 6 · cooldown Scale Range 0.4 · pierce Range 12 · damage Range 1 · generic Icon IngameUi[BhTargetIconBird] · path 2 · rotate When Moved yes · enable Contribution yes · speed Range Gyrfalcon 40
> > - **SyncTargetPriorityWithSubTowers** target Type Must Exist yes
> > - **Attack** camo ✓ · attack Through Walls yes
> > - **Attack (PetSpawnerAttackPiranha)** camo ✓ · attack Through Walls yes
> >   - **RandomPosition** min Distance 4 · max Distance 60 · target Radius 4 · point Distance 4 · dont Use Tower Position yes · area Type Water · use Inverted yes · ideal Distance Within Track 24
> > - **Attack (PetSpawnerAttackMicroraptor)** camo ✓ · attack Through Walls yes
> >   - **RandomPosition** min Distance 4 · max Distance 60 · target Radius 4 · point Distance 4 · dont Use Tower Position yes · area Type Land · use Inverted yes · ideal Distance Within Track 14
> > - **Attack (PetSpawnerAttackGyrfalcon)** camo ✓ · attack Through Walls yes

> [!info]- 3 · Golden Eagle · $2,120
> ![[BTD6 Beast Handler 0-0-3.png|100]]
> *The Golden Eagle's huge talons make it an expert at grabbing large numbers of Bloons at once. At max Beast Power the Golden Eagle can grab lowest tiers of MOAB.*
> E $1,805 · H $2,290 · I $2,545 · XP 1,000 · total $3,420
>
> **Changes**
> - BeastHandlerPet: base Power +5 (3→8)
> - BeastHandlerPet: max Power +18 (6→24)
> - BeastHandlerPet: cooldown Scale Range +0.12 (0.4→0.52)
> - BeastHandlerPet: pierce Range +48 (12→60)
> - BeastHandlerPet: damage Range +1 (1→2)
>
> > [!abstract]- Full stats 0-0-3
> > - **Tower** range 60
> > - **BeastHandlerLeash** move Animation State 1 · rotate To Leashed Tower yes · contribution Dot Offset 10 · contribution Dot Spacing 6 · contribution Dot Speed 15
> >   - **Tower (Gyrfalcon)** tower Gyrfalcon
> >   - **Attack (PetSpawnerAttackGyrfalcon)** camo ✓ · range 60 · attack Through Walls yes
> >   - **BeastHandlerPet** can Move yes · base Power 8 · max Power 24 · cooldown Scale Range 0.52 · pierce Range 60 · damage Range 2 · generic Icon IngameUi[BhTargetIconBird] · path 2 · rotate When Moved yes · enable Contribution yes · speed Range Gyrfalcon 40
> > - **SyncTargetPriorityWithSubTowers** target Type Must Exist yes
> > - **Attack** camo ✓ · attack Through Walls yes
> > - **Attack (PetSpawnerAttackPiranha)** camo ✓ · attack Through Walls yes
> >   - **RandomPosition** min Distance 4 · max Distance 60 · target Radius 4 · point Distance 4 · dont Use Tower Position yes · area Type Water · use Inverted yes · ideal Distance Within Track 24
> > - **Attack (PetSpawnerAttackMicroraptor)** camo ✓ · attack Through Walls yes
> >   - **RandomPosition** min Distance 4 · max Distance 60 · target Radius 4 · point Distance 4 · dont Use Tower Position yes · area Type Land · use Inverted yes · ideal Distance Within Track 14
> > - **Attack (PetSpawnerAttackGyrfalcon)** camo ✓ · attack Through Walls yes

> [!info]- 4 · Giant Condor · $9,000
> ![[BTD6 Beast Handler 0-0-4.png|100]]
> *The huge talons of the fearsome Giant Condor can pick up smaller MOAB-Class Bloons.*
> E $7,650 · H $9,720 · I $10,800 · XP 5,500 · total $12,420
>
> **Changes**
> - BeastHandlerPet: base Power +8 (8→16)
> - BeastHandlerPet: max Power +40 (24→64)
> - BeastHandlerPet: damage Range +2 (2→4)
> - BeastHandlerPet: required Count 3
>
> > [!abstract]- Full stats 0-0-4
> > - **Tower** range 60
> > - **BeastHandlerLeash** move Animation State 1 · rotate To Leashed Tower yes · contribution Dot Offset 10 · contribution Dot Spacing 6 · contribution Dot Speed 15
> >   - **Tower (Gyrfalcon)** tower Gyrfalcon
> >   - **Attack (PetSpawnerAttackGyrfalcon)** camo ✓ · range 60 · attack Through Walls yes
> >   - **BeastHandlerPet** can Move yes · base Power 16 · max Power 64 · cooldown Scale Range 0.52 · pierce Range 60 · damage Range 4 · generic Icon IngameUi[BhTargetIconBird] · path 2 · rotate When Moved yes · required Count 3 · enable Contribution yes · speed Range Gyrfalcon 40
> > - **SyncTargetPriorityWithSubTowers** target Type Must Exist yes
> > - **Attack** camo ✓ · attack Through Walls yes
> > - **Attack (PetSpawnerAttackPiranha)** camo ✓ · attack Through Walls yes
> >   - **RandomPosition** min Distance 4 · max Distance 60 · target Radius 4 · point Distance 4 · dont Use Tower Position yes · area Type Water · use Inverted yes · ideal Distance Within Track 24
> > - **Attack (PetSpawnerAttackMicroraptor)** camo ✓ · attack Through Walls yes
> >   - **RandomPosition** min Distance 4 · max Distance 60 · target Radius 4 · point Distance 4 · dont Use Tower Position yes · area Type Land · use Inverted yes · ideal Distance Within Track 14
> > - **Attack (PetSpawnerAttackGyrfalcon)** camo ✓ · attack Through Walls yes

> [!info]- 5 · Pouākai · $30,000
> ![[BTD6 Beast Handler 0-0-5.png|100]]
> *The legendary Pouākai: a bird so large that it can pick up, carry off and destroy almost any number of Bloons of almost any size. Requires 3 additional Condor Handlers to control.*
> E $25,500 · H $32,400 · I $36,000 · XP 110,000 · total $42,420
>
> **Changes**
> - BeastHandlerPet: base Power +20 (16→36)
> - BeastHandlerPet: max Power +68 (64→132)
> - BeastHandlerPet: pierce Range +240 (60→300)
> - BeastHandlerPet: damage Range +76 (4→80)
>
> > [!abstract]- Full stats 0-0-5
> > - **Tower** range 60
> > - **BeastHandlerLeash** move Animation State 1 · rotate To Leashed Tower yes · contribution Dot Offset 10 · contribution Dot Spacing 6 · contribution Dot Speed 15
> >   - **Tower (Gyrfalcon)** tower Gyrfalcon
> >   - **Attack (PetSpawnerAttackGyrfalcon)** camo ✓ · range 60 · attack Through Walls yes
> >   - **BeastHandlerPet** can Move yes · base Power 36 · max Power 132 · cooldown Scale Range 0.52 · pierce Range 300 · damage Range 80 · generic Icon IngameUi[BhTargetIconBird] · path 2 · rotate When Moved yes · required Count 3 · enable Contribution yes · speed Range Gyrfalcon 40
> > - **SyncTargetPriorityWithSubTowers** target Type Must Exist yes
> > - **Attack** camo ✓ · attack Through Walls yes
> > - **Attack (PetSpawnerAttackPiranha)** camo ✓ · attack Through Walls yes
> >   - **RandomPosition** min Distance 4 · max Distance 60 · target Radius 4 · point Distance 4 · dont Use Tower Position yes · area Type Water · use Inverted yes · ideal Distance Within Track 24
> > - **Attack (PetSpawnerAttackMicroraptor)** camo ✓ · attack Through Walls yes
> >   - **RandomPosition** min Distance 4 · max Distance 60 · target Radius 4 · point Distance 4 · dont Use Tower Position yes · area Type Land · use Inverted yes · ideal Distance Within Track 14
> > - **Attack (PetSpawnerAttackGyrfalcon)** camo ✓ · attack Through Walls yes

%% col-end %%

## Crosspaths

What a crosspath adds compared with the same tier without it. The x-2 column includes x-1 (e.g. 5-2-0 vs 5-0-0). Only tiers 1–2 of a second path can be added to tier 3+.

### Path 1 · Piranha → Barracuda → Great White → Orca → Megalodon

| Tier | + Microraptor (x-1-0) | + Adasaurus (x-2-0) | + Gyrfalcon (x-0-1) | + Horned Owl (x-0-2) |
|---|---|---|---|---|
| **1** Piranha | new Tower (Microraptor): tower Microraptor<br>new Attack (PetSpawnerAttackMicroraptor): camo ✓ · range 60 · attack Through Walls yes<br>new RandomPosition: min Distance 4 · max Distance 60 · target Radius 4 · point Distance 4 · dont Use Tower Position yes · area Type Land · use Inverted yes · ideal Distance Within Track 14 | new Tower (Microraptor): tower Microraptor<br>new Attack (PetSpawnerAttackMicroraptor): camo ✓ · range 60 · attack Through Walls yes<br>new RandomPosition: min Distance 4 · max Distance 60 · target Radius 4 · point Distance 4 · dont Use Tower Position yes · area Type Land · use Inverted yes · ideal Distance Within Track 14 | new Tower (Gyrfalcon): tower Gyrfalcon<br>new Attack (PetSpawnerAttackGyrfalcon): camo ✓ · range 60 · attack Through Walls yes | new Tower (Gyrfalcon): tower Gyrfalcon<br>new Attack (PetSpawnerAttackGyrfalcon): camo ✓ · range 60 · attack Through Walls yes<br>BeastHandlerPet: base Power +2 (1→3)<br>BeastHandlerPet: max Power +5 (1→6) |
| **2** Barracuda | new Tower (Microraptor): tower Microraptor<br>new Attack (PetSpawnerAttackMicroraptor): camo ✓ · range 60 · attack Through Walls yes<br>new RandomPosition: min Distance 4 · max Distance 60 · target Radius 4 · point Distance 4 · dont Use Tower Position yes · area Type Land · use Inverted yes · ideal Distance Within Track 14 | new Tower (Microraptor): tower Microraptor<br>new Attack (PetSpawnerAttackMicroraptor): camo ✓ · range 60 · attack Through Walls yes<br>new RandomPosition: min Distance 4 · max Distance 60 · target Radius 4 · point Distance 4 · dont Use Tower Position yes · area Type Land · use Inverted yes · ideal Distance Within Track 14 | new Tower (Gyrfalcon): tower Gyrfalcon<br>new Attack (PetSpawnerAttackGyrfalcon): camo ✓ · range 60 · attack Through Walls yes | new Tower (Gyrfalcon): tower Gyrfalcon<br>new Attack (PetSpawnerAttackGyrfalcon): camo ✓ · range 60 · attack Through Walls yes<br>BeastHandlerPet: base Power +2 (1→3)<br>BeastHandlerPet: max Power +5 (1→6) |
| **3** Great White | new Tower (Microraptor): tower Microraptor<br>new Attack (PetSpawnerAttackMicroraptor): camo ✓ · range 60 · attack Through Walls yes<br>new RandomPosition: min Distance 4 · max Distance 60 · target Radius 4 · point Distance 4 · dont Use Tower Position yes · area Type Land · use Inverted yes · ideal Distance Within Track 14 | new Tower (Microraptor): tower Microraptor<br>new Attack (PetSpawnerAttackMicroraptor): camo ✓ · range 60 · attack Through Walls yes<br>new RandomPosition: min Distance 4 · max Distance 60 · target Radius 4 · point Distance 4 · dont Use Tower Position yes · area Type Land · use Inverted yes · ideal Distance Within Track 14 | new Tower (Gyrfalcon): tower Gyrfalcon<br>new Attack (PetSpawnerAttackGyrfalcon): camo ✓ · range 60 · attack Through Walls yes | new Tower (Gyrfalcon): tower Gyrfalcon<br>new Attack (PetSpawnerAttackGyrfalcon): camo ✓ · range 60 · attack Through Walls yes<br>BeastHandlerPet: base Power +2 (1→3)<br>BeastHandlerPet: max Power +5 (1→6) |
| **4** Orca | new Tower (Microraptor): tower Microraptor<br>new Attack (PetSpawnerAttackMicroraptor): camo ✓ · range 60 · attack Through Walls yes<br>new RandomPosition: min Distance 4 · max Distance 60 · target Radius 4 · point Distance 4 · dont Use Tower Position yes · area Type Land · use Inverted yes · ideal Distance Within Track 14 | new Tower (Microraptor): tower Microraptor<br>new Attack (PetSpawnerAttackMicroraptor): camo ✓ · range 60 · attack Through Walls yes<br>new RandomPosition: min Distance 4 · max Distance 60 · target Radius 4 · point Distance 4 · dont Use Tower Position yes · area Type Land · use Inverted yes · ideal Distance Within Track 14 | new Tower (Gyrfalcon): tower Gyrfalcon<br>new Attack (PetSpawnerAttackGyrfalcon): camo ✓ · range 60 · attack Through Walls yes | new Tower (Gyrfalcon): tower Gyrfalcon<br>new Attack (PetSpawnerAttackGyrfalcon): camo ✓ · range 60 · attack Through Walls yes<br>BeastHandlerPet: base Power +2 (1→3)<br>BeastHandlerPet: max Power +5 (1→6) |
| **5** Megalodon | new Tower (Microraptor): tower Microraptor<br>new Attack (PetSpawnerAttackMicroraptor): camo ✓ · range 60 · attack Through Walls yes<br>new RandomPosition: min Distance 4 · max Distance 60 · target Radius 4 · point Distance 4 · dont Use Tower Position yes · area Type Land · use Inverted yes · ideal Distance Within Track 14 | new Tower (Microraptor): tower Microraptor<br>new Attack (PetSpawnerAttackMicroraptor): camo ✓ · range 60 · attack Through Walls yes<br>new RandomPosition: min Distance 4 · max Distance 60 · target Radius 4 · point Distance 4 · dont Use Tower Position yes · area Type Land · use Inverted yes · ideal Distance Within Track 14 | new Tower (Gyrfalcon): tower Gyrfalcon<br>new Attack (PetSpawnerAttackGyrfalcon): camo ✓ · range 60 · attack Through Walls yes | new Tower (Gyrfalcon): tower Gyrfalcon<br>new Attack (PetSpawnerAttackGyrfalcon): camo ✓ · range 60 · attack Through Walls yes<br>BeastHandlerPet: base Power +2 (1→3)<br>BeastHandlerPet: max Power +5 (1→6) |

### Path 2 · Microraptor → Adasaurus → Velociraptor → Tyrannosaurus Rex → Giganotosaurus

| Tier | + Piranha (1-x-0) | + Barracuda (2-x-0) | + Gyrfalcon (0-x-1) | + Horned Owl (0-x-2) |
|---|---|---|---|---|
| **1** Microraptor | new Tower (Piranha): tower Piranha<br>new Attack (PetSpawnerAttackPiranha): camo ✓ · range 60 · attack Through Walls yes<br>new RandomPosition: min Distance 4 · max Distance 60 · target Radius 4 · point Distance 4 · dont Use Tower Position yes · area Type Water · use Inverted yes · ideal Distance Within Track 24 | new Tower (Piranha): tower Piranha<br>new Attack (PetSpawnerAttackPiranha): camo ✓ · range 60 · attack Through Walls yes<br>new RandomPosition: min Distance 4 · max Distance 60 · target Radius 4 · point Distance 4 · dont Use Tower Position yes · area Type Water · use Inverted yes · ideal Distance Within Track 28<br>RandomPosition: ideal Distance Within Track +4 (24→28) | new Tower (Gyrfalcon): tower Gyrfalcon<br>new Attack (PetSpawnerAttackGyrfalcon): camo ✓ · range 60 · attack Through Walls yes | new Tower (Gyrfalcon): tower Gyrfalcon<br>new Attack (PetSpawnerAttackGyrfalcon): camo ✓ · range 60 · attack Through Walls yes<br>BeastHandlerPet: base Power +2 (1→3)<br>BeastHandlerPet: max Power +5 (1→6) |
| **2** Adasaurus | new Tower (Piranha): tower Piranha<br>new Attack (PetSpawnerAttackPiranha): camo ✓ · range 60 · attack Through Walls yes<br>new RandomPosition: min Distance 4 · max Distance 60 · target Radius 4 · point Distance 4 · dont Use Tower Position yes · area Type Water · use Inverted yes · ideal Distance Within Track 24 | new Tower (Piranha): tower Piranha<br>new Attack (PetSpawnerAttackPiranha): camo ✓ · range 60 · attack Through Walls yes<br>new RandomPosition: min Distance 4 · max Distance 60 · target Radius 4 · point Distance 4 · dont Use Tower Position yes · area Type Water · use Inverted yes · ideal Distance Within Track 28<br>RandomPosition: ideal Distance Within Track +4 (24→28) | new Tower (Gyrfalcon): tower Gyrfalcon<br>new Attack (PetSpawnerAttackGyrfalcon): camo ✓ · range 60 · attack Through Walls yes | new Tower (Gyrfalcon): tower Gyrfalcon<br>new Attack (PetSpawnerAttackGyrfalcon): camo ✓ · range 60 · attack Through Walls yes<br>BeastHandlerPet: base Power +2 (1→3)<br>BeastHandlerPet: max Power +5 (1→6) |
| **3** Velociraptor | new Tower (Piranha): tower Piranha<br>new Attack (PetSpawnerAttackPiranha): camo ✓ · range 60 · attack Through Walls yes<br>new RandomPosition: min Distance 4 · max Distance 60 · target Radius 4 · point Distance 4 · dont Use Tower Position yes · area Type Water · use Inverted yes · ideal Distance Within Track 24 | new Tower (Piranha): tower Piranha<br>new Attack (PetSpawnerAttackPiranha): camo ✓ · range 60 · attack Through Walls yes<br>new RandomPosition: min Distance 4 · max Distance 60 · target Radius 4 · point Distance 4 · dont Use Tower Position yes · area Type Water · use Inverted yes · ideal Distance Within Track 28<br>RandomPosition: ideal Distance Within Track +4 (24→28) | new Tower (Gyrfalcon): tower Gyrfalcon<br>new Attack (PetSpawnerAttackGyrfalcon): camo ✓ · range 60 · attack Through Walls yes | new Tower (Gyrfalcon): tower Gyrfalcon<br>new Attack (PetSpawnerAttackGyrfalcon): camo ✓ · range 60 · attack Through Walls yes<br>BeastHandlerPet: base Power +2 (1→3)<br>BeastHandlerPet: max Power +5 (1→6) |
| **4** Tyrannosaurus Rex | new Tower (Piranha): tower Piranha<br>new Attack (PetSpawnerAttackPiranha): camo ✓ · range 60 · attack Through Walls yes<br>new RandomPosition: min Distance 4 · max Distance 60 · target Radius 4 · point Distance 4 · dont Use Tower Position yes · area Type Water · use Inverted yes · ideal Distance Within Track 24 | new Tower (Piranha): tower Piranha<br>new Attack (PetSpawnerAttackPiranha): camo ✓ · range 60 · attack Through Walls yes<br>new RandomPosition: min Distance 4 · max Distance 60 · target Radius 4 · point Distance 4 · dont Use Tower Position yes · area Type Water · use Inverted yes · ideal Distance Within Track 28<br>RandomPosition: ideal Distance Within Track +4 (24→28) | new Tower (Gyrfalcon): tower Gyrfalcon<br>new Attack (PetSpawnerAttackGyrfalcon): camo ✓ · range 60 · attack Through Walls yes | new Tower (Gyrfalcon): tower Gyrfalcon<br>new Attack (PetSpawnerAttackGyrfalcon): camo ✓ · range 60 · attack Through Walls yes<br>BeastHandlerPet: base Power +2 (1→3)<br>BeastHandlerPet: max Power +5 (1→6) |
| **5** Giganotosaurus | new Tower (Piranha): tower Piranha<br>new Attack (PetSpawnerAttackPiranha): camo ✓ · range 60 · attack Through Walls yes<br>new RandomPosition: min Distance 4 · max Distance 60 · target Radius 4 · point Distance 4 · dont Use Tower Position yes · area Type Water · use Inverted yes · ideal Distance Within Track 24 | new Tower (Piranha): tower Piranha<br>new Attack (PetSpawnerAttackPiranha): camo ✓ · range 60 · attack Through Walls yes<br>new RandomPosition: min Distance 4 · max Distance 60 · target Radius 4 · point Distance 4 · dont Use Tower Position yes · area Type Water · use Inverted yes · ideal Distance Within Track 28<br>RandomPosition: ideal Distance Within Track +4 (24→28) | new Tower (Gyrfalcon): tower Gyrfalcon<br>new Attack (PetSpawnerAttackGyrfalcon): camo ✓ · range 60 · attack Through Walls yes | new Tower (Gyrfalcon): tower Gyrfalcon<br>new Attack (PetSpawnerAttackGyrfalcon): camo ✓ · range 60 · attack Through Walls yes<br>BeastHandlerPet: base Power +2 (1→3)<br>BeastHandlerPet: max Power +5 (1→6) |

### Path 3 · Gyrfalcon → Horned Owl → Golden Eagle → Giant Condor → Pouākai

| Tier | + Piranha (1-0-x) | + Barracuda (2-0-x) | + Microraptor (0-1-x) | + Adasaurus (0-2-x) |
|---|---|---|---|---|
| **1** Gyrfalcon | new Tower (Piranha): tower Piranha<br>new Attack (PetSpawnerAttackPiranha): camo ✓ · range 60 · attack Through Walls yes<br>new RandomPosition: min Distance 4 · max Distance 60 · target Radius 4 · point Distance 4 · dont Use Tower Position yes · area Type Water · use Inverted yes · ideal Distance Within Track 24 | new Tower (Piranha): tower Piranha<br>new Attack (PetSpawnerAttackPiranha): camo ✓ · range 60 · attack Through Walls yes<br>new RandomPosition: min Distance 4 · max Distance 60 · target Radius 4 · point Distance 4 · dont Use Tower Position yes · area Type Water · use Inverted yes · ideal Distance Within Track 28<br>RandomPosition: ideal Distance Within Track +4 (24→28) | new Tower (Microraptor): tower Microraptor<br>new Attack (PetSpawnerAttackMicroraptor): camo ✓ · range 60 · attack Through Walls yes<br>new RandomPosition: min Distance 4 · max Distance 60 · target Radius 4 · point Distance 4 · dont Use Tower Position yes · area Type Land · use Inverted yes · ideal Distance Within Track 14 | new Tower (Microraptor): tower Microraptor<br>new Attack (PetSpawnerAttackMicroraptor): camo ✓ · range 60 · attack Through Walls yes<br>new RandomPosition: min Distance 4 · max Distance 60 · target Radius 4 · point Distance 4 · dont Use Tower Position yes · area Type Land · use Inverted yes · ideal Distance Within Track 14 |
| **2** Horned Owl | new Tower (Piranha): tower Piranha<br>new Attack (PetSpawnerAttackPiranha): camo ✓ · range 60 · attack Through Walls yes<br>new RandomPosition: min Distance 4 · max Distance 60 · target Radius 4 · point Distance 4 · dont Use Tower Position yes · area Type Water · use Inverted yes · ideal Distance Within Track 24<br>BeastHandlerPet: pierce Range −6 (12→6)<br>camo ✗ | new Tower (Piranha): tower Piranha<br>new Attack (PetSpawnerAttackPiranha): camo ✓ · range 60 · attack Through Walls yes<br>new RandomPosition: min Distance 4 · max Distance 60 · target Radius 4 · point Distance 4 · dont Use Tower Position yes · area Type Water · use Inverted yes · ideal Distance Within Track 28<br>BeastHandlerPet: pierce Range −6 (12→6)<br>camo ✗<br>RandomPosition: ideal Distance Within Track +4 (24→28) | new Tower (Microraptor): tower Microraptor<br>new Attack (PetSpawnerAttackMicroraptor): camo ✓ · range 60 · attack Through Walls yes<br>new RandomPosition: min Distance 4 · max Distance 60 · target Radius 4 · point Distance 4 · dont Use Tower Position yes · area Type Land · use Inverted yes · ideal Distance Within Track 14<br>BeastHandlerPet: pierce Range −6 (12→6)<br>camo ✗ | new Tower (Microraptor): tower Microraptor<br>new Attack (PetSpawnerAttackMicroraptor): camo ✓ · range 60 · attack Through Walls yes<br>new RandomPosition: min Distance 4 · max Distance 60 · target Radius 4 · point Distance 4 · dont Use Tower Position yes · area Type Land · use Inverted yes · ideal Distance Within Track 14<br>BeastHandlerPet: pierce Range −6 (12→6)<br>camo ✗ |
| **3** Golden Eagle | new Tower (Piranha): tower Piranha<br>new Attack (PetSpawnerAttackPiranha): camo ✓ · range 60 · attack Through Walls yes<br>new RandomPosition: min Distance 4 · max Distance 60 · target Radius 4 · point Distance 4 · dont Use Tower Position yes · area Type Water · use Inverted yes · ideal Distance Within Track 24 | new Tower (Piranha): tower Piranha<br>new Attack (PetSpawnerAttackPiranha): camo ✓ · range 60 · attack Through Walls yes<br>new RandomPosition: min Distance 4 · max Distance 60 · target Radius 4 · point Distance 4 · dont Use Tower Position yes · area Type Water · use Inverted yes · ideal Distance Within Track 28<br>RandomPosition: ideal Distance Within Track +4 (24→28) | new Tower (Microraptor): tower Microraptor<br>new Attack (PetSpawnerAttackMicroraptor): camo ✓ · range 60 · attack Through Walls yes<br>new RandomPosition: min Distance 4 · max Distance 60 · target Radius 4 · point Distance 4 · dont Use Tower Position yes · area Type Land · use Inverted yes · ideal Distance Within Track 14 | new Tower (Microraptor): tower Microraptor<br>new Attack (PetSpawnerAttackMicroraptor): camo ✓ · range 60 · attack Through Walls yes<br>new RandomPosition: min Distance 4 · max Distance 60 · target Radius 4 · point Distance 4 · dont Use Tower Position yes · area Type Land · use Inverted yes · ideal Distance Within Track 14 |
| **4** Giant Condor | new Tower (Piranha): tower Piranha<br>new Attack (PetSpawnerAttackPiranha): camo ✓ · range 60 · attack Through Walls yes<br>new RandomPosition: min Distance 4 · max Distance 60 · target Radius 4 · point Distance 4 · dont Use Tower Position yes · area Type Water · use Inverted yes · ideal Distance Within Track 24 | new Tower (Piranha): tower Piranha<br>new Attack (PetSpawnerAttackPiranha): camo ✓ · range 60 · attack Through Walls yes<br>new RandomPosition: min Distance 4 · max Distance 60 · target Radius 4 · point Distance 4 · dont Use Tower Position yes · area Type Water · use Inverted yes · ideal Distance Within Track 28<br>RandomPosition: ideal Distance Within Track +4 (24→28) | new Tower (Microraptor): tower Microraptor<br>new Attack (PetSpawnerAttackMicroraptor): camo ✓ · range 60 · attack Through Walls yes<br>new RandomPosition: min Distance 4 · max Distance 60 · target Radius 4 · point Distance 4 · dont Use Tower Position yes · area Type Land · use Inverted yes · ideal Distance Within Track 14 | new Tower (Microraptor): tower Microraptor<br>new Attack (PetSpawnerAttackMicroraptor): camo ✓ · range 60 · attack Through Walls yes<br>new RandomPosition: min Distance 4 · max Distance 60 · target Radius 4 · point Distance 4 · dont Use Tower Position yes · area Type Land · use Inverted yes · ideal Distance Within Track 14 |
| **5** Pouākai | new Tower (Piranha): tower Piranha<br>new Attack (PetSpawnerAttackPiranha): camo ✓ · range 60 · attack Through Walls yes<br>new RandomPosition: min Distance 4 · max Distance 60 · target Radius 4 · point Distance 4 · dont Use Tower Position yes · area Type Water · use Inverted yes · ideal Distance Within Track 24 | new Tower (Piranha): tower Piranha<br>new Attack (PetSpawnerAttackPiranha): camo ✓ · range 60 · attack Through Walls yes<br>new RandomPosition: min Distance 4 · max Distance 60 · target Radius 4 · point Distance 4 · dont Use Tower Position yes · area Type Water · use Inverted yes · ideal Distance Within Track 28<br>RandomPosition: ideal Distance Within Track +4 (24→28) | new Tower (Microraptor): tower Microraptor<br>new Attack (PetSpawnerAttackMicroraptor): camo ✓ · range 60 · attack Through Walls yes<br>new RandomPosition: min Distance 4 · max Distance 60 · target Radius 4 · point Distance 4 · dont Use Tower Position yes · area Type Land · use Inverted yes · ideal Distance Within Track 14 | new Tower (Microraptor): tower Microraptor<br>new Attack (PetSpawnerAttackMicroraptor): camo ✓ · range 60 · attack Through Walls yes<br>new RandomPosition: min Distance 4 · max Distance 60 · target Radius 4 · point Distance 4 · dont Use Tower Position yes · area Type Land · use Inverted yes · ideal Distance Within Track 14 |
